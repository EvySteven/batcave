# -*- coding: utf-8 -*-
"""Bus d'événements local partagé par le tableau de bord et ses modules."""
import collections
import datetime
import json
import re
import threading

ETATS = ("demandé", "en cours", "confirmé", "échoué")
_TYPE = re.compile(r"^[a-z][a-z0-9_.-]{0,79}$")
_SOURCE = re.compile(r"^[a-z][a-z0-9_.-]{0,79}$")
_verrou = threading.Lock()
_evenements = collections.deque(maxlen=256)
_prochain_id = 1


def publier(d):
    """Ajoute un événement court au bus, sans conserver de données de session."""
    global _prochain_id
    if not isinstance(d, dict):
        raise ValueError("Événement invalide.")
    type_evenement = str(d.get("type") or "").strip()
    source = str(d.get("source") or "").strip()
    etat = d.get("state")
    if not _TYPE.fullmatch(type_evenement) or not _SOURCE.fullmatch(source):
        raise ValueError("Type ou source d'événement invalide.")
    if etat not in ETATS:
        raise ValueError("État d'événement invalide.")
    detail = d.get("detail", "")
    if not isinstance(detail, (str, int, float, bool, dict, list, type(None))):
        raise ValueError("Détail d'événement invalide.")
    if isinstance(detail, str):
        detail = detail[:300]
    elif len(json.dumps(detail, ensure_ascii=False)) > 512:
        raise ValueError("Détail d'événement trop long.")
    with _verrou:
        evenement = {
            "id": _prochain_id,
            "type": type_evenement,
            "source": source,
            "state": etat,
            "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "detail": detail,
        }
        _prochain_id += 1
        _evenements.append(evenement)
        return dict(evenement)


def lire(d=None):
    """Renvoie les événements récents après un curseur."""
    try:
        depuis = max(0, int((d or {}).get("since") or 0))
    except (TypeError, ValueError):
        raise ValueError("Curseur d'événements invalide.") from None
    with _verrou:
        evenements = [dict(e) for e in _evenements if e["id"] > depuis]
    return {"evenements": evenements, "dernier_id": evenements[-1]["id"] if evenements else depuis}


ROUTES = {"publier": publier, "lire": lire}
