# -*- coding: utf-8 -*-
"""Identité, salutations et services locaux de l'assistant."""
import codecs
import datetime
import json
import re
import threading
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import uuid

import config
import evenements
import systeme
import taches

_NOM_DEFAUT = "Jack"
_FOURNISSEURS = ("openai-compatible", "groq-responses", "gemini", "anthropic", "ollama")
_IDENTITE_DEFAUT = {
    "nom": _NOM_DEFAUT,
    "personnalite": "directe et bienveillante",
    "ton": "calme",
    "voix": "",
    "volume": 80,
    "mode_voix": "annonces",
    "mot_cle": "",
    "actions_vocales": True,
}
_SALUTATIONS = {
    "nuit": ("Bonne nuit{prenom}. {assistant} est disponible.", "La nuit est calme{prenom}. {assistant} reste prêt."),
    "matin": ("Bonjour{prenom}. {assistant} est prêt.", "Belle matinée{prenom}. {assistant} est disponible."),
    "apres_midi": ("Bon après-midi{prenom}. {assistant} est prêt.", "L'après-midi est lancé{prenom}. {assistant} est disponible."),
    "soir": ("Bonsoir{prenom}. {assistant} est disponible.", "La journée se termine{prenom}. {assistant} reste prêt."),
    "retour": ("Bon retour{prenom}. {assistant} est prêt.", "Content de vous retrouver{prenom}. {assistant} est disponible."),
}
_ID = re.compile(r"^[a-f0-9]{16,32}$")
_CONVERSATION_ID = re.compile(r"^[a-f0-9]{32}$")
_NOM_PROCESSUS = re.compile(r"^[\w .-]{1,80}$")
_MODES = ("standard", "concentration", "presentation", "silencieux")
_MAX_CONTEXT_CHARS = 24000  # ~6 000 tokens : garde une marge sur les modèles 8k.
_VERROU_HISTORIQUE = threading.Lock()
_verrou_surveillance = threading.Lock()
_processus_precedents = None
_URLS_DEFAUT = {
    "openai-compatible": "https://api.openai.com/v1",
    "groq-responses": "https://api.groq.com/openai/v1",
    "gemini": "https://generativelanguage.googleapis.com/v1beta",
    "anthropic": "https://api.anthropic.com/v1",
    "ollama": "http://127.0.0.1:11434/v1",
}
_ROUTAGE_MODES = ("auto", "local", "cloud")
_OLLAMA_TAGS = "http://127.0.0.1:11434/api/tags"
# Mots déclenchant le cloud en mode automatique : raisonnement, code, longs documents.
_COMPLEXE = (
    "analyse", "analyser", "analyses", "comparer", "comparatif", "synthese", "rapport",
    "en detail", "raisonnement", "debog", "debug", "refactor", "optimiser", "optimisation",
    "architecture", "strategie", "plan detaille", "code", "script", "fonction", "programme",
    "traduction", "traduis", "document long", "complexe", "etapes", "multi etapes", "tableau",
)


def _section():
    return config.section("assistant")


def _identite():
    enregistree = _section().get("identite")
    enregistree = enregistree if isinstance(enregistree, dict) else {}
    return {**_IDENTITE_DEFAUT, **{k: enregistree[k] for k in _IDENTITE_DEFAUT if k in enregistree}}


def _fournisseurs_visibles(section=None):
    section = _section() if section is None else section
    resultat = []
    for fournisseur in section.get("fournisseurs", []):
        if not isinstance(fournisseur, dict) or fournisseur.get("type") not in _FOURNISSEURS:
            continue
        identifiant = str(fournisseur.get("id") or "")
        resultat.append({
            "id": identifiant,
            "nom": str(fournisseur.get("nom") or "")[:40],
            "type": fournisseur["type"],
            "modele": str(fournisseur.get("modele") or "")[:100],
            "url": str(fournisseur.get("url") or "")[:300],
            "cle_enregistree": (fournisseur["type"] == "ollama"
                                or bool(systeme.secret_lire(_cible_secret(identifiant)))),
        })
    return resultat


def _cible_secret(identifiant):
    if not _ID.fullmatch(str(identifiant or "")):
        raise ValueError("Identifiant de fournisseur invalide.")
    return "MesOutils:assistant:" + identifiant


def etat(_d=None):
    section = _section()
    fournisseurs = _fournisseurs_visibles(section)
    defaut = section.get("fournisseur_defaut")
    if not any(f["id"] == defaut for f in fournisseurs):
        defaut = ""
    configure = any(f["id"] == defaut and f["cle_enregistree"] for f in fournisseurs)
    return {
        "identite": _identite(),
        "fournisseurs": fournisseurs,
        "fournisseur_defaut": defaut,
        "moteur_configure": configure,
        "routage": _routage_etat(section, fournisseurs),
        "mode": section.get("mode") if section.get("mode") in _MODES else "standard",
        "notifications": section.get("notifications") is True,
        "son_erreurs": section.get("son_erreurs") is True,
        "surveillance": _surveillance(section),
    }


def _surveillance(section=None):
    section = _section() if section is None else section
    valeurs = section.get("surveillance")
    valeurs = valeurs if isinstance(valeurs, dict) else {}
    noms = valeurs.get("noms")
    noms = [n for n in noms if isinstance(n, str) and _NOM_PROCESSUS.fullmatch(n)] if isinstance(noms, list) else []
    intervalle = valeurs.get("intervalle")
    if intervalle not in (2, 5, 10):
        intervalle = 2
    return {"active": valeurs.get("active") is True and bool(noms), "noms": noms[:10], "intervalle": intervalle}


def mode_configurer(d):
    if not isinstance(d, dict) or d.get("mode") not in _MODES:
        raise ValueError("Mode de travail inconnu.")
    if "notifications" in d and not isinstance(d["notifications"], bool):
        raise ValueError("Réglage des notifications invalide.")
    if "son_erreurs" in d and not isinstance(d["son_erreurs"], bool):
        raise ValueError("Réglage du son invalide.")
    valeurs = {"mode": d["mode"]}
    for cle in ("notifications", "son_erreurs"):
        if cle in d:
            valeurs[cle] = d[cle]
    config.modifier_section("assistant", **valeurs)
    evenements.publier({
        "type": "assistant.mode", "source": "assistant", "state": "confirmé",
        "detail": {"mode": d["mode"]},
    })
    return etat()


