import os
import sys
import json
import io
import datetime
import unittest
import urllib.error
from unittest import mock

from aide import ConfigTemporaire, ServeurTest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "outil"))
import assistant  # noqa: E402


class TestAssistant(ServeurTest):
    def test_groq_responses_api_utilise_responses_endpoint(self):
        body = {"output_text": "Réponse test"}
        with ConfigTemporaire(), \
                mock.patch.object(assistant.urllib.request, "urlopen",
                                  return_value=io.BytesIO(json.dumps(body).encode())) as ouvrir:
            statut, resultat = self.post("/api/assistant/tester_configuration", {
                "type": "groq-responses", "nom": "Groq", "modele": "openai/gpt-oss-20b",
                "url": "https://api.groq.com/openai/v1", "cle": "secret-de-test",
            })
        self.assertEqual(statut, 200)
        self.assertTrue(resultat["connexion"])
        requete = ouvrir.call_args.args[0]
        corps = json.loads(requete.data)
        self.assertEqual(requete.full_url, "https://api.groq.com/openai/v1/responses")
        self.assertEqual(requete.get_header("Authorization"), "Bearer secret-de-test")
        self.assertEqual(corps["instructions"], "Répondez uniquement par OK.")
        self.assertEqual(corps["input"], [{"role": "user", "content": "OK"}])
        self.assertFalse(corps["stream"])

    def test_groq_responses_api_lit_sortie_et_flux_sse(self):
        sortie = {
            "output": [{"content": [
                {"type": "output_text", "text": "Bonjour"},
                {"type": "output_text", "text": " !"},
            ]}],
        }
        self.assertEqual(assistant._texte_reponse(
            {"type": "groq-responses"}, io.BytesIO(json.dumps(sortie).encode())), "Bonjour !")

        class FauxFlux:
            def __iter__(self):
                return iter([
                    b'data: {"type":"response.output_text.delta","delta":"Bon"}\n',
                    b'data: {"type":"response.output_text.delta","delta":"jour"}\n',
                    b'data: {"type":"response.completed"}\n',
                ])

        morceaux = list(assistant._morceaux_flux({"type": "groq-responses"}, FauxFlux()))
        self.assertEqual(morceaux, ["Bon", "jour"])

    def test_groq_responses_flux_signale_les_erreurs(self):
        class FauxFlux:
            def __iter__(self):
                return iter(['data: {"type":"response.failed","response":{"error":{"message":"Quota dépassé"}}}\n'.encode()])

        with self.assertRaisesRegex(ValueError, "Quota dépassé"):
            list(assistant._morceaux_flux({"type": "groq-responses"}, FauxFlux()))

    def test_tester_configuration_verifie_les_champs_sans_enregistrer(self):
        with ConfigTemporaire(), \
                mock.patch.object(assistant.urllib.request, "urlopen",
                                  return_value=io.BytesIO(b'{"choices":[{"message":{"content":"OK"}}]}')) as ouvrir:
            statut, resultat = self.post("/api/assistant/tester_configuration", {
                "type": "openai-compatible", "nom": "Groq", "modele": "test-model",
                "url": "https://api.groq.com/openai/v1", "cle": "secret-de-test",
            })
            self.assertEqual(statut, 200)
            self.assertTrue(resultat["connexion"])
            requete = ouvrir.call_args.args[0]
            self.assertEqual(requete.full_url, "https://api.groq.com/openai/v1/chat/completions")
            self.assertEqual(requete.get_header("Authorization"), "Bearer secret-de-test")
            self.assertEqual(requete.get_header("User-agent"), f"Batcave/{assistant.config.VERSION}")
            self.assertNotIn("assistant", assistant.config.lire())

    def test_erreur_api_garde_le_detail_et_masque_la_cle(self):
        corps = json.dumps({"error": {"message": "Permission refusée pour secret-de-test"}}).encode()
        erreur = assistant.urllib.error.HTTPError(
            "https://api.groq.com/openai/v1/chat/completions", 403, "Forbidden", {}, io.BytesIO(corps))
        with ConfigTemporaire(), \
                mock.patch.object(assistant.urllib.request, "urlopen", side_effect=erreur):
            statut, resultat = self.post("/api/assistant/tester_configuration", {
                "type": "openai-compatible", "nom": "Groq", "modele": "test-model",
                "url": "https://api.groq.com/openai/v1", "cle": "secret-de-test",
            })
        self.assertEqual(statut, 400)
        self.assertIn("HTTP 403", resultat["erreur"])
        self.assertIn("Permission refusée", resultat["erreur"])
        self.assertNotIn("secret-de-test", resultat["erreur"])

    def test_enregistrement_echoue_sans_sauver_si_le_test_api_echoue(self):
        corps = json.dumps({"error": {"message": "Modèle inconnu"}}).encode()
        erreur = assistant.urllib.error.HTTPError(
            "https://api.groq.com/openai/v1/chat/completions", 404, "Not Found", {}, io.BytesIO(corps))
        with ConfigTemporaire() as cfg, \
                mock.patch.object(assistant.systeme, "secret_ecrire") as enregistrer_secret, \
                mock.patch.object(assistant.urllib.request, "urlopen", side_effect=erreur):
            statut, resultat = self.post("/api/assistant/fournisseur_enregistrer", {
                "type": "openai-compatible", "nom": "Groq", "modele": "modele-invalide",
                "url": "https://api.groq.com/openai/v1", "cle": "secret-de-test",
            })
            self.assertEqual(statut, 400)
            self.assertIn("Modèle inconnu", resultat["erreur"])
            enregistrer_secret.assert_not_called()
            self.assertNotIn("assistant", cfg.lire())

    def test_identite_par_defaut_et_configuration(self):
        with ConfigTemporaire():
            statut, resultat = self.post("/api/assistant/etat", {})
            self.assertEqual(statut, 200)
            self.assertTrue(resultat["identite"]["nom"])
            statut, resultat = self.post("/api/assistant/configurer", {
                "nom": "Nova", "personnalite": "posée", "ton": "concis", "volume": 45,
            })
            self.assertEqual(statut, 200)
            self.assertEqual(resultat["identite"]["nom"], "Nova")
            self.assertEqual(resultat["identite"]["volume"], 45)

    def test_reglages_incorrects_non_enregistres(self):
        with ConfigTemporaire() as cfg:
            for valeurs in ({"nom": ""}, {"volume": 101}, {"mode_voix": "inconnu"},
                            {"mot_cle": "alexa"}, {"actions_vocales": "oui"}):
                statut, _ = self.post("/api/assistant/configurer", valeurs)
                self.assertEqual(statut, 400, valeurs)
            self.assertNotIn("assistant", cfg.lire())

    def test_salutations_consecutives_differentes(self):
        with ConfigTemporaire():
            premiere = assistant.salutation()
            seconde = assistant.salutation()
        self.assertNotEqual(premiere["cle"], seconde["cle"])
        self.assertIn("{prenom}", premiere["cle"])
        self.assertIn("{assistant}", premiere["cle"])
        self.assertEqual(premiere["identite"]["nom"], seconde["identite"]["nom"])

    def test_cle_absente_des_reglages_persistes_et_retournes(self):
        ordre = []

        def reponse_api(*_args, **_kwargs):
            ordre.append("test")
            return io.BytesIO(b'{"choices":[{"message":{"content":"OK"}}]}')

        def enregistrer_secret(*_args):
            ordre.append("coffre")
            return True

        with ConfigTemporaire() as cfg, \
                mock.patch.object(assistant.systeme, "secret_ecrire", side_effect=enregistrer_secret), \
                mock.patch.object(assistant.systeme, "secret_lire", return_value="secret-de-test"), \
                mock.patch.object(assistant.urllib.request, "urlopen", side_effect=reponse_api):
            statut, resultat = self.post("/api/assistant/fournisseur_enregistrer", {
                "nom": "Local", "type": "openai-compatible", "modele": "test-model",
                "cle": "secret-de-test", "url": "http://127.0.0.1:1234/v1",
            })
            self.assertEqual(statut, 200)
            self.assertTrue(resultat["fournisseur"]["cle_enregistree"])
            contenu = json.dumps(cfg.lire(), ensure_ascii=False)
        self.assertEqual(ordre, ["test", "coffre"])
        self.assertNotIn("secret-de-test", contenu)
        self.assertNotIn("secret-de-test", json.dumps(resultat, ensure_ascii=False))

    def test_flux_assistant_renvoie_des_evenements_sse(self):
        evenements = [
            {"type": "conversation", "conversation_id": "0" * 32},
            {"type": "delta", "text": "Bonjour"},
            {"type": "termine", "conversation_id": "0" * 32},
        ]
        with mock.patch.object(assistant, "flux", return_value=iter(evenements)):
            statut, resultat = self.post("/api/assistant/stream", {"message": "test"})
        self.assertEqual(statut, 200)
        trames = [ligne[5:] for ligne in resultat.split(b"\n") if ligne.startswith(b"data:")]
        self.assertEqual([json.loads(trame) for trame in trames], evenements)

    def test_flux_openai_compatible_reconstruit_une_reponse_en_stream(self):
        class FauxFlux:
            def __iter__(self):
                return iter([
                    b'data: {"choices":[{"delta":{"content":"Bon"}}]}\n',
                    b'data: {"choices":[{"delta":{"content":"jour"}}]}\n',
                    b'data: [DONE]\n',
                ])

            def close(self):
                pass

        with ConfigTemporaire(), \
                mock.patch.object(assistant.systeme, "secret_ecrire", return_value=True), \
                mock.patch.object(assistant.systeme, "secret_lire", return_value="secret-de-test"), \
                mock.patch.object(assistant.urllib.request, "urlopen", side_effect=[
                    io.BytesIO(b'{"choices":[{"message":{"content":"OK"}}]}'), FauxFlux(),
                ]):
            fournisseur = assistant.fournisseur_enregistrer({
                "nom": "Local", "type": "openai-compatible", "modele": "test-model",
                "cle": "secret-de-test", "url": "http://127.0.0.1:1234/v1",
            })["fournisseur"]
            assistant.fournisseur_definir_defaut({"id": fournisseur["id"]})
            with mock.patch.object(assistant.urllib.request, "urlopen", return_value=FauxFlux()) as ouvrir:
                resultat = list(assistant.flux({"message": "Salut"}))
            requete = ouvrir.call_args.args[0]
            corps = json.loads(requete.data)
            self.assertEqual(requete.get_header("Authorization"), "Bearer secret-de-test")
            self.assertTrue(corps["stream"])
            self.assertEqual("".join(e.get("text", "") for e in resultat), "Bonjour")
            self.assertEqual(resultat[-1]["type"], "termine")

    def test_flux_groq_responses_est_veritablement_en_stream(self):
        class FauxFlux:
            def __iter__(self):
                return iter([
                    b'data: {"type":"response.output_text.delta","delta":"Bonjour "}\n',
                    b'data: {"type":"response.output_text.delta","delta":"depuis Groq"}\n',
                    b'data: {"type":"response.completed"}\n',
                ])

            def close(self):
                pass

        fournisseur = {
            "type": "groq-responses", "nom": "Groq",
            "modele": "openai/gpt-oss-20b", "url": "https://api.groq.com/openai/v1",
        }
        messages = [{"role": "user", "content": "Salut"}]
        routage = (fournisseur, "secret", {"local": False, "nom": "Groq",
                                            "modele": fournisseur["modele"], "choix": "cloud",
                                            "raison": "Moteur en ligne demandé"}, "Salut")
        with mock.patch.object(assistant, "_routage", return_value=routage), \
                mock.patch.object(assistant, "_identite", return_value=assistant._IDENTITE_DEFAUT), \
                mock.patch.object(assistant, "_messages", return_value=("0" * 32, "instructions", messages)), \
                mock.patch.object(assistant, "_requete_fournisseur",
                                  return_value=FauxFlux()) as requete, \
                mock.patch.object(assistant, "_enregistrer_echange") as enregistrer:
            resultat = list(assistant.flux({"message": "Salut"}))

        requete.assert_called_once_with(fournisseur, "secret", "instructions", messages, flux=True)
        self.assertEqual(resultat, [
            {"type": "moteur", "local": False, "nom": "Groq",
             "modele": fournisseur["modele"], "choix": "cloud", "raison": "Moteur en ligne demandé"},
            {"type": "conversation", "conversation_id": "0" * 32},
            {"type": "delta", "text": "Bonjour "},
            {"type": "delta", "text": "depuis Groq"},
            {"type": "termine", "conversation_id": "0" * 32},
        ])
        enregistrer.assert_called_once_with("0" * 32, "Salut", "Bonjour depuis Groq")

    def test_enregistrement_fournisseur_exige_une_cle_api(self):
        with ConfigTemporaire() as cfg, \
                mock.patch.object(assistant.systeme, "secret_lire", return_value=None):
            with self.assertRaisesRegex(ValueError, "Indiquez une clé API"):
                assistant.fournisseur_enregistrer({
                    "nom": "Local", "type": "openai-compatible", "modele": "test-model",
                    "url": "http://127.0.0.1:1234/v1",
                })
            self.assertNotIn("assistant", cfg.lire())

    def test_reponse_malformee_du_fournisseur_est_refusee(self):
        with self.assertRaisesRegex(ValueError, "n'a pas renvoyé de réponse"):
            assistant._texte_reponse(
                {"type": "openai-compatible"},
                io.BytesIO(b'{"choices":[null]}'),
            )

    def test_gemini_passe_la_cle_dans_un_en_tete(self):
        corps = {"candidates": [{"content": {"parts": [{"text": "OK"}]}}]}
        with ConfigTemporaire(), \
                mock.patch.object(assistant.urllib.request, "urlopen",
                                  return_value=io.BytesIO(json.dumps(corps).encode())) as ouvrir:
            statut, resultat = self.post("/api/assistant/tester_configuration", {
                "type": "gemini", "nom": "Gemini", "modele": "gemini-2.0-flash",
                "url": "https://generativelanguage.googleapis.com/v1beta", "cle": "secret-de-test",
            })
        self.assertEqual(statut, 200)
        self.assertTrue(resultat["connexion"])
        requete = ouvrir.call_args.args[0]
        self.assertEqual(
            requete.full_url,
            "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent")
        self.assertEqual(requete.get_header("X-goog-api-key"), "secret-de-test")
        self.assertNotIn("secret-de-test", requete.full_url)

    def test_anthropic_requete_et_flux(self):
        corps = {"content": [{"type": "text", "text": "OK"}]}
        with ConfigTemporaire(), \
                mock.patch.object(assistant.urllib.request, "urlopen",
                                  return_value=io.BytesIO(json.dumps(corps).encode())) as ouvrir:
            statut, resultat = self.post("/api/assistant/tester_configuration", {
                "type": "anthropic", "nom": "Claude", "modele": "claude-test",
                "url": "https://api.anthropic.com/v1", "cle": "secret-de-test",
            })
        self.assertEqual(statut, 200)
        self.assertTrue(resultat["connexion"])
        requete = ouvrir.call_args.args[0]
        envoye = json.loads(requete.data)
        self.assertEqual(requete.full_url, "https://api.anthropic.com/v1/messages")
        self.assertEqual(requete.get_header("X-api-key"), "secret-de-test")
        self.assertEqual(envoye["max_tokens"], 1200)
        self.assertFalse(envoye["stream"])

        class FauxFlux:
            def __iter__(self):
                return iter([
                    b'data: {"type":"content_block_delta","delta":{"type":"text_delta","text":"Bon"}}\n\n',
                    b'data: {"type":"content_block_delta","delta":{"type":"text_delta","text":"jour"}}\n\n',
                ])

        self.assertEqual(
            list(assistant._morceaux_flux({"type": "anthropic"}, FauxFlux())),
            ["Bon", "jour"],
        )

    def test_gemini_flux_en_stream_utilise_alt_sse(self):
        fournisseur = {"type": "gemini", "modele": "gemini-test",
                       "url": "https://generativelanguage.googleapis.com/v1beta"}
        with mock.patch.object(assistant.urllib.request, "urlopen") as ouvrir:
            assistant._requete_fournisseur(
                fournisseur, "secret-de-test", "instructions",
                [{"role": "user", "content": "Salut"}], flux=True)
        requete = ouvrir.call_args.args[0]
        self.assertEqual(
            requete.full_url,
            "https://generativelanguage.googleapis.com/v1beta/models/gemini-test:streamGenerateContent?alt=sse",
        )
        self.assertEqual(requete.get_header("X-goog-api-key"), "secret-de-test")
        self.assertNotIn("secret-de-test", requete.full_url)
        self.assertTrue(json.loads(requete.data)["generationConfig"])

    def test_messages_ne_persistent_pas_avant_la_reponse(self):
        with ConfigTemporaire():
            identifiant, _, messages = assistant._messages(
                {"message": "Salut"}, assistant._IDENTITE_DEFAUT)
            historique = assistant.config.lire_donnees("assistant_conversations", {"conversations": []})
        self.assertEqual(historique["conversations"], [])
        self.assertEqual(messages, [{"role": "user", "content": "Salut"}])
        self.assertEqual(len(identifiant), 32)

    def test_echange_non_enregistre_si_le_fournisseur_echoue(self):
        fournisseur = {"type": "openai-compatible", "nom": "Local",
                       "modele": "test-model", "url": "http://127.0.0.1:1234/v1"}
        messages = [{"role": "user", "content": "Salut"}]
        routage = (fournisseur, "secret", {"local": False, "nom": "Local",
                                            "modele": "test-model", "choix": "cloud",
                                            "raison": "Moteur choisi dans la conversation"}, "Salut")
        with ConfigTemporaire(), \
                mock.patch.object(assistant, "_routage", return_value=routage), \
                mock.patch.object(assistant, "_identite", return_value=assistant._IDENTITE_DEFAUT), \
                mock.patch.object(assistant, "_messages", return_value=("0" * 32, "instructions", messages)), \
                mock.patch.object(assistant, "_requete_fournisseur", side_effect=ValueError("panne")), \
                mock.patch.object(assistant, "_enregistrer_echange") as enregistrer:
            with self.assertRaisesRegex(ValueError, "panne"):
                list(assistant.flux({"message": "Salut"}))
        enregistrer.assert_not_called()

    def test_contexte_limite_les_anciens_messages(self):
        identifiant = "1" * 32
        historique = {"conversations": [{"id": identifiant, "messages": [
            {"role": "user", "content": "A" * 9000},
            {"role": "assistant", "content": "B" * 9000},
            {"role": "user", "content": "C" * 9000},
            {"role": "assistant", "content": "D" * 9000},
        ]}]}
        with ConfigTemporaire():
            assistant.config.ecrire_donnees("assistant_conversations", historique)
            _, _, messages = assistant._messages(
                {"message": "Question", "conversation_id": identifiant}, assistant._IDENTITE_DEFAUT)
        self.assertEqual(messages[-1]["content"], "Question")
        self.assertLessEqual(sum(len(m["content"]) for m in messages), assistant._MAX_CONTEXT_CHARS)
        self.assertNotIn("A" * 10, "".join(m["content"] for m in messages))

    def test_flux_sse_resiste_aux_decoupages_reseau(self):
        """Un bloc réseau peut couper une ligne ou contenir plusieurs événements."""
        class FauxFlux:
            def __iter__(self):
                return iter([
                    b": ping\r\n",
                    b'data: {"choices":[{"delta":{"content":"Bo',
                    b'un"}}]}\r\n\r\ndata: {"choices":[{"delta":{"content":"jour"}}]}\r\n',
                    b'\r\ndata: [DONE]\r\n\r\n',
                ])

            def close(self):
                pass

        morceaux = list(assistant._morceaux_flux({"type": "openai-compatible"}, FauxFlux()))
        self.assertEqual(morceaux, ["Boun", "jour"])

    def test_flux_sse_decode_les_caracteres_utf8_coupes(self):
        charge = json.dumps(
            {"choices": [{"delta": {"content": "café ☕"}}]}, ensure_ascii=False).encode("utf-8")
        coupure = charge.index("é".encode("utf-8")) + 1

        class FauxFlux:
            def __iter__(self):
                return iter([b"data: " + charge[:coupure], charge[coupure:] + b"\n\n"])

        self.assertEqual(
            list(assistant._morceaux_flux({"type": "openai-compatible"}, FauxFlux())),
            ["café ☕"],
        )

    def test_flux_sse_signale_une_erreur_du_fournisseur(self):
        class FauxFlux:
            def __iter__(self):
                return iter([b"data: " + json.dumps({"error": {"message": "Quota épuisé"}},
                                                    ensure_ascii=False).encode("utf-8") + b"\n\n"])

        with self.assertRaisesRegex(ValueError, "Quota épuisé"):
            list(assistant._morceaux_flux({"type": "openai-compatible"}, FauxFlux()))

    def test_flux_sse_accepte_un_tableau_devenements(self):
        class FauxFlux:
            def __iter__(self):
                return iter([b'data: [{"candidates":[{"content":{"parts":[{"text":"Salut"}]}}]}]\n\n'])

        self.assertEqual(
            list(assistant._morceaux_flux({"type": "gemini"}, FauxFlux())),
            ["Salut"],
        )

    def test_invite_systeme_contient_identite_date_et_regles(self):
        with ConfigTemporaire():
            _, invite, messages = assistant._messages(
                {"message": "Bonjour"}, assistant._IDENTITE_DEFAUT)
        self.assertIn(assistant._IDENTITE_DEFAUT["nom"], invite)
        self.assertIn(datetime.date.today().isoformat(), invite)
        self.assertIn("Markdown", invite)
        self.assertEqual(messages, [{"role": "user", "content": "Bonjour"}])

    def test_contexte_tronque_sans_laisser_de_reponse_orpheline(self):
        identifiant = "2" * 32
        historique = {"conversations": [{"id": identifiant, "messages": [
            {"role": "user", "content": "A" * 9000},
            {"role": "assistant", "content": "B" * 9000},
            {"role": "user", "content": "Question ancienne"},
            {"role": "assistant", "content": "C" * 9000},
        ]}]}
        with ConfigTemporaire():
            assistant.config.ecrire_donnees("assistant_conversations", historique)
            _, _, messages = assistant._messages(
                {"message": "Question", "conversation_id": identifiant}, assistant._IDENTITE_DEFAUT)
        self.assertEqual(messages[0]["role"], "user")
        self.assertEqual(messages[-1]["content"], "Question")
        self.assertLessEqual(sum(len(m["content"]) for m in messages), assistant._MAX_CONTEXT_CHARS)

    def test_surveillance_opt_in_detecte_les_changements_de_noms_seulement(self):
        with ConfigTemporaire(), mock.patch.object(
                assistant.systeme, "noms_processus",
                side_effect=[["code.exe"], ["code.exe", "browser.exe"], ["browser.exe"]]) as lister:
            assistant._processus_precedents = None
            assistant.surveillance_configurer({
                "active": True, "noms": ["code.exe", "browser.exe"], "intervalle": 2,
            })
            curseur = assistant.evenements.lire()["dernier_id"]
            self.assertEqual(assistant.surveiller()["demarres"], [])
            self.assertEqual(assistant.surveiller()["demarres"], ["browser.exe"])
            self.assertEqual(assistant.surveiller()["arretes"], ["code.exe"])
            self.assertEqual(lister.call_count, 3)
            annonces = assistant.evenements.lire({"since": curseur})["evenements"]
            self.assertEqual([e["detail"]["action"] for e in annonces], ["démarré", "arrêté"])

    def test_surveillance_desactivee_ne_liste_aucun_processus(self):
        with ConfigTemporaire(), mock.patch.object(assistant.systeme, "noms_processus") as lister:
            assistant._processus_precedents = None
            resultat = assistant.surveiller()
        self.assertFalse(resultat["active"])
        lister.assert_not_called()

    def test_modes_et_reglages_surveillance_sont_valides(self):
        with ConfigTemporaire():
            resultat = assistant.mode_configurer({
                "mode": "concentration", "notifications": True, "son_erreurs": False,
            })
            self.assertEqual(resultat["mode"], "concentration")
            self.assertTrue(resultat["notifications"])
            with self.assertRaisesRegex(ValueError, "Mode de travail"):
                assistant.mode_configurer({"mode": "inconnu"})
            with self.assertRaisesRegex(ValueError, "Nom de processus"):
                assistant.surveillance_configurer({"active": True, "noms": ["C:\\secret\\app.exe"]})

    def test_reglages_vocaux_enregistres_et_valides(self):
        with ConfigTemporaire() as cfg:
            statut, resultat = self.post("/api/assistant/configurer", {
                "mot_cle": "jarvis", "actions_vocales": False,
            })
            self.assertEqual(statut, 200)
            self.assertEqual(resultat["identite"]["mot_cle"], "jarvis")
            self.assertFalse(resultat["identite"]["actions_vocales"])
            enregistre = cfg.lire()["assistant"]["identite"]
            self.assertEqual(enregistre["mot_cle"], "jarvis")
            self.assertFalse(enregistre["actions_vocales"])
            for valeurs in ({"mot_cle": "alexa"}, {"actions_vocales": "oui"}):
                statut, _ = self.post("/api/assistant/configurer", valeurs)
                self.assertEqual(statut, 400, valeurs)

    def test_commande_ouvre_un_onglet_sans_fournisseur(self):
        with ConfigTemporaire():
            statut, resultat = self.post("/api/assistant/commande", {"message": "Ouvre les notes"})
            self.assertEqual(statut, 200)
            self.assertEqual(resultat["action"], "ouvrir")
            self.assertEqual(resultat["vue"], "notes")
            _, resultat = self.post("/api/assistant/commande", {"message": "Jarvis, va à l'agenda"})
            self.assertEqual(resultat["vue"], "agenda")
            _, resultat = self.post("/api/assistant/commande", {"message": "Parle du temps"})
            self.assertIsNone(resultat["action"])

    def test_commande_cree_tache_et_note(self):
        with ConfigTemporaire():
            _, resultat = self.post("/api/assistant/commande", {
                "message": "Crée une tâche Appeler Marie", "confirmer": True,
            })
            self.assertEqual(resultat["action"], "tache")
            self.assertEqual(resultat["titre"], "Appeler Marie")
            taches = assistant.config.lire_donnees("taches", {})["taches"]
            self.assertTrue(any(t["titre"] == "Appeler Marie" for t in taches))
            _, resultat = self.post("/api/assistant/commande", {
                "message": "Ajoute une note Rendez-vous: demain 9h", "confirmer": True,
            })
            self.assertEqual(resultat["action"], "note")
            notes = assistant.config.lire_donnees("notes", [])
            self.assertEqual(notes[-1]["titre"], "Rendez-vous")
            self.assertEqual(notes[-1]["texte"], "demain 9h")

    def test_commande_demande_confirmation_avant_ecriture(self):
        with ConfigTemporaire():
            _, apercu = self.post("/api/assistant/commande", {"message": "Crée une tâche Appeler Marie"})
            self.assertEqual(apercu["action"], "confirmer")
            self.assertIn("Appeler Marie", apercu["message"])
            self.assertEqual(assistant.config.lire_donnees("taches", {}).get("taches", []), [])
            _, apercu = self.post("/api/assistant/commande", {
                "message": "Ajoute une note Rendez-vous: demain 9h",
            })
            self.assertEqual(apercu["action"], "confirmer")
            self.assertEqual(assistant.config.lire_donnees("notes", []), [])

    def test_commande_resume_heure_arret_et_desactivation(self):
        with ConfigTemporaire():
            _, resultat = self.post("/api/assistant/commande", {"message": "Résumé de la journée"})
            self.assertEqual(resultat["action"], "resume")
            self.assertIn("aujourd'hui", resultat["message"])
            _, resultat = self.post("/api/assistant/commande", {"message": "Quelle heure est-il ?"})
            self.assertEqual(resultat["action"], "heure")
            _, resultat = self.post("/api/assistant/commande", {"message": "Stop"})
            self.assertEqual(resultat["action"], "arret")
            self.post("/api/assistant/configurer", {"actions_vocales": False})
            _, resultat = self.post("/api/assistant/commande", {"message": "Ouvre les notes"})
            self.assertIsNone(resultat["action"])

    def test_invite_vocal_demande_des_phrases_courtes(self):
        with ConfigTemporaire():
            _, invite, messages = assistant._messages(
                {"message": "Bonjour", "vocal": True}, assistant._IDENTITE_DEFAUT)
        self.assertIn("deux phrases courtes", invite)
        self.assertIn("sans Markdown", invite)
        self.assertEqual(messages, [{"role": "user", "content": "Bonjour"}])


