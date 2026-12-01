import os
import sys
import unittest

from aide import ServeurTest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "outil"))
import evenements  # noqa: E402


class TestEvenements(ServeurTest):
    def test_publier_et_lire_evenement_structure(self):
        with evenements._verrou:
            evenements._evenements.clear()
            evenements._prochain_id = 1
        statut, evenement = self.post("/api/evenements/publier", {
            "type": "theme.change", "source": "reglages", "state": "confirmé", "detail": {"theme": "sombre"},
        })
        self.assertEqual(statut, 200)
        self.assertEqual((evenement["type"], evenement["source"], evenement["state"]),
                         ("theme.change", "reglages", "confirmé"))
        self.assertTrue(evenement["timestamp"])
        statut, resultat = self.post("/api/evenements/lire", {"since": 0})
        self.assertEqual(statut, 200)
        self.assertEqual(resultat["evenements"][0]["id"], evenement["id"])
        self.assertEqual(resultat["dernier_id"], evenement["id"])

    def test_evenement_invalide_refuse(self):
        for evenement in (
            {"type": "../secret", "source": "ui", "state": "confirmé"},
            {"type": "app.open", "source": "ui", "state": "réussi"},
        ):
            statut, _ = self.post("/api/evenements/publier", evenement)
            self.assertEqual(statut, 400)

    def test_curseur_invalide_refuse(self):
        statut, _ = self.post("/api/evenements/lire", {"since": "invalid"})
        self.assertEqual(statut, 400)
