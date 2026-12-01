# Batcave

**[Télécharger pour Windows (Setup.exe)](https://github.com/rarianaAina/mes-outils/releases/latest/download/Batcave-Setup.exe)** · **[Télécharger pour Linux (AppImage)](https://github.com/rarianaAina/mes-outils/releases/latest/download/Batcave-x86_64.AppImage)** · rien d'autre à installer

**[Guide d'utilisation illustré](docs/GUIDE.md)** · **[Illustrated guide (English)](docs/GUIDE.en.md)**

![Accueil de Batcave](docs/images/fr/accueil.webp)

Un tableau de bord de travail pour Windows et Linux, pour tous ceux qui gèrent leur
activité seuls : freelances, assistants virtuels, assistants de direction,
développeurs. Une petite bulle flotte sur l'écran et ouvre, d'un clic, vos
tâches, contacts, devis et factures, dépenses, mails, agenda et le reste.

Au premier lancement, vous choisissez votre métier et les applications qui
vous servent, comme dans un ERP. Les autres restent disponibles dans la page
**Applications** : les activer ou les désactiver ne supprime aucune donnée.

Le tableau de bord et ses données restent sur votre PC : un petit serveur local
(`127.0.0.1:8760`, inaccessible depuis l'extérieur) et une page affichée dans
une fenêtre Edge sans barre d'adresse. Les fonctions qui se connectent à des
services (mail, GitHub, offres) ne le font qu'à votre demande. L'assistant IA
est facultatif : vous choisissez son fournisseur, sa clé reste dans le coffre
du système, et les messages ne lui sont transmis qu'en utilisant la conversation.
Interface en français ou en anglais, thème clair ou sombre, palette de commandes
(Ctrl + K).

## Les applications

**Au quotidien**
- **Mails** : Gmail, Yahoo, iCloud, Zoho, Fastmail, GMX, OVH, Orange, Free,
  La Poste ou tout serveur IMAP/SMTP ; mot de passe dans le coffre de Windows.
  Bouton « Modèle » pour insérer un texte prêt à l'emploi.
- **Tâches** : échéances, priorités, étiquettes, sous-étapes, répétitions ;
  en liste ou en tableau (glisser-déposer) ; rappel par la bulle.
- **Notes**, **Agenda** (rappels par la bulle), **Mots de passe** (coffre
  chiffré AES-256-GCM, clé tirée du mot de passe maître par scrypt).

**Clients et ventes**
- **Missions** : offres freelance et télétravail (Remotive, Remote OK,
  Himalayas, Jobicy, We Work Remotely) triées selon ce que vous cherchez
  (domaines, type, zones, niveau, salaire, mots-clés), suivi des candidatures.
- **Contacts** : personnes et entreprises, historique des échanges, relances,
  import et export CSV.
- **Devis et factures** : numérotation automatique, TVA multi-taux, remises,
  avoirs, paiements partiels, PDF, relance des impayés, import des heures de
  Temps. Montants calculés au centime près.
- **Dépenses** : budget du mois, charges fixes, épargne, statistiques, notes
  de frais avec justificatifs, export CSV.
- **Temps** : chrono par projet ou client, Pomodoro, export pour la facturation.

**Organisation**
- **Documents** : un classeur des documents importants (contrats, devis
  signés, attestations), rangés par client, avec rappel avant expiration.
- **Réunions et déplacements** : ordre du jour, compte rendu envoyé par mail,
  actions transformées en tâches, trajets et feuille de route.
- **Échéances** : abonnements, contrats, assurances, noms de domaine ; rappel
  avant chaque échéance et avant la date limite de résiliation.
- **Modèles de messages** : réponses types, relances, confirmations, avec
  variables remplies au moment de l'envoi.
- **Presse-papiers** : les 50 derniers textes copiés (en mémoire seulement).

**Développement**
- **Projets** : projets détectés (Node, Python, Django, Docker, Odoo…),
  ouverts dans VS Code, un terminal ou le navigateur ; serveurs de dev ;
  état Git ; fichiers `.env` sauvegardés dans le coffre chiffré.
- **Serveurs**, **GitHub** (dépôts, pull requests, issues, GitHub Actions),
  **Ports**, **Docker**, **Testeur d'API**, **SSH**.

**Petits outils**
- **Boîte à outils** (JWT, Base64, JSON, UUID, expressions régulières…) et
  **Extraits** (commandes favorites copiées en un clic).

## Assistant facultatif

Le bouton en haut de la fenêtre ouvre la conversation et les réglages de
l'assistant. Sans fournisseur configuré, l'identité, les salutations et les
fonctions locales restent disponibles. Pour utiliser l'IA, choisissez un
fournisseur, un modèle, saisissez sa clé et testez la connexion. La clé est
stockée dans le coffre du système, pas dans `outils.json`. Les échanges sont
conservés localement et peuvent être effacés depuis la conversation ; le texte
est transmis au fournisseur choisi uniquement lorsque vous envoyez un message.

**Ollama en local.** Si Ollama tourne sur ce PC (`127.0.0.1:11434`), le bouton
« Configurer Ollama automatiquement » détecte vos modèles, choisit de préférence
`jarvis-local`, puis active le routage : conversations et tâches simples restent
sur la machine, sans clé ni envoi en ligne. Les tâches plus complexes (code,
analyses, longs documents) partent vers le fournisseur en ligne choisi dans
« Routage IA » (OpenAI, Groq, etc.). Le bouton « OpenAI » préremplit la
configuration en ligne ; collez votre clé dans Batcave, jamais dans un chat.
Vous pouvez forcer le moteur avec `/local` ou `/cloud`, avec les boutons
« Local » / « En ligne » du panneau de conversation, ou choisir « Toujours
local » / « Toujours en ligne ». Le badge au-dessus de la conversation indique
quel moteur a répondu. Si Ollama est arrêté, Batcave le signale clairement et
n'envoie rien en ligne à votre insu. De même, si une tâche complexe demande le
cloud alors qu'aucun fournisseur en ligne n'est configuré, Batcave vous demande
d'ajouter OpenAI ou d'utiliser `/local` : il ne renvoie pas silencieusement la
tâche à Ollama.

La conversation vocale utilise la dictée et la synthèse du navigateur : aucun
pack vocal lourd n'est installé. Dites « Batcave » ou « Jarvis » pour amorcer
l'écoute, ou utilisez `Ctrl + Alt + V`. Vous pouvez choisir un préréglage
Neutre / Siri / Jarvis, un mot-clé personnalisé et interrompre la réponse en
parlant. Les commandes locales (« ouvre les notes », « résumé de la journée »,
« quelle heure est-il ? », « stop ») fonctionnent même sans fournisseur IA.
Créer une tâche ou une note demande toujours une confirmation explicite :
répondez « confirme » ou « oui » pour enregistrer, « non » pour annuler. Les
actions dans Batcave peuvent être désactivées dans les réglages.

Le mode de voix permet de garder la lecture et la dictée, de couper seulement
la lecture (« Silencieuse ») ou de désactiver les deux (« Texte seulement »).
La dictée est une fonction du navigateur et peut envoyer l'audio à un service
externe. La surveillance des processus est désactivée par défaut ; si vous
l'activez, elle compare uniquement les noms que vous indiquez et s'arrête
lorsque la page est fermée ou masquée. Aucun PID ni argument n'est lu ; les
changements récents transitent brièvement dans le bus en mémoire, sans
historique sur disque.

## Installation

**Le plus simple** : téléchargez **[Batcave-Setup.exe](https://github.com/rarianaAina/mes-outils/releases/latest/download/Batcave-Setup.exe)** et
lancez-le. Python et tout le nécessaire sont inclus, sans droits
administrateur. Windows peut afficher « Windows a protégé votre ordinateur »
(installateur non signé) : **Informations complémentaires › Exécuter quand
même**. Vos réglages et données sont dans `%APPDATA%\Mes outils`.

**Linux** (Ubuntu 24.04 et autres) : téléchargez
**[Batcave-x86_64.AppImage](https://github.com/rarianaAina/mes-outils/releases/latest/download/Batcave-x86_64.AppImage)**, rendez-le
exécutable (`chmod +x`), puis double-cliquez. Données dans
`~/.config/mes-outils`, secrets dans le trousseau du bureau. Google Chrome ou
Chromium conseillé (fenêtre sans barre d'adresse, PDF des factures).

**Depuis le code source** (pour contribuer) : Python 3.10+ avec tkinter, puis

```bat
git clone https://github.com/rarianaAina/mes-outils.git
cd mes-outils
installer.bat
```

Les données sont alors à côté du code (`outils.json`, `donnees\`, exclus du
dépôt). Pour utiliser un autre Python que celui du PATH : variable
`MES_OUTILS_PYTHON` (chemin de `pythonw.exe`).

**Construire l'installateur** : `pip install pyinstaller`, Inno Setup 6 ou 7, puis
`powershell -ExecutionPolicy Bypass -File packaging\construire.ps1`. Une
étiquette `vX.Y.Z` poussée sur GitHub le construit et le publie tout seul
(`.github/workflows/version.yml`).

## Ajouter une application

Une application = un fichier Python et un fichier JavaScript, sans toucher au
reste : voir [docs/MODULES.md](docs/MODULES.md).

## Tests

```bat
python -m unittest discover -s tests
```

## Mode d'emploi

- [Guide d'utilisation illustré](docs/GUIDE.md) ([English](docs/GUIDE.en.md))
- Tout le détail, onglet par onglet : [LISEZMOI.txt](LISEZMOI.txt)

## Licence

[MIT](LICENSE)