def surveillance_configurer(d):
    global _processus_precedents
    if not isinstance(d, dict) or not isinstance(d.get("active"), bool):
        raise ValueError("Réglage de surveillance invalide.")
    noms = d.get("noms")
    if not isinstance(noms, list) or len(noms) > 10:
        raise ValueError("Indiquez au maximum 10 noms de processus.")
    normalises = []
    for valeur in noms:
        if not isinstance(valeur, str):
            raise ValueError("Nom de processus invalide.")
        nom = valeur.strip()
        if not _NOM_PROCESSUS.fullmatch(nom):
            raise ValueError("Nom de processus invalide.")
        if nom.casefold() not in {n.casefold() for n in normalises}:
            normalises.append(nom)
    if d["active"] and not normalises:
        raise ValueError("Indiquez au moins un nom de processus à surveiller.")
    intervalle = d.get("intervalle", 2)
    if isinstance(intervalle, bool) or not isinstance(intervalle, int) or intervalle not in (2, 5, 10):
        raise ValueError("L'intervalle doit être de 2, 5 ou 10 secondes.")
    with _verrou_surveillance:
        _processus_precedents = None
        config.modifier_section("assistant", surveillance={
            "active": d["active"], "noms": normalises, "intervalle": intervalle,
        })
    return {"surveillance": _surveillance()}


def surveiller(_d=None):
    global _processus_precedents
    reglages = _surveillance()
    if not reglages["active"]:
        return {"active": False, "demarres": [], "arretes": []}
    recherches = {nom.casefold(): nom for nom in reglages["noms"]}
    with _verrou_surveillance:
        actuels = {nom.casefold() for nom in systeme.noms_processus()} & recherches.keys()
        if _processus_precedents is None:
            _processus_precedents = actuels
            return {"active": True, "demarres": [], "arretes": []}
        demarres = sorted(recherches[nom] for nom in actuels - _processus_precedents)
        arretes = sorted(recherches[nom] for nom in _processus_precedents - actuels if nom in recherches)
        _processus_precedents = actuels
    for nom in demarres:
        evenements.publier({"type": "processus.surveille", "source": "assistant", "state": "confirmé",
                            "detail": {"action": "démarré", "nom": nom}})
    for nom in arretes:
        evenements.publier({"type": "processus.surveille", "source": "assistant", "state": "confirmé",
                            "detail": {"action": "arrêté", "nom": nom}})
    return {"active": True, "demarres": demarres, "arretes": arretes}


def configurer(d):
    if not isinstance(d, dict):
        raise ValueError("Réglages de l'assistant invalides.")
    valeurs = {}
    identite = _identite()
    for cle, maximum in (("nom", 40), ("personnalite", 500), ("ton", 120), ("voix", 120)):
        if cle not in d:
            continue
        texte = " ".join(str(d[cle] or "").split())[:maximum]
        if cle in ("nom", "personnalite", "ton") and not texte:
            raise ValueError("Ce champ ne peut pas être vide.")
        if any(ord(c) < 32 for c in texte):
            raise ValueError("Caractère de contrôle interdit.")
        identite[cle] = texte
    if "volume" in d:
        volume = d["volume"]
        if isinstance(volume, bool) or not isinstance(volume, int) or not 0 <= volume <= 100:
            raise ValueError("Le volume doit être compris entre 0 et 100.")
        identite["volume"] = volume
    if "mode_voix" in d:
        if d["mode_voix"] not in ("annonces", "silencieuse", "texte"):
            raise ValueError("Réglage de la voix inconnu.")
        identite["mode_voix"] = d["mode_voix"]
    if "mot_cle" in d:
        if d["mot_cle"] not in ("", "batcave", "jarvis"):
            raise ValueError("Mot-clé vocal inconnu.")
        identite["mot_cle"] = d["mot_cle"]
    if "actions_vocales" in d:
        if not isinstance(d["actions_vocales"], bool):
            raise ValueError("Réglage des actions vocales invalide.")
        identite["actions_vocales"] = d["actions_vocales"]
    valeurs["identite"] = identite
    config.modifier_section("assistant", **valeurs)
    return {"identite": identite}


def salutation(_d=None):
    section = _section()
    maintenant = datetime.datetime.now().astimezone()
    dernier = section.get("derniere_presence")
    absence = False
    if isinstance(dernier, str):
        try:
            precedent = datetime.datetime.fromisoformat(dernier)
            absence = maintenant - precedent > datetime.timedelta(hours=4)
        except (TypeError, ValueError):
            absence = False
    heure = maintenant.hour
    periode = "retour" if absence else (
        "nuit" if heure < 5 else "matin" if heure < 12 else "apres_midi" if heure < 18 else "soir")
    options = _SALUTATIONS[periode]
    precedente = section.get("derniere_salutation")
    choix = next((message for message in options if message != precedente), options[0])
    config.modifier_section(
        "assistant",
        derniere_salutation=choix,
        derniere_presence=maintenant.isoformat(timespec="seconds"),
    )
    return {"cle": choix, "periode": periode, "identite": _identite()}


def verifier_id(identifiant):
    if not _ID.fullmatch(str(identifiant or "")):
        raise ValueError("Identifiant de fournisseur invalide.")
    return identifiant


def _url_fournisseur(valeur, type_fournisseur):
    adresse = str(valeur or _URLS_DEFAUT[type_fournisseur]).strip().rstrip("/")
    try:
        morceaux = urllib.parse.urlsplit(adresse)
        hote = morceaux.hostname
    except ValueError:
        raise ValueError("Adresse du fournisseur invalide.") from None
    if morceaux.scheme not in ("https", "http") or not hote or morceaux.username or morceaux.password:
        raise ValueError("Adresse du fournisseur invalide.")
    if morceaux.query or morceaux.fragment:
        raise ValueError("L'adresse du fournisseur ne peut pas contenir de paramètres.")
    if morceaux.scheme == "http" and hote not in ("localhost", "127.0.0.1", "::1"):
        raise ValueError("Une adresse HTTP non chiffrée est autorisée uniquement sur ce PC.")
    return adresse


def _preparer_fournisseur(d, identifiant=None):
    if not isinstance(d, dict) or d.get("type") not in _FOURNISSEURS:
        raise ValueError("Famille de fournisseur inconnue.")
    identifiant = str(identifiant or d.get("id") or uuid.uuid4().hex)
    verifier_id(identifiant)
    section = _section()
    existants = section.get("fournisseurs")
    existants = [f for f in existants if isinstance(f, dict)] if isinstance(existants, list) else []
    ancien = next((f for f in existants if f.get("id") == identifiant), None)
    nom = " ".join(str(d.get("nom") or "").split())[:40]
    modele = " ".join(str(d.get("modele") or "").split())[:100]
    if not nom or not modele:
        raise ValueError("Indiquez un nom et un modèle.")
    url = _url_fournisseur(d.get("url") or (ancien or {}).get("url"), d["type"])
    cle = d.get("cle")
    if cle is not None:
        cle = str(cle)
        if len(cle) > 4096:
            raise ValueError("La clé est trop longue.")
    fournisseur = {"id": identifiant, "nom": nom, "type": d["type"], "modele": modele, "url": url}
    if d["type"] == "ollama":
        # Ollama écoute sur ce PC : aucune clé, aucun secret à enregistrer.
        return fournisseur, "", existants
    if not cle:
        cle = systeme.secret_lire(_cible_secret(identifiant))
    if not cle:
        raise ValueError("Indiquez une clé API avant de tester le fournisseur.")
    return fournisseur, cle, existants


