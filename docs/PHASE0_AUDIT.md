# Phase 0 — Audit initial et contrat d'architecture

Date : 2026-11-15

## 1. Pile technique

- Langages : Python 3.10+ pour le backend/local desktop, JavaScript + HTML + CSS pour la page intégrée.
- Frameworks et bibliothèques :
  - `tkinter` pour la bulle, les fenêtres de bureau et l'application locale ;
  - `http.server` / `ThreadingHTTPServer` pour le petit serveur local ;
  - `unittest` pour les tests ;
  - `Pillow`, `cryptography`, ainsi que `secretstorage` / `jeepney` sous Linux ;
  - navigateur système (`Edge` en Windows, `Chrome`/`Chromium` en Linux) pour la fenêtre sans barre d'adresse.
- Commande de lancement :
  - bulle / démarrage : `Mes outils.bat` -> `pythonw outil\bulle.py`
  - tableau de bord : `outil/hub.py` démarre le serveur local et ouvre la page dans un navigateur app-mode.
- Installation et packaging : script `installer.bat`, packaging PyInstaller/Inno Setup, `requirements.txt`.

## 2. Structure du dépôt

- `outil/` : cœur de l'application et des modules.
  - `hub.py` : serveur local, auto-load des modules et routage `POST /api/<module>/<action>`.
  - `systeme.py` : couche d'abstraction système (Windows/Linux), navigation, secrets, fichiers, processus.
  - `config.py` : paramètres utilisateur, données, chemins et fichiers JSON.
  - `donnees.py` : sauvegarde sûre de données et `.bak`.
  - `web/` : onglets front-end JavaScript, chargés automatiquement.
  - `bulle.py` : bulle flottante et raccourcis.
- `tests/` : suite de validation `unittest` avec mocks.
- `docs/` : documentation et guides d'utilisation.
- `outils.exemple.json` : modèle de configuration utilisateur.
- `LISEZMOI.txt` : document opérateur complet, synthèse fonctionnelle.

## 3. Structure de module et chargement automatique

Le dépôt utilise un routage modulaire côté serveur, mais il n'impose pas un triplet de fichiers à chaque fonctionnalité.

- Côté PC : `outil/<module>.py`
  - chaque module expose `ROUTES = {"action": fonction}`
  - le serveur `hub.py` charge dynamiquement le module et le route sur `POST /api/<module>/<action>`
- Côté page : les scripts de `outil/web/` sont chargés automatiquement ; `i18n.js` et `icones.js` sont chargés à part.
- Côté tests : `tests/test_<module>.py` est une convention fréquente, pas un prérequis du routeur. Les tests emploient souvent `ServeurTest` et `ConfigTemporaire`.

Exemple réel de contrat :

- `outil/requetes.py` : routes `POST /api/requetes/<action>`
- `outil/web/requetes.js` : interface d'onglet
- `tests/test_requetes.py` : validation fonctionnelle

Cette architecture est cohérente avec le principe demandé par BATCAVE : un seul dossier de module, un seul contrat de routage, chargement automatique, sans bricolage centralisé manuel.

## 4. Communication entre la page et le système d'exploitation

- Le cœur de la communication est le serveur local sur `127.0.0.1:8760`.
- `hub.py` sert la page principale (`hub.html`), gère le routage API, lance les outils, ouvre les fichiers, contrôle les ports et exécute les actions système.
- La page JavaScript appelle des endpoints via `api(...)` et reçoit des objets JSON.
- Les opérations dépendantes du système sont centralisées dans `outil/systeme.py` :
  - ouvrir un fichier / dossier / lien
  - choisir un dossier ou un fichier
  - lancer un processus sans console
  - appeler les secrets (Windows Credential Manager / Secret Service Linux)
  - ouvrir les navigateurs en mode application sans barre d'adresse
  - générer un PDF depuis une page HTML
  - arrêter un processus et ses enfants
- Les commandes exécutées sont construites avec des listes d'arguments et non avec `shell=True` lorsqu'elles viennent de la page, conformément à la sécurité demandée.

## 5. Fonctionnalités déjà présentes dans le dépôt audité

L'inventaire ci-dessous corrige les noms du premier brouillon :

- `taches.py`, `contacts.py`, `missions.py`, `factures.py`, `depenses.py`, `documents.py`, `echeances.py`, `reunions.py` et `temps.py` : activités professionnelles.
- `mail.py` sert l'interface `web/mails.js`.
- Les données de notes et d'agenda sont gérées par `donnees.py`, avec les interfaces `web/notes.js` et `web/agenda.js` ; il n'existe pas de `notes.py` ni d'`agenda.py` dans `outil/`.
- `motsdepasse.py`, `coffre.py` et `coffre_windows.py` : interface et stockage chiffré/secrets.
- `projets.py`, `ports.py`, `conteneurs.py`, `github.py`, `ssh_cles.py`, `requetes.py`, `extraits.py` et `presse_papiers.py` : outils de développement et utilitaires.
- `bulle.py` fournit la bulle flottante et ses raccourcis ; `reglages.py`, `config.py` et `systeme.py` portent les réglages et l'intégration système.

