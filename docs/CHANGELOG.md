# Suivi des changements

## Phase 0 — Audit et contrat d'architecture

- Date : 2026-11-15
- Livrable principal : `docs/PHASE0_AUDIT.md`
- Objectif : audit du dépôt de référence, architecture existante, risques, mesures de départ, et proposition d'intégration pour BATCAVE.
- Validation exécutée : `python -m unittest discover -s tests` (550 tests, 1 erreur / 11 skips, erreur Git dans `tests/test_github.py`).
- Mesure système de départ : CPU ~65,4 %, RAM ~7,19 Go utilisée sur 7,65 Go total.

L'audit initial est conservé comme référence de départ dans `docs/PHASE0_AUDIT.md`. L'utilisateur a autorisé l'exécution des phases suivantes sans validation intermédiaire.

## Expérience et assistant

- Nouveau thème sombre « Centre de commandement », écran de démarrage configurable et contrôle des animations réduites.
- Bus d'événements local avec états d'action et animation d'arrivée ; les événements sont bornés en mémoire et ne contiennent pas l'historique de conversation.
- Une tâche achevée publie un événement d'accomplissement réutilisable par les animations et futurs mécanismes de progression, sans ajouter de points ni conserver de profilage.
- Identité configurable, salutations variées, modes de travail, notifications/son d'erreur facultatifs et action rapide « Concentration » dans le menu de la bulle.
- Conversation IA facultative avec fournisseurs OpenAI-compatible, Gemini et Anthropic ; clés dans le coffre système, historique local, flux annulable et effaçable.
- Synthèse vocale du navigateur et dictée facultatives, avec avertissement sur la reconnaissance vocale qui peut dépendre d'un service en ligne.
- Surveillance de processus désactivée par défaut ; l'utilisateur choisit les noms et la fréquence (2 s par défaut). Le système compare uniquement les noms, sans conserver PID, arguments ou historique.
- La documentation précise maintenant que seules les fonctions locales restent sur le PC ; le contenu d'une conversation IA est envoyé au fournisseur choisi.
- Corrections de l'assistant IA : l'historique n'enregistre plus un message resté sans réponse, le contexte est borné à 24 000 caractères, Groq Responses diffuse réellement sa réponse en flux, la clé Gemini passe par un en-tête, et les réglages de voix sont appliqués.
- Les fournisseurs IA utilisent maintenant un petit tableau d'adaptateurs (requête / réponse / flux) au lieu de conditions réparties en trois endroits.
- Le saut de ligne ajouté par `secret-tool` sous Linux n'est plus inclus dans les secrets lus.
- Le flux SSE de l'assistant tolère désormais les découpages réseau, les fins de ligne CRLF, les événements regroupés et les erreurs signalées en cours de flux. La dictée ajoute au texte déjà saisi au lieu de l'écraser, et signale les refus du micro.
- L'invite système rappelle la date et demande des réponses claires, concises et véridiques ; le contexte tronqué ne commence plus par une réponse orpheline.
- Les tests couvrent maintenant ces cas de flux ainsi qu'Anthropic et Gemini en streaming ; l'agent utilisateur HTTP est aligné sur `Batcave/<version>`.
- Interface adaptative : menu hamburger avec tiroir latéral sur téléphone, en-tête compact, grilles des onglets empilées, fenêtres et panneaux cadrés à la largeur de l'écran. Le menu n'est plus compacté par hauteur sur mobile.
- Assistant vocal : conversation continue et réponses courtes, écoute au mot-clé « Batcave » ou « Jarvis », interception de la parole en cours de lecture, préréglages Neutre / Siri / Jarvis et raccourci `Ctrl + Alt + V`. Aucun pack vocal local n'est embarqué : dictée et synthèse restent celles du navigateur.
- Commandes vocales locales : ouvrir un onglet, résumé de la journée, heure locale et arrêt de la lecture fonctionnent sans fournisseur IA. Créer une tâche ou une note demande une confirmation explicite (« confirme » ou « oui » ; « non » annule) ; les actions dans Batcave peuvent être désactivées dans les réglages.
- Routage IA local/cloud : Ollama est une famille de fournisseurs sans clé, détectée automatiquement sur `127.0.0.1:11434` (modèles listés, configuration en un clic). En mode « Auto », conversations et tâches simples restent locales ; les tâches complexes partent vers le fournisseur en ligne choisi. Forçage manuel par `/local`, `/cloud`, boutons dédiés ou réglage « Toujours local/en ligne ». Le flux SSE annonce le moteur utilisé et l'interface l'affiche. Aucun basculement silencieux vers le cloud si Ollama échoue.
- Un bouton « OpenAI » préremplit le fournisseur en ligne (URL et modèle) ; la clé reste à coller dans l'interface et à enregistrer dans le coffre du système.
- Correctif de routage : en mode Auto sans fournisseur en ligne configuré, une tâche complexe demande désormais d'ajouter OpenAI ou d'utiliser `/local`, au lieu de retomber silencieusement sur Ollama avec un libellé « moteur en ligne ».

## Validation

- Suite complète : 600 tests OK, 11 ignorés ; `node --check` et `py_compile` OK.
- Interface vérifiée à 320, 390, 768 et 1200 px : aucun débordement horizontal, hamburger uniquement ≤ 700 px, voile et Échap opérationnels. La confirmation vocale a été validée dans le navigateur : aucune note créée avant « oui/confirme », annulation par « non ».
- Test de bout en bout de l'exécutable Windows livré avec Ollama local : détection des trois modèles, configuration en un clic, `/local` et tâche simple répondant `OK` via `jarvis-local:latest`, tâche complexe sans fournisseur en ligne renvoyant le message « Ajoutez OpenAI dans les réglages ou utilisez /local », et mode « Toujours local » forçant Ollama même sur une tâche complexe.
- Windows : `Batcave-Setup.exe` (21,0 Mo), SHA-256 `1FC69C820D3F081FDA70D4070621CC6EC43626D3AFC8BC1807B80524D56DE2C4`.
- Windows portable : `dist/Batcave/Batcave.exe`, SHA-256 `708A7128CBBFDFD53F7487915586F0C87E56EF819880F4B9A40DBF38202B4E05`.
- Linux : `Batcave-x86_64.AppImage` (25,9 Mo), SHA-256 `E1C117EB32D32C07181020858EF7EFE31B3FB7CD8D4B645C99E278C707D9B309` ; démarrage vérifié sous Ubuntu 22.04 avec des données propres et extraction confirmant le code de routage (`Routage IA`, `ollama_configurer`).
- Aucun réglage, identifiant du PC de construction ni clé API en clair dans `dist` (Windows et AppImage extraite).