def _tester_fournisseur(fournisseur, cle):
    reponse = _requete_fournisseur(
        fournisseur, cle, "Répondez uniquement par OK.", [{"role": "user", "content": "OK"}])
    try:
        _texte_reponse(fournisseur, reponse)
    finally:
        reponse.close()
    return {"connexion": True, "modele": fournisseur["modele"]}


def tester_configuration(d):
    fournisseur, cle, _ = _preparer_fournisseur(d)
    return _tester_fournisseur(fournisseur, cle)


def fournisseur_enregistrer(d):
    fournisseur, cle, existants = _preparer_fournisseur(d)
    _tester_fournisseur(fournisseur, cle)
    identifiant = fournisseur["id"]
    if d.get("cle") and not systeme.secret_ecrire(_cible_secret(identifiant), "API", cle):
        raise ValueError(f"Impossible d'enregistrer la clé dans {systeme.nom_du_coffre()}.")
    nouveaux = [f for f in existants if f.get("id") != identifiant] + [fournisseur]
    config.modifier_section("assistant", fournisseurs=nouveaux)
    return {"fournisseur": next(f for f in _fournisseurs_visibles() if f["id"] == identifiant)}


def fournisseur_definir_defaut(d):
    if not isinstance(d, dict):
        raise ValueError("Fournisseur invalide.")
    identifiant = verifier_id(d.get("id"))
    section = _section()
    fournisseur = next((f for f in _fournisseurs_visibles(section) if f["id"] == identifiant), None)
    if not fournisseur:
        raise ValueError("Fournisseur introuvable.")
    if not fournisseur["cle_enregistree"] and fournisseur["type"] != "ollama":
        raise ValueError("Enregistrez d'abord une clé API pour ce fournisseur.")
    config.modifier_section("assistant", fournisseur_defaut=identifiant)
    return etat()


def fournisseur_supprimer(d):
    if not isinstance(d, dict):
        raise ValueError("Fournisseur invalide.")
    identifiant = verifier_id(d.get("id"))
    section = _section()
    fournisseurs = section.get("fournisseurs")
    fournisseurs = [f for f in fournisseurs if isinstance(f, dict)] if isinstance(fournisseurs, list) else []
    if not any(f.get("id") == identifiant for f in fournisseurs):
        raise ValueError("Fournisseur introuvable.")
    cible = _cible_secret(identifiant)
    systeme.secret_supprimer(cible)
    if systeme.secret_lire(cible):
        raise ValueError(f"Impossible de supprimer la clé du {systeme.nom_du_coffre()}.")
    restants = [f for f in fournisseurs if f.get("id") != identifiant]
    valeurs = {"fournisseurs": restants}
    if section.get("fournisseur_defaut") == identifiant:
        valeurs["fournisseur_defaut"] = ""
    routage = _routage_etat(section, _fournisseurs_visibles(section))
    modifie = False
    if routage["local"] == identifiant:
        routage["local"] = ""
        modifie = True
    if routage["cloud"] == identifiant:
        routage["cloud"] = ""
        modifie = True
    if modifie:
        valeurs["routage"] = {k: routage[k] for k in ("mode", "local", "cloud")}
    config.modifier_section("assistant", **valeurs)
    return etat()


def _routage_etat(section=None, fournisseurs=None):
    """Réglage de routage, avec des valeurs valides même pour une ancienne configuration."""
    section = _section() if section is None else section
    fournisseurs = _fournisseurs_visibles(section) if fournisseurs is None else fournisseurs
    reglage = section.get("routage")
    reglage = reglage if isinstance(reglage, dict) else {}
    mode = reglage.get("mode") if reglage.get("mode") in _ROUTAGE_MODES else "auto"
    local_id = str(reglage.get("local") or "")
    cloud_id = str(reglage.get("cloud") or "")
    if not any(f["id"] == local_id and f["type"] == "ollama" for f in fournisseurs):
        local_id = next((f["id"] for f in fournisseurs if f["type"] == "ollama"), "")
    defaut = str(section.get("fournisseur_defaut") or "")
    if not any(f["id"] == cloud_id and f["type"] != "ollama" for f in fournisseurs):
        cloud_id = defaut if any(f["id"] == defaut and f["type"] != "ollama" for f in fournisseurs) else ""
    if not cloud_id:
        cloud_id = next((f["id"] for f in fournisseurs if f["type"] != "ollama"), "")
    return {
        "mode": mode,
        "local": local_id,
        "cloud": cloud_id,
        "local_nom": next((f["nom"] for f in fournisseurs if f["id"] == local_id), ""),
        "cloud_nom": next((f["nom"] for f in fournisseurs if f["id"] == cloud_id), ""),
    }


def routage_configurer(d):
    """Choisit le mode automatique, local ou en ligne, et les deux moteurs."""
    if not isinstance(d, dict):
        raise ValueError("Routage invalide.")
    mode = d.get("mode")
    if mode not in _ROUTAGE_MODES:
        raise ValueError("Mode de routage inconnu.")
    section = _section()
    fournisseurs = _fournisseurs_visibles(section)
    local_id = str(d.get("local") or "")
    cloud_id = str(d.get("cloud") or "")
    if local_id and not any(f["id"] == local_id and f["type"] == "ollama" for f in fournisseurs):
        raise ValueError("Le moteur local doit être une configuration Ollama enregistrée.")
    if cloud_id and not any(f["id"] == cloud_id and f["type"] != "ollama" for f in fournisseurs):
        raise ValueError("Le moteur en ligne doit être une configuration enregistrée.")
    if mode == "local" and not local_id:
        raise ValueError("Configurez d'abord Ollama pour utiliser le moteur local.")
    if mode == "cloud" and not cloud_id:
        raise ValueError("Configurez d'abord un fournisseur en ligne.")
    config.modifier_section("assistant", routage={"mode": mode, "local": local_id, "cloud": cloud_id})
    return etat()