Au début de l'audit, le dépôt ne comportait pas de système de points, de badges ou de séries de productivité. Ces mécanismes ne doivent pas être supposés existants.

## 6. Stockage des données, réglages et secrets

- Paramètres et configuration : `outils.json` à côté du code dans le mode source, ou dans le dossier utilisateur (`%APPDATA%\Mes outils` sous Windows, `~/.config/mes-outils` sous Linux).
- Données applicatives : répertoire `donnees/` contenant un `*.json` par module, par exemple `notes.json`, `agenda.json`, `taches.json`.
- Écriture sûre : `config.ecrire()` / `donnees._ecrire()` utilisent `tmp` puis `os.replace`, avec `.bak` de sauvegarde.
- Secrets :
  - Windows : Gestionnaire d'identification / Credential Manager
  - Linux : Secret Service (`secretstorage` / `secret-tool`)
  - Les mots de passe et jetons ne sont pas stockés en clair dans le dépôt.

## 7. État de départ autour des événements, notifications, thèmes et traduction

### État actuel

- Bus d'événements : au moment de l'audit initial, il n'existait pas de bus transversal.
- Notifications / alertes : le système a bien un mécanisme de rappels via `donnees.rappels_dus()` et la bulle qui affiche des alertes. Cela est plus orienté « rappel de données » que « bus événementiel global ».
- Sons : pas de système centralisé de sonnerie détecté.
- Thèmes : le code supporte `auto`, `clair`, `sombre` via `config.py` et les variables CSS de `hub.html` / `web/*`.
- Paramètres : `outils.json` tient les préférences utilisateur, les applications actives, les dossiers concernés.
- Traduction : `outil/web/i18n.js` supporte des clés et dictionnaires FR/EN, avec remplacement de variables.

### Écart principal vis-à-vis du contrat de BATCAVE

Le dépôt a bien des éléments utiles, mais pas de base de type "événement système unique". Le besoin d'un moteur de notifications, de rappels générés par des événements et de gestion d'animations/voix unifiée n'est pas encore présent.

## 8. Conventions de code et commentaires

Les conventions détectées sont fortes et cohérentes :

- langue : majoritairement le français dans les classes, docstrings, messages et erreurs ;
- commentaires : explicatifs, courts, documentent le pourquoi et le contexte ;
- noms de fonctions et de variables : lisibles, orientés métier ;
- gestion des erreurs : les modules remontent `ValueError(...)` ou des exceptions de domaine spécifiques, les erreurs inconnues sont traitées en journal ;
- sécurité : la logique système est isolée dans `systeme.py` ; les modules ne se trompent pas d'API native ;
- style visuel : pas d'emoji dans l'interface, icônes de type Lucide, variables CSS pour les couleurs.

## 9. Dette technique, risques et mesure de départ

### Dette technique / risques relevés au départ

- Absence de bus d'événements unique : risque de couplage logique si on ajoute des notifications ou des réactions à des événements sans architecture centrale.
- Intégration de l'IA non prévue : le dépôt est très centré sur les outils locaux et la productivité personnelle, sans abstraction de fournisseur IA.
- Personnalisation de l'assistant : le dépôt ne contient pas de notion d'identité utilisateur nommable, de personnalité, de profil vocal ou de salutations dynamiques.
- Surveillances système : aujourd'hui, pas d'architecture dédiée de monitoring de processus, seulement une logique ponctuelle de ports / projets.
- Gamification / expérience BATCAVE : ce qui existe dans BATCAVE n'est pas présent ici ; il faudra préserver les éléments existants et ajouter l'architecture sans les supprimer.

### Mesure de départ

Mesure prise sur cette machine au moment de l'audit :

- CPU au repos (moyenne sur le système courant) : environ 65,4 %
- RAM utilisée : environ 7,19 Go sur 7,65 Go total
- RAM libre : environ 0,46 Go

Ces valeurs sont un point de départ pour la phase suivante ; elles seront comparées à la fin des phases de travail.

## 10. Vérifications d'architecture demandées

### 1) Changer de fournisseur IA sans réécrire l'assistant