class TestOllamaEtRoutage(ServeurTest):
    LOCAL = {"id": "1" * 16, "nom": "Ollama local", "type": "ollama",
             "modele": "jarvis-local:latest", "url": "http://127.0.0.1:11434/v1"}
    CLOUD = {"id": "2" * 16, "nom": "OpenAI", "type": "openai-compatible",
             "modele": "gpt-4o-mini", "url": "https://api.openai.com/v1"}

    def _configurer(self):
        assistant.config.modifier_section("assistant", fournisseurs=[dict(self.LOCAL), dict(self.CLOUD)],
                                          fournisseur_defaut=self.CLOUD["id"],
                                          routage={"mode": "auto", "local": self.LOCAL["id"],
                                                   "cloud": self.CLOUD["id"]})

    def test_ollama_s_enregistre_sans_cle_et_sans_secret(self):
        reponse = io.BytesIO(json.dumps({"choices": [{"message": {"content": "OK"}}]}).encode())
        with ConfigTemporaire(), \
                mock.patch.object(assistant.systeme, "secret_ecrire") as ecrire, \
                mock.patch.object(assistant.urllib.request, "urlopen", return_value=reponse) as ouvrir:
            statut, resultat = self.post("/api/assistant/fournisseur_enregistrer", {
                "nom": "Ollama local", "type": "ollama", "modele": "jarvis-local:latest",
                "url": "http://127.0.0.1:11434/v1",
            })
        self.assertEqual(statut, 200)
        self.assertTrue(resultat["fournisseur"]["cle_enregistree"])
        ecrire.assert_not_called()
        requete = ouvrir.call_args.args[0]
        self.assertIsNone(requete.get_header("Authorization"))
        self.assertEqual(json.loads(requete.data)["model"], "jarvis-local:latest")

    def test_ollama_configurer_detecte_les_modeles_et_active_le_routage(self):
        tags = io.BytesIO(json.dumps({"models": [
            {"name": "qwen2.5:3b"}, {"name": "jarvis-local:latest"},
        ]}).encode())
        test = io.BytesIO(json.dumps({"choices": [{"message": {"content": "OK"}}]}).encode())
        with ConfigTemporaire(), \
                mock.patch.object(assistant.urllib.request, "urlopen", side_effect=[tags, test]), \
                mock.patch.object(assistant.systeme, "secret_ecrire") as ecrire:
            statut, resultat = self.post("/api/assistant/ollama_configurer", {})
        self.assertEqual(statut, 200)
        self.assertEqual(resultat["modele"], "jarvis-local:latest")
        self.assertEqual(resultat["routage"]["mode"], "auto")
        self.assertEqual(resultat["routage"]["local"], resultat["fournisseur_defaut"])
        self.assertTrue(resultat["moteur_configure"])
        ecrire.assert_not_called()

    def test_routage_auto_choisit_le_local_ou_le_cloud(self):
        with ConfigTemporaire(), \
                mock.patch.object(assistant.systeme, "secret_lire", return_value="secret"):
            self._configurer()
            fournisseur, cle, info, propre = assistant._routage({"message": "Bonjour Jarvis"})
            self.assertEqual(fournisseur["id"], self.LOCAL["id"])
            self.assertEqual(cle, "")
            self.assertTrue(info["local"])
            self.assertEqual(propre, "Bonjour Jarvis")

            fournisseur, cle, info, _ = assistant._routage(
                {"message": "Analyse comparatif détaillé de trois architectures"})
            self.assertEqual(fournisseur["id"], self.CLOUD["id"])
            self.assertEqual(cle, "secret")
            self.assertFalse(info["local"])

            fournisseur, _, info, propre = assistant._routage({"message": "/cloud Bonjour"})
            self.assertEqual(fournisseur["id"], self.CLOUD["id"])
            self.assertEqual(propre, "Bonjour")
            fournisseur, _, info, propre = assistant._routage({"message": "/local Analyse comparatif"})
            self.assertEqual(fournisseur["id"], self.LOCAL["id"])
            self.assertEqual(propre, "Analyse comparatif")

    def test_routage_complexe_sans_cloud_demande_une_configuration(self):
        with ConfigTemporaire():
            assistant.config.modifier_section(
                "assistant", fournisseurs=[dict(self.LOCAL)], fournisseur_defaut=self.LOCAL["id"],
                routage={"mode": "auto", "local": self.LOCAL["id"], "cloud": ""})
            with self.assertRaisesRegex(ValueError, "en ligne"):
                assistant._routage({"message": "Analyse comparatif détaillé de trois architectures"})

    def test_flux_announce_le_moteur_et_retire_la_commande(self):
        class Flux:
            def __iter__(self):
                return iter([b'data: {"choices":[{"delta":{"content":"Salut"}}]}\n\n',
                             b'data: [DONE]\n\n'])

            def close(self):
                pass

        with ConfigTemporaire(), \
                mock.patch.object(assistant, "_requete_fournisseur", return_value=Flux()), \
                mock.patch.object(assistant, "_enregistrer_echange") as enregistrer:
            self._configurer()
            evenements = list(assistant.flux({"message": "/local Bonjour"}))
        self.assertEqual(evenements[0]["type"], "moteur")
        self.assertTrue(evenements[0]["local"])
        enregistrer.assert_called_once()
        self.assertEqual(enregistrer.call_args.args[1], "Bonjour")

    def test_routage_refuse_un_moteur_inconnu(self):
        with ConfigTemporaire():
            self._configurer()
            statut, resultat = self.post("/api/assistant/routage_configurer", {
                "mode": "local", "local": "f" * 16, "cloud": self.CLOUD["id"],
            })
        self.assertEqual(statut, 400)
        self.assertIn("Ollama", resultat["erreur"])

    def test_ollama_modeles_signale_un_service_absent(self):
        with mock.patch.object(assistant.urllib.request, "urlopen",
                               side_effect=urllib.error.URLError("refusé")):
            with self.assertRaisesRegex(ValueError, "Service Ollama introuvable"):
                assistant.ollama_modeles({})