def _directive(texte):
    """Retire un ordre de moteur en début de message et renvoie (choix, texte propre)."""
    brut = " ".join(str(texte or "").split())
    m = re.match(r"^/\s*(local|cloud|en ligne|online|hors ligne)\s*[,:]?\s*(.*)$", brut, re.IGNORECASE)
    if not m:
        m = re.match(r"^(local|hors ligne|en ligne|online|cloud|mode local|mode cloud)\s*[,:]?\s+(.+)$",
                     brut, re.IGNORECASE)
    if not m:
        if brut.casefold() in ("local", "hors ligne", "en ligne", "online", "cloud", "mode local", "mode cloud"):
            mot, reste = brut, ""
        else:
            return None, brut
    else:
        mot, reste = m.group(1), m.group(2)
    mot = _sans_accents(mot).replace("mode ", "")
    return ("local" if mot in ("local", "hors ligne") else "cloud"), reste.strip()


def _est_complexe(texte):
    """Heuristique prudente : simple par défaut, en ligne seulement si besoin."""
    if len(texte) > 800 or texte.count("\n") > 6 or "```" in texte:
        return True
    norm = _sans_accents(texte)
    return any(mot in norm for mot in _COMPLEXE)


def _routage(d, section=None):
    """Choisit le fournisseur et renvoie (fournisseur, clé, info, message nettoyé)."""
    section = _section() if section is None else section
    force, propre = _directive(d.get("message") if isinstance(d, dict) else "")
    reglage = _routage_etat(section)
    choix = force or reglage["mode"]
    raison = {
        "local": "Moteur local demandé",
        "cloud": "Moteur en ligne demandé",
    }.get(force, "")
    if not force and reglage["mode"] == "auto":
        if not reglage["local"]:
            choix = "cloud"
            raison = "Aucun moteur local configuré"
        elif _est_complexe(propre):
            choix = "cloud"
            raison = "Tâche complexe : moteur en ligne"
        else:
            choix = "local"
            raison = "Tâche simple : moteur local"
    if choix == "cloud" and not reglage["cloud"]:
        raise ValueError("Aucun fournisseur en ligne configuré. Ajoutez OpenAI dans les réglages ou utilisez /local.")
    par_id = {f["id"]: f for f in _fournisseurs_visibles(section)}
    explicite = d.get("fournisseur_id") if isinstance(d, dict) else None
    if explicite in par_id:
        cible = explicite
        choix = "local" if par_id[cible]["type"] == "ollama" else "cloud"
        raison = "Moteur choisi dans la conversation"
    else:
        cible = reglage["local"] if choix == "local" else reglage["cloud"]
        if cible not in par_id:
            defaut = str(section.get("fournisseur_defaut") or "")
            cible = defaut if defaut in par_id else next(iter(par_id), "")
    if not cible:
        raise ValueError("Aucun moteur IA n'est configuré. Ajoutez un fournisseur dans les réglages.")
    fournisseur = par_id[cible]
    cle = "" if fournisseur["type"] == "ollama" else systeme.secret_lire(_cible_secret(cible))
    if not cle and fournisseur["type"] != "ollama":
        raise ValueError(f"Clé API absente du {systeme.nom_du_coffre()}.")
    return fournisseur, cle, {
        "local": fournisseur["type"] == "ollama",
        "nom": fournisseur["nom"],
        "modele": fournisseur["modele"],
        "choix": choix,
        "raison": raison,
    }, propre


def _modeles_ollama(url=None):
    adresse = _url_fournisseur(url or _URLS_DEFAUT["ollama"], "ollama")
    morceaux = urllib.parse.urlsplit(adresse)
    cible = urllib.parse.urlunsplit((morceaux.scheme, morceaux.netloc, "/api/tags", "", ""))
    requete = urllib.request.Request(cible, headers={"User-Agent": f"Batcave/{config.VERSION}"})
    try:
        with urllib.request.urlopen(requete, timeout=6) as reponse:
            donnees = json.loads(reponse.read(1_000_000).decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, OSError, ValueError):
        raise ValueError("Service Ollama introuvable sur 127.0.0.1:11434. Démarrez Ollama, puis réessayez.") from None
    elements = donnees.get("models") if isinstance(donnees, dict) else None
    if not isinstance(elements, list):
        raise ValueError("Ollama n'a pas renvoyé de liste de modèles.")
    return sorted({str(e["name"]) for e in elements
                   if isinstance(e, dict) and isinstance(e.get("name"), str) and e["name"].strip()})


def ollama_modeles(_d=None):
    return {"installe": True, "modeles": _modeles_ollama(), "url": _URLS_DEFAUT["ollama"]}


def ollama_configurer(d=None):
    """Installe la configuration locale en un clic, sans clé API."""
    d = d if isinstance(d, dict) else {}
    modeles = _modeles_ollama(d.get("url"))
    if not modeles:
        raise ValueError("Aucun modèle Ollama détecté. Créez-en un avec « ollama create » ou « ollama pull ».")
    modele = str(d.get("modele") or "")
    if modele not in modeles:
        modele = next((m for m in modeles if "jarvis" in m.casefold()),
                      next((m for m in modeles if "qwen" in m.casefold()), modeles[0]))
    section = _section()
    existants = [f for f in section.get("fournisseurs", []) if isinstance(f, dict)]
    ancien = next((f for f in existants if f.get("type") == "ollama"), None)
    identifiant = str(ancien.get("id")) if ancien and ancien.get("id") else uuid.uuid4().hex
    fournisseur = {"id": identifiant, "nom": "Ollama local", "type": "ollama",
                   "modele": modele, "url": _URLS_DEFAUT["ollama"]}
    _tester_fournisseur(fournisseur, "")
    nouveaux = [f for f in existants if f.get("id") != identifiant] + [fournisseur]
    routage = _routage_etat(section)
    if not routage["cloud"]:
        routage["cloud"] = str(section.get("fournisseur_defaut") or "")
    config.modifier_section(
        "assistant",
        fournisseurs=nouveaux,
        fournisseur_defaut=identifiant,
        routage={k: routage[k] for k in ("mode", "local", "cloud")},
    )
    return {"modele": modele, "modeles": modeles, **etat()}


def _fournisseur_actif(identifiant=None):
    section = _section()
    identifiant = identifiant or section.get("fournisseur_defaut")
    fournisseur = next((f for f in _fournisseurs_visibles(section) if f["id"] == identifiant), None)
    if not fournisseur:
        raise ValueError("Aucun moteur IA n'est configuré. Ajoutez un fournisseur dans les réglages.")
    if fournisseur["type"] == "ollama":
        return fournisseur, ""
    cle = systeme.secret_lire(_cible_secret(identifiant))
    if not cle:
        raise ValueError(f"Clé API absente du {systeme.nom_du_coffre()}.")
    return fournisseur, cle