- État actuel : absent.
- Écart : le dépôt n'a pas de couche d'abstraction pour différents fournisseurs.
- Changement proposé : créer une interface `assistant/ia` (ou équivalent dans la pile existante) avec un adaptateur par famille (`OpenAI-compatible`, `Gemini`, `Anthropic`), et un service qui garde un fournisseur actif dans les paramètres.

### 2) Changer le nom de l'assistant sans modifier chaque fichier

- État actuel : absent.
- Écart : le code ne contient pas de source unique d'identité.
- Changement proposé : un paramètre central `assistant.nom` et un système de gabarits pour les messages, notifications, salutations et instructions envoyées au moteur IA.

### 3) Séparer les annonces vocales des conversations écrites

- État actuel : absent.
- Écart : le dépôt ne distingue pas les annonces automatiques et les échanges conversationnels.
- Changement proposé : un canal d'annonces (automatique, événementiel) distinct du canal de conversation (manuel), avec un état de voix séparé et un mode silencieux / Focus.

### 4) Déclencher les animations depuis un gestionnaire d'événements commun

- État actuel : pas de gestionnaire central d'événements.
- Écart : l'interface est construite sur des appels à l'onglet / JS, mais pas sur une orchestration d'événements centralisée.
- Changement proposé : un seul `EventBus` ou son équivalent compatible avec la pile, sur lequel les modules publient les événements de système, puis les animations / notifications / sons / voix s'abonnent.

## 11. Proposition d'architecture d'intégration

L'architecture la plus sûre et la plus compatible avec l'existant est la suivante :

- Garder la structure actuelle de `Mes outils` (Python backend + JS front-end + modules auto-chargés + fichiers JSON) ;
- Ajouter un `EventBus` local unique dans la couche du serveur Python ;
- Introduire un `AssistantService` qui encapsule le nom, la personnalité, les salutations, les paramètres de voix et la logique IA ;
- Mettre en place une couche `IAAdapter` avec un fournisseur actif représenté par un objet de configuration ;
- Séparer les flux de conversation et d'annonces, tandis que même l'UI est générée via des modules qui écoutent le bus ;
- Conserver les dossiers `outil/*`, le `ROUTES` auto-load, le stockage local et le coffre de secrets, puisque ces principes sont déjà solidement ancrés.

### Fichiers à toucher lors des phases suivantes

- `outil/hub.py` : point d'entrée du bus et de la coordination des événements
- `outil/systeme.py` : surveillance de processus, voix, notifications, lanceurs externes
- `outil/config.py` : paramètres de l'assistant, thèmes, voix, IA, privacité
- `outil/web/i18n.js` : traductions et gabarits de message
- `outil/web/hub.html` : fenêtre principale, thèmes, navigation, état du système
- `outil/bulle.py` : interface flottante et notifications
- `outil/<module>.py` : modules d'applications qui publient / consomment des événements
- `outil/web/<module>.js` : front-end des modules et abonnements à l'événement bus si nécessaire

## 12. État de la validation

Les tests du dépôt ont été exécutés pendant l'audit :

- commande : `python -m unittest discover -s tests`
- résultat : 550 tests exécutés, 1 erreur / 11 skips
- erreur constatée : `tests/test_github.py` sur `git ls-tree -r --name-only main` ; le branchement Git du dépôt utilisé pour le test ne correspond pas à la branche par défaut attendue (`main`), ce qui est un indicateur de fragilité de test plus qu'un bug fonctionnel de l'application.

## 13. Conclusion et état après exécution

Le dépôt `Mes outils` est une bonne base pour la phase 1 : il a déjà la bonne séparation des responsabilités, le contrôle du système local, le stockage sécurisé, la logique modulaire et la séparation du code UI / code système. Le point de blocage pour BATCAVE est surtout l'absence d'une couche de coordination événementielle et d'un concept d'assistant/IA unifié ; ces deux axes doivent être traités dès la phase 1 afin de respecter les contraintes de sécurité, de performance et de personnalisation sans casser les fonctionnalités existantes.

La phase 0 a servi de référence avant les changements. L'utilisateur a ensuite autorisé l'exécution des phases sans attendre de validation intermédiaire. Les résultats actuels (bus d'événements, identité et assistant, conversation IA facultative, préférences de travail, notifications d'erreur et surveillance de processus explicitement activée) sont consignés dans `docs/CHANGELOG.md`. L'IA n'est pas activée par défaut : une conversation est envoyée au fournisseur uniquement après sa configuration par l'utilisateur.

Le dossier de travail fourni ne contient pas de métadonnées Git ; les branches et commits n'ont donc pas été utilisés. Les erreurs Git observées dans le test de référence sont liées à cette copie sans branche `main` et doivent être distinguées des régressions fonctionnelles.