def _messages(d, identite):
    """Construit le contexte sans rien écrire : on n'enregistre que les échanges réussis."""
    if not isinstance(d, dict):
        raise ValueError("Message invalide.")
    texte = d.get("message")
    if not isinstance(texte, str):
        raise ValueError("Message invalide.")
    texte = texte.strip()
    if not texte or len(texte) > 6000:
        raise ValueError("Le message doit contenir de 1 à 6000 caractères.")
    identifiant = str(d.get("conversation_id") or uuid.uuid4().hex)
    if not _CONVERSATION_ID.fullmatch(identifiant):
        raise ValueError("Identifiant de conversation invalide.")
    historique = config.lire_donnees("assistant_conversations", {"conversations": []})
    conversations = historique.get("conversations") if isinstance(historique, dict) else []
    conversations = conversations if isinstance(conversations, list) else []
    conversation = next((c for c in conversations if isinstance(c, dict) and c.get("id") == identifiant), None)
    messages = conversation.get("messages", []) if conversation else []
    messages = [m for m in messages if isinstance(m, dict) and m.get("role") in ("user", "assistant")
                and isinstance(m.get("content"), str)][-29:]
    messages.append({"role": "user", "content": texte})
    # Le dernier message est toujours conservé, même s'il dépasse à lui seul la limite.
    while len(messages) > 1 and sum(len(m["content"]) for m in messages) > _MAX_CONTEXT_CHARS:
        messages.pop(0)
        # Évite de laisser une réponse du modèle en tête de conversation :
        # certains fournisseurs exigent que le premier message vienne de l'utilisateur.
        while messages and messages[0]["role"] == "assistant":
            messages.pop(0)
    systeme_prompt = (
        f"Vous êtes {identite['nom']}. Personnalité : {identite['personnalite']}. "
        f"Ton : {identite['ton']}. Nous sommes le {datetime.date.today().isoformat()}. "
        "Répondez dans la langue du message, de façon claire, concise et utile. "
        "Utilisez le Markdown lorsque cela améliore la lisibilité. "
        "Ne prétendez jamais avoir effectué une action qui n'a pas été faite."
    )
    if d.get("vocal") is True:
        systeme_prompt += (
            " Ce message arrive à l'oral : répondez en deux phrases courtes maximum, "
            "sans Markdown, sans liste ni code, avec des phrases complètes faciles à lire à voix haute."
        )
    return identifiant, systeme_prompt, messages


def _enregistrer_echange(identifiant, message, reponse):
    """Enregistre d'un seul coup la question et la réponse, après succès du fournisseur."""
    with _VERROU_HISTORIQUE:
        historique = config.lire_donnees("assistant_conversations", {"conversations": []})
        conversations = historique.get("conversations") if isinstance(historique, dict) else []
        conversations = [c for c in conversations if isinstance(c, dict)] if isinstance(conversations, list) else []
        conversation = next((c for c in conversations if c.get("id") == identifiant), None)
        messages = conversation.get("messages", []) if conversation else []
        messages = [m for m in messages if isinstance(m, dict) and m.get("role") in ("user", "assistant")
                    and isinstance(m.get("content"), str)][-38:]
        messages.extend((
            {"role": "user", "content": message[:6000]},
            {"role": "assistant", "content": reponse[:12000]},
        ))
        conversation = {"id": identifiant, "messages": messages[-40:]}
        conversations = [c for c in conversations if c.get("id") != identifiant]
        conversations.append(conversation)
        config.ecrire_donnees("assistant_conversations", {"conversations": conversations[-20:]})


def _requete_openai(fournisseur, cle, systeme_prompt, messages, flux):
    return (fournisseur["url"] + "/chat/completions",
            {"Authorization": "Bearer " + cle},
            {"model": fournisseur["modele"],
             "messages": [{"role": "system", "content": systeme_prompt}, *messages],
             "stream": flux})


def _requete_ollama(fournisseur, cle, systeme_prompt, messages, flux):
    """Ollama parle le format OpenAI sur 127.0.0.1, sans en-tête d'autorisation."""
    return (fournisseur["url"] + "/chat/completions",
            {},
            {"model": fournisseur["modele"],
             "messages": [{"role": "system", "content": systeme_prompt}, *messages],
             "stream": flux})


def _requete_groq(fournisseur, cle, systeme_prompt, messages, flux):
    return (fournisseur["url"] + "/responses",
            {"Authorization": "Bearer " + cle},
            {"model": fournisseur["modele"], "instructions": systeme_prompt,
             "input": messages, "stream": flux})


def _requete_anthropic(fournisseur, cle, systeme_prompt, messages, flux):
    return (fournisseur["url"] + "/messages",
            {"x-api-key": cle, "anthropic-version": "2023-06-01"},
            {"model": fournisseur["modele"], "max_tokens": 1200, "system": systeme_prompt,
             "messages": messages, "stream": flux})


def _requete_gemini(fournisseur, cle, systeme_prompt, messages, flux):
    adresse = fournisseur["url"] + "/models/" + urllib.parse.quote(fournisseur["modele"], safe="")
    adresse += ":streamGenerateContent" if flux else ":generateContent"
    if flux:
        adresse += "?" + urllib.parse.urlencode({"alt": "sse"})
    # La clé passe par un en-tête : elle n'apparaît ni dans l'URL ni dans les journaux.
    return (adresse, {"x-goog-api-key": cle}, {
        "systemInstruction": {"parts": [{"text": systeme_prompt}]},
        "contents": [{"role": "model" if m["role"] == "assistant" else "user",
                      "parts": [{"text": m["content"]}]} for m in messages],
        "generationConfig": {"maxOutputTokens": 1200},
    })


def _texte_openai(resultat):
    choix = resultat.get("choices")
    if not isinstance(choix, list):
        raise ValueError("Réponse JSON invalide du fournisseur IA.")
    premier = choix[0] if choix and isinstance(choix[0], dict) else {}
    message = premier.get("message") if isinstance(premier, dict) else {}
    return (message.get("content") or "") if isinstance(message, dict) else ""


def _texte_groq(resultat):
    texte = resultat.get("output_text", "")
    if texte:
        return texte
    sorties = resultat.get("output")
    parties = []
    if isinstance(sorties, list):
        for element in sorties:
            if not isinstance(element, dict) or not isinstance(element.get("content"), list):
                continue
            parties.extend(
                partie["text"] for partie in element["content"]
                if isinstance(partie, dict) and partie.get("type") == "output_text"
                and isinstance(partie.get("text"), str))
    return "".join(parties)


def _texte_anthropic(resultat):
    contenus = resultat.get("content")
    return "".join(x["text"] for x in contenus
                   if isinstance(x, dict) and x.get("type") == "text" and isinstance(x.get("text"), str)) \
        if isinstance(contenus, list) else ""


def _texte_gemini(resultat):
    candidats = resultat.get("candidates")
    if not isinstance(candidats, list):
        raise ValueError("Réponse JSON invalide du fournisseur IA.")
    premier = candidats[0] if candidats and isinstance(candidats[0], dict) else {}
    contenu = premier.get("content") if isinstance(premier, dict) else {}
    parties = contenu.get("parts") if isinstance(contenu, dict) else []
    return "".join(x["text"] for x in parties
                   if isinstance(x, dict) and isinstance(x.get("text"), str)) if isinstance(parties, list) else ""


def _morceaux_openai(resultat):
    choix = resultat.get("choices") or []
    if not isinstance(choix, list):
        raise ValueError("Flux invalide du fournisseur IA.")
    premier = choix[0] if choix and isinstance(choix[0], dict) else {}
    delta = premier.get("delta") if isinstance(premier, dict) else {}
    return (delta.get("content") or "") if isinstance(delta, dict) else ""


def _morceaux_groq(resultat):
    type_evenement = resultat.get("type")
    if type_evenement in ("error", "response.failed"):
        erreur = resultat.get("error")
        if not isinstance(erreur, dict) and isinstance(resultat.get("response"), dict):
            erreur = resultat["response"].get("error")
        message = erreur.get("message") if isinstance(erreur, dict) else None
        raise ValueError(str(message or "Le fournisseur a signalé un échec pendant le flux."))
    return (resultat.get("delta") or "") if type_evenement == "response.output_text.delta" else ""


def _morceaux_anthropic(resultat):
    delta = resultat.get("delta") or {}
    return (delta.get("text") or "") if isinstance(delta, dict) and delta.get("type") == "text_delta" else ""


def _morceaux_gemini(resultat):
    candidats = resultat.get("candidates") or []
    if not isinstance(candidats, list):
        raise ValueError("Flux invalide du fournisseur IA.")
    premier = candidats[0] if candidats and isinstance(candidats[0], dict) else {}
    contenu = premier.get("content") if isinstance(premier, dict) else {}
    parties = contenu.get("parts") if isinstance(contenu, dict) else []
    return "".join(p["text"] for p in parties
                   if isinstance(p, dict) and isinstance(p.get("text"), str)) if isinstance(parties, list) else ""


# Une famille de fournisseur = (requête, lecture JSON, lecture du flux).
_ADAPTATEURS = {
    "openai-compatible": (_requete_openai, _texte_openai, _morceaux_openai),
    "groq-responses": (_requete_groq, _texte_groq, _morceaux_groq),
    "anthropic": (_requete_anthropic, _texte_anthropic, _morceaux_anthropic),
    "gemini": (_requete_gemini, _texte_gemini, _morceaux_gemini),
    "ollama": (_requete_ollama, _texte_openai, _morceaux_openai),
}


def _adaptateur(fournisseur):
    try:
        return _ADAPTATEURS[fournisseur["type"]]
    except (KeyError, TypeError):
        raise ValueError("Famille de fournisseur inconnue.") from None


def _requete_fournisseur(fournisseur, cle, systeme_prompt, messages, flux=False):
    fabriquer, _, _ = _adaptateur(fournisseur)
    adresse, entetes, corps = fabriquer(fournisseur, cle, systeme_prompt, messages, flux)
    if flux:
        entetes["Accept"] = "text/event-stream"
    entetes["Content-Type"] = "application/json"
    entetes["User-Agent"] = f"Batcave/{config.VERSION}"
    requete = urllib.request.Request(adresse, data=json.dumps(corps).encode("utf-8"), headers=entetes, method="POST")
    try:
        return urllib.request.urlopen(requete, timeout=90)
    except urllib.error.HTTPError as erreur:
        try:
            brut = erreur.read(16_384).decode("utf-8", "replace")
        finally:
            erreur.close()
        try:
            donnees = json.loads(brut)
        except ValueError:
            donnees = None
        detail = ""
        code_fournisseur = ""
        if isinstance(donnees, dict):
            contenu = donnees.get("error", donnees)
            if isinstance(contenu, dict):
                detail = str(contenu.get("message") or contenu.get("status") or "")
                code_fournisseur = str(contenu.get("code") or contenu.get("status") or "")
        elif brut and not brut.lstrip().startswith("<"):
            detail = brut
        detail = " ".join(detail.split())
        code_fournisseur = " ".join(code_fournisseur.split())
        if cle:
            detail = detail.replace(cle, "[clé masquée]")
            code_fournisseur = code_fournisseur.replace(cle, "[clé masquée]")
        detail = detail[:500]
        code_fournisseur = code_fournisseur[:100]
        raisons = {
            400: "requête refusée : vérifiez le modèle et les paramètres",
            401: "clé API invalide ou expirée",
            403: "accès interdit : droits du compte, accès au modèle ou politique du fournisseur",
            404: "adresse ou modèle introuvable",
            429: "quota ou limite de requêtes atteint",
        }
        raison = raisons.get(erreur.code, "erreur du fournisseur")
        hote = urllib.parse.urlsplit(fournisseur["url"]).hostname or "fournisseur IA"
        message = f"{hote} — {raison} (HTTP {erreur.code})"
        if code_fournisseur and code_fournisseur != str(erreur.code) and code_fournisseur != detail:
            message += f" [{code_fournisseur}]"
        if detail and detail.casefold() != raison.casefold():
            message += f" : {detail}"
        raise ValueError(message) from None
    except urllib.error.URLError as erreur:
        motif = str(erreur.reason or "").strip()
        if cle and motif:
            motif = motif.replace(cle, "[clé masquée]")
        if motif:
            raise ValueError(f"Connexion au fournisseur impossible : {motif[:300]}") from None
        raise ValueError("Connexion au fournisseur impossible. Vérifiez l'adresse et la connexion réseau.") from None
    except (TimeoutError, OSError) as erreur:
        motif = str(erreur).strip()
        if cle and motif:
            motif = motif.replace(cle, "[clé masquée]")
        if motif:
            raise ValueError(f"Connexion au fournisseur impossible : {motif[:300]}") from None
        raise ValueError("Connexion au fournisseur impossible. Vérifiez l'adresse et la connexion réseau.") from None


def _texte_reponse(fournisseur, reponse):
    try:
        resultat = json.loads(reponse.read(1_000_000).decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        raise ValueError("Réponse JSON invalide du fournisseur IA.") from None
    if not isinstance(resultat, dict):
        raise ValueError("Réponse JSON invalide du fournisseur IA.")
    _, lire, _ = _adaptateur(fournisseur)
    texte = lire(resultat)
    if not isinstance(texte, str) or not texte:
        raise ValueError("Le fournisseur IA n'a pas renvoyé de réponse.")
    return texte[:12000]


def tester(d):
    if not isinstance(d, dict):
        raise ValueError("Fournisseur invalide.")
    fournisseur, cle = _fournisseur_actif(d.get("id"))
    return _tester_fournisseur(fournisseur, cle)


def _evenements_sse(reponse):
    """Découpe un flux SSE en charges utiles `data`, quels que soient les découpages réseau.

    Les blocs renvoyés par urllib ne suivent pas les lignes : une ligne peut être
    coupée en deux et plusieurs événements peuvent arriver dans le même bloc.
    """
    decodeur = codecs.getincrementaldecoder("utf-8")("replace")
    tampon = ""
    donnees = []

    def est_complete(contenu):
        if contenu == "[DONE]":
            return True
        try:
            json.loads(contenu)
        except ValueError:
            return False
        return True

    def livrer():
        if not donnees:
            return None
        contenu = "\n".join(donnees)
        donnees.clear()
        return contenu

    for bloc in reponse:
        if isinstance(bloc, str):
            bloc = bloc.encode("utf-8")
        tampon += decodeur.decode(bloc)
        while "\n" in tampon:
            ligne, tampon = tampon.split("\n", 1)
            ligne = ligne.rstrip("\r")
            if not ligne:
                contenu = livrer()
                if contenu is not None:
                    yield contenu
                continue
            if ligne.startswith(":") or not ligne.startswith("data:"):
                continue
            charge = ligne[5:].lstrip(" ")
            if not charge and not donnees:
                continue
            if donnees and est_complete("\n".join(donnees)):
                contenu = livrer()
                if contenu is not None:
                    yield contenu
            donnees.append(charge)
    tampon += decodeur.decode(b"", final=True)
    if tampon.rstrip("\r").startswith("data:"):
        donnees.append(tampon.rstrip("\r")[5:].lstrip(" "))
    contenu = livrer()
    if contenu is not None:
        yield contenu


def _morceaux_flux(fournisseur, reponse):
    _, _, lire_flux = _adaptateur(fournisseur)
    for contenu in _evenements_sse(reponse):
        if contenu == "[DONE]":
            return
        try:
            resultat = json.loads(contenu)
        except ValueError:
            raise ValueError("Flux invalide du fournisseur IA.") from None
        # Certains fournisseurs (Gemini derrière un proxy) envoient un tableau d'événements.
        evenements = resultat if isinstance(resultat, list) else [resultat]
        if not evenements:
            continue
        for evenement in evenements:
            if not isinstance(evenement, dict):
                raise ValueError("Flux invalide du fournisseur IA.")
            erreur = evenement.get("error")
            if isinstance(erreur, dict):
                detail = erreur.get("message") or erreur.get("status") or "Erreur du fournisseur"
                raise ValueError(str(detail)[:500])
            if isinstance(erreur, str) and erreur:
                raise ValueError(erreur[:500])
            texte = lire_flux(evenement)
            if not isinstance(texte, str):
                raise ValueError("Flux invalide du fournisseur IA.")
            if texte:
                yield texte


def flux(d):
    if not isinstance(d, dict):
        raise ValueError("Message invalide.")
    fournisseur, cle, routage, propre = _routage(d)
    if not propre:
        raise ValueError("Indiquez votre message après la commande de moteur.")
    identite = _identite()
    identifiant, systeme_prompt, messages = _messages({**d, "message": propre}, identite)
    question = messages[-1]["content"]

    def produire():
        # L'interface sait ainsi quel moteur répond avant le premier token.
        yield {"type": "moteur", **routage}
        # Envoyé avant l'appel réseau : l'UI garde l'ID même si la requête échoue.
        yield {"type": "conversation", "conversation_id": identifiant}
        reponse = _requete_fournisseur(fournisseur, cle, systeme_prompt, messages, flux=True)
        morceaux = []
        longueur = 0
        try:
            for texte in _morceaux_flux(fournisseur, reponse):
                restant = 12000 - longueur
                if restant <= 0:
                    break
                texte = texte[:restant]
                morceaux.append(texte)
                longueur += len(texte)
                yield {"type": "delta", "text": texte}
            if morceaux:
                _enregistrer_echange(identifiant, question, "".join(morceaux))
            yield {"type": "termine", "conversation_id": identifiant}
        finally:
            reponse.close()

    return produire()


def historique(_d=None):
    with _VERROU_HISTORIQUE:
        resultat = config.lire_donnees("assistant_conversations", {"conversations": []})
    conversations = resultat.get("conversations") if isinstance(resultat, dict) else []
    return {"conversations": conversations if isinstance(conversations, list) else []}


def effacer_historique(_d=None):
    with _VERROU_HISTORIQUE:
        config.ecrire_donnees("assistant_conversations", {"conversations": []})
    return {"efface": True}


def _sans_accents(texte):
    """Compare les commandes vocales sans tenir compte des accents ni de la casse."""
    return "".join(c for c in unicodedata.normalize("NFD", str(texte).casefold())
                   if not unicodedata.combining(c))


def _ordre(texte, motif):
    m = re.match(motif, texte, re.IGNORECASE)
    return m.group(1).strip() if m else ""


def _resume_journee():
    jour = taches.taches_du_jour(5)
    parties = []
    if jour["total"]:
        parties.append(f"{jour['total']} tâche{'s' if jour['total'] > 1 else ''} à suivre aujourd'hui")
        parties.extend(t.get("titre") for t in jour["taches"][:2] if t.get("titre"))
    else:
        parties.append("Aucune tâche en retard ou prévue aujourd'hui")
    aujourd_hui = datetime.date.today().isoformat()
    rendez_vous = [e for e in config.lire_donnees("agenda", [])
                   if isinstance(e, dict) and str(e.get("debut") or "").startswith(aujourd_hui)]
    if rendez_vous:
        parties.append(f"{len(rendez_vous)} rendez-vous aujourd'hui")
        premier = sorted(rendez_vous, key=lambda e: str(e.get("debut") or ""))[0]
        debut = str(premier.get("debut") or "")
        if len(debut) >= 16:
            parties.append(f"premier à {debut[11:16]}")
    return ". ".join(parties) + "."


_VUES_VOCALES = {
    "accueil": "accueil", "tableau de bord": "accueil", "dashboard": "accueil",
    "assistant": "assistant", "notes": "notes", "note": "notes",
    "tache": "taches", "taches": "taches", "agenda": "agenda", "calendrier": "agenda",
    "mails": "mails", "mail": "mails", "boite": "boite", "courrier": "mails",
    "reunion": "reunions", "reunions": "reunions", "projet": "projets", "projets": "projets",
    "github": "github", "ports": "ports", "requete": "requetes", "requetes": "requetes",
    "extrait": "extraits", "extraits": "extraits", "application": "applications",
    "applications": "applications", "reglage": "reglages", "reglages": "reglages",
    "temps": "temps", "coffre": "motsdepasse", "mot de passe": "motsdepasse",
    "mots de passe": "motsdepasse",
}


def commande(d):
    """Commande locale (sans fournisseur IA) reconnue à l'écrit comme à l'oral.

    Renvoie {"action": None} si le message n'est pas une commande connue ;
    dans ce cas l'interface poursuit avec le moteur IA configuré.
    """
    if not isinstance(d, dict):
        raise ValueError("Commande invalide.")
    texte = d.get("message")
    if not isinstance(texte, str):
        raise ValueError("Message invalide.")
    texte = " ".join(texte.split())
    if not texte or len(texte) > 6000:
        raise ValueError("Le message doit contenir de 1 à 6000 caractères.")
    confirmer = d.get("confirmer") is True
    if _identite().get("actions_vocales") is False:
        return {"action": None}
    brut = re.sub(r"^(?:batcave|jarvis)\s*[,:]?\s*", "", texte, flags=re.IGNORECASE).strip()
    norm = re.sub(r"[^a-z0-9 ]+", " ", _sans_accents(brut).replace("'", " ").replace("’", " "))
    norm = " ".join(norm.split())
    if not norm:
        return {"action": None}

    # Aller à un onglet.
    m = re.match(r"^(?:ouvre|ouvrir|va a|va|montre|affiche)\s+"
                 r"(?:(?:la|le|les|l)\s+)?(?:(?:vue|onglet)\s+)?(.+)$", norm)
    if m and m.group(1).strip() in _VUES_VOCALES:
        vue = _VUES_VOCALES[m.group(1).strip()]
        return {"action": "ouvrir", "vue": vue, "message": f"J'ouvre {vue.replace('_', ' ')}."}

    # Créer une tâche.
    tache = _ordre(brut, r"^(?:cr[eé]e|cr[eé]er|ajoute|ajouter)\s+(?:une\s+|un\s+)?"
                          r"(?:t[aâ]che|t[aâ]ches)\s*(?:de\s+|pour\s+)?(.+)$")
    if tache:
        titre = tache.strip(" :,-")[:200]
        if not titre:
            return {"action": "aide", "message": "Précisez le titre de la tâche."}
        if not confirmer:
            return {"action": "confirmer",
                    "message": f"Je vais créer la tâche « {titre} ». Dites « confirme » pour l'enregistrer."}
        creee = taches.creer_tache(titre, origine="assistant vocal")
        evenements.publier({"type": "assistant.action", "source": "assistant", "state": "confirmé",
                            "detail": {"action": "tache", "titre": titre[:120]}})
        return {"action": "tache", "id": creee.get("id", ""), "titre": titre,
                "message": f"Tâche créée : {titre}."}

    # Ajouter une note.
    note = _ordre(brut, r"^(?:ajoute|ajouter|prends|prend|cr[eé]e|cr[eé]er)\s+(?:une\s+)?"
                         r"note\s*(?:de\s+|sur\s+)?(.+)$")
    if not note:
        note = _ordre(brut, r"^note\s*:\s*(.+)$")
    if note:
        contenu = note.strip(" :,-")
        if not contenu:
            return {"action": "aide", "message": "Précisez le contenu de la note."}
        titre, sep, corps = contenu.partition(":")
        if not sep:
            titre, corps = "", contenu
        libelle = f" « {titre.strip()[:120]} »" if titre.strip() else ""
        if not confirmer:
            return {"action": "confirmer",
                    "message": f"Je vais ajouter la note{libelle}. Dites « confirme » pour l'enregistrer."}
        maintenant = datetime.datetime.now().replace(second=0, microsecond=0).strftime("%Y-%m-%dT%H:%M")
        element = {"id": uuid.uuid4().hex[:12], "titre": titre.strip()[:120],
                   "texte": (corps if sep else contenu).strip()[:4000], "genre": "texte",
                   "couleur": "#fff4c2", "elements": [], "cree": maintenant, "modifie": maintenant}
        notes = config.lire_donnees("notes", [])
        notes = notes if isinstance(notes, list) else []
        notes.append(element)
        config.ecrire_donnees("notes", notes)
        evenements.publier({"type": "assistant.action", "source": "assistant", "state": "confirmé",
                            "detail": {"action": "note", "titre": element["titre"][:80]}})
        return {"action": "note", "id": element["id"],
                "message": f"Note ajoutée{(' : ' + element['titre']) if element['titre'] else ''}."}

    # Résumé de la journée.
    if (("resume" in norm and ("journee" in norm or "jour" in norm or "aujourd" in norm))
            or ("aujourd hui" in norm and "qu est ce que" in norm)):
        return {"action": "resume", "message": "Voici votre journée. " + _resume_journee()}

    # Heure locale.
    if re.match(r"^(?:quelle|quel)\s+heure\s+est\s+il$", norm) or norm in ("heure", "l heure", "donne moi l heure"):
        return {"action": "heure", "message": f"Il est {datetime.datetime.now():%H:%M}."}

    # Arrêt de la lecture en cours.
    if norm in ("stop", "arrete", "arreter", "tais toi", "silence", "coupe la parole"):
        return {"action": "arret", "message": "Je me tais."}

    return {"action": None}


ROUTES = {
    "etat": etat,
    "commande": commande,
    "configurer": configurer,
    "salutation": salutation,
    "fournisseur_enregistrer": fournisseur_enregistrer,
    "tester_configuration": tester_configuration,
    "fournisseur_definir_defaut": fournisseur_definir_defaut,
    "fournisseur_supprimer": fournisseur_supprimer,
    "routage_configurer": routage_configurer,
    "ollama_modeles": ollama_modeles,
    "ollama_configurer": ollama_configurer,
    "tester": tester,
    "historique": historique,
    "effacer_historique": effacer_historique,
    "mode_configurer": mode_configurer,
    "surveillance_configurer": surveillance_configurer,
    "surveiller": surveiller,
}
