"use strict";
(() => {
  I18N.ajouter({
    "Assistant": "Assistant",
    "Identité et présence": "Identity and presence",
    "Nom affiché": "Display name",
    "Personnalité": "Personality",
    "Ton": "Tone",
    "Voix": "Voice",
    "Volume des annonces": "Announcement volume",
    "Mode de voix": "Voice mode",
    "Lecture vocale active": "Voice output on",
    "Silencieuse": "Silent (dictation kept)",
    "Texte seulement": "Text only (no voice)",
    "La lecture vocale concerne la synthèse et les annonces ; « Silencieuse » garde la dictée, « Texte seulement » la désactive aussi.": "Voice output covers speech and announcements; “Silent” keeps dictation, “Text only” disables it too.",
    "Enregistrer l'identité": "Save identity",
    "Enregistré": "Saved",
    "Ce nom est utilisé dans l'interface et les annonces.": "This name is used in the interface and announcements.",
    "Moteur IA": "AI engine",
    "Fournisseur": "Provider",
    "Groq Responses API": "Groq Responses API",
    "Nom de la configuration": "Configuration name",
    "Modèle": "Model",
    "Adresse du serveur compatible": "Compatible server address",
    "Clé API": "API key",
    "Afficher": "Show",
    "Masquer": "Hide",
    "Ajouter ou enregistrer": "Add or save",
    "Tester la connexion": "Test connection",
    "Tester et enregistrer": "Test and save",
    "La connexion au fournisseur a été testée avec succès.": "The provider connection was tested successfully.",
    "Définir par défaut": "Set as default",
    "Supprimer": "Delete",
    "Aucune configuration IA. Les fonctions locales restent disponibles.": "No AI configuration. Local features remain available.",
    "La clé est enregistrée dans le coffre du système.": "The key is stored in the system keychain.",
    "Le contenu de la conversation est envoyé au fournisseur IA configuré.": "Conversation content is sent to the configured AI provider.",
    "Connexion confirmée pour {modele}.": "Connection confirmed for {modele}.",
    "Configuration enregistrée": "Configuration saved",
    "Fournisseur par défaut mis à jour": "Default provider updated",
    "Moteur IA non configuré": "AI engine is not configured",
    "Identité enregistrée": "Identity saved",
    "Clé API refusée par le fournisseur (HTTP {code}).": "The provider rejected the API key (HTTP {code}).",
    "Le fournisseur IA a répondu avec l'erreur HTTP {code}.": "The AI provider returned HTTP error {code}.",
    "Le fournisseur IA est injoignable. Vérifiez la connexion et l'adresse.": "The AI provider is unreachable. Check the connection and address.",
    "Par défaut": "Default",
    "Nouvelle configuration": "New configuration",
    "Configurations enregistrées": "Saved configurations",
    "Conversation": "Conversation",
    "Nouvelle conversation": "New conversation",
    "Écrire un message…": "Write a message…",
    "Envoyer": "Send",
    "Interrompre": "Stop",
    "Effacer l'historique": "Clear history",
    "Aucun fournisseur IA n'est configuré. Les fonctions locales restent disponibles.": "No AI provider is configured. Local features remain available.",
    "La conversation est conservée sur ce PC. Son contenu sera envoyé au fournisseur choisi.": "The conversation stays on this PC. Its content will be sent to the selected provider.",
    "La reconnaissance vocale dépend du moteur du navigateur et peut utiliser un service en ligne.": "Speech recognition depends on the browser engine and may use an online service.",
    "La synthèse vocale n'est pas disponible dans ce navigateur.": "Speech synthesis is unavailable in this browser.",
    "La reconnaissance vocale n'est pas disponible dans ce navigateur.": "Speech recognition is unavailable in this browser.",
    "Micro refusé : autorisez l'accès dans les réglages du navigateur.": "Microphone denied: allow access in your browser settings.",
    "Service de dictée indisponible dans ce navigateur.": "Dictation service unavailable in this browser.",
    "Aucune parole détectée. Réessayez.": "No speech detected. Please try again.",
    "Voix système": "System voice",
    "Voix enregistrée indisponible": "Saved voice unavailable",
    "Réponse interrompue": "Response interrupted",
    "Aucune réponse reçue du fournisseur IA.": "No response received from the AI provider.",
    "Parler": "Speak",
    "Fermer": "Close",
    "Lire à voix haute": "Read aloud",
    "Flux de réponse indisponible.": "Response stream is unavailable.",
    "Flux de réponse invalide.": "Invalid response stream.",
    "Erreur du fournisseur IA.": "AI provider error.",
    "Erreur interne pendant la génération de la réponse.": "An internal error occurred while generating the response.",
    "Cette action ne peut pas être annulée.": "This action cannot be undone.",
    "Effacer": "Clear",
    "Mode de travail": "Work mode",
    "Configuration IA facultative": "Optional AI configuration",
    "Normal": "Standard",
    "Concentration": "Focus",
    "Présentation": "Presentation",
    "Silencieux": "Silent",
    "Notifications sur le bureau": "Desktop notifications",
    "Son en cas d'erreur": "Sound on errors",
    "Les notifications et les sons concernent uniquement les erreurs.": "Notifications and sounds are only used for errors.",
    "Les modes Concentration et Présentation coupent les alertes externes. Le mode Silencieux coupe les sons.": "Focus and Presentation modes suppress external alerts. Silent mode disables sounds.",
    "Autoriser les notifications dans le navigateur pour les erreurs.": "Allow browser notifications for errors.",
    "Surveillance des processus (facultative)": "Optional process monitoring",
    "Noms de processus (séparés par des virgules)": "Process names (comma-separated)",
    "Ex. code.exe, chrome.exe": "e.g. code.exe, chrome.exe",
    "Activer la surveillance": "Enable monitoring",
    "Intervalle de vérification": "Check interval",
    "Toutes les {n} secondes": "Every {n} seconds",
    "Surveillance active": "Monitoring active",
    "Surveillance désactivée": "Monitoring disabled",
    "démarré": "started",
    "arrêté": "stopped",
    "Seuls les noms indiqués sont comparés. Aucun PID ni argument n'est lu ; les changements récents transitent brièvement en mémoire, sans historique sur disque.": "Only the specified names are compared. No PID or arguments are read; recent changes pass briefly through memory, with no history written to disk.",
    "Une action a rencontré un problème.": "An action encountered a problem.",
    "Processus {nom} {action}": "Process {nom} {action}",
    "Tâche accomplie !": "Task completed!",
    "Impossible d'afficher les notifications dans ce navigateur.": "Browser notifications are unavailable.",
    "Les notifications ont été refusées par le navigateur.": "Notifications were denied by the browser.",
    "Bonne nuit{prenom}. {assistant} est disponible.": "Good night{prenom}. {assistant} is available.",
    "La nuit est calme{prenom}. {assistant} reste prêt.": "The night is quiet{prenom}. {assistant} remains ready.",
    "Bonjour{prenom}. {assistant} est prêt.": "Good morning{prenom}. {assistant} is ready.",
    "Belle matinée{prenom}. {assistant} est disponible.": "Have a good morning{prenom}. {assistant} is available.",
    "Bon après-midi{prenom}. {assistant} est prêt.": "Good afternoon{prenom}. {assistant} is ready.",
    "L'après-midi est lancé{prenom}. {assistant} est disponible.": "The afternoon is underway{prenom}. {assistant} is available.",
    "Bonsoir{prenom}. {assistant} est disponible.": "Good evening{prenom}. {assistant} is available.",
    "La journée se termine{prenom}. {assistant} reste prêt.": "The day is winding down{prenom}. {assistant} remains ready.",
    "Bon retour{prenom}. {assistant} est prêt.": "Welcome back{prenom}. {assistant} is ready.",
    "Content de vous retrouver{prenom}. {assistant} est disponible.": "Good to have you back{prenom}. {assistant} is available.",
    "Dicter": "Dictate",
    "Conversation vocale": "Voice conversation",
    "Activer la conversation vocale": "Turn on voice conversation",
    "Désactiver la conversation vocale": "Turn off voice conversation",
    "Conversation vocale active": "Voice conversation on",
    "Conversation vocale désactivée": "Voice conversation off",
    "Je vous écoute…": "I'm listening…",
    "Parlez, puis marquez une pause.": "Speak, then pause.",
    "Mot-clé": "Wake word",
    "Aucun (bouton seulement)": "None (button only)",
    "Écoute au mot-clé": "Wake-word listening",
    "Activer l'écoute au mot-clé": "Turn on wake-word listening",
    "Désactiver l'écoute au mot-clé": "Turn off wake-word listening",
    "Actions dans Batcave": "Actions in Batcave",
    "Autorise l'assistant à ouvrir un onglet, créer une tâche ou une note, donner l'heure et résumer la journée.": "Allows the assistant to open a tab, create a task or note, tell the time and summarize the day.",
    "L'écoute au mot-clé garde le micro ouvert et peut envoyer l'audio au service du navigateur.": "Wake-word listening keeps the microphone open and may send audio to the browser's service.",
    "Préréglage": "Preset",
    "Personnalisé": "Custom",
    "Siri (concis et doux)": "Siri (brief and gentle)",
    "Jarvis (formel et précis)": "Jarvis (formal and precise)",
    "Neutre (équilibré)": "Neutral (balanced)",
    "Écoute au mot-clé activée": "Wake-word listening on",
    "Écoute au mot-clé désactivée": "Wake-word listening off",
    "Action annulée.": "Action cancelled.",
    "La conversation vocale n'est pas disponible dans ce navigateur.": "Voice conversation is unavailable in this browser.",
    "Activez la conversation vocale avec le bouton ou le mot-clé.": "Turn on voice conversation with the button or the wake word.",
    "Raccourci : Ctrl + Alt + V.": "Shortcut: Ctrl + Alt + V.",
    "Mot-clé actif : dites « {mot} ».": "Wake word active: say “{mot}”.",
    "Ollama (local)": "Ollama (local)",
    "OpenAI compatible": "OpenAI compatible",
    "Adresse Ollama": "Ollama address",
    "Détecter les modèles Ollama": "Detect Ollama models",
    "Aucun modèle Ollama détecté. Démarrez Ollama puis créez un modèle avec « ollama create » ou « ollama pull ».": "No Ollama model detected. Start Ollama, then create a model with “ollama create” or “ollama pull”.",
    "Modèles détectés : {modeles}": "Detected models: {modeles}",
    "Configurer Ollama automatiquement": "Set up Ollama automatically",
    "Ollama local configuré avec {modele}.": "Local Ollama configured with {modele}.",
    "Le moteur local ne nécessite aucune clé API.": "The local engine needs no API key.",
    "« OpenAI » préremplit le fournisseur en ligne : collez votre clé ci-dessus.": "“OpenAI” fills in the online provider: paste your key above.",
    "Routage IA": "AI routing",
    "Mode": "Mode",
    "Auto (local d'abord, en ligne si complexe)": "Auto (local first, online if complex)",
    "Toujours local": "Always local",
    "Toujours en ligne": "Always online",
    "Moteur local": "Local engine",
    "Moteur en ligne": "Online engine",
    "Aucun": "None",
    "En ligne": "Online",
    "Local": "Local",
    "Forcer le moteur avec /local ou /cloud.": "Force the engine with /local or /cloud.",
    "Le routage auto garde les conversations et les tâches simples sur ce PC. Les tâches complexes vont en ligne.": "Auto routing keeps conversations and simple tasks on this PC. Complex tasks go online.",
    "Moteur utilisé pour cette réponse": "Engine used for this response",
    "Local · {modele}": "Local · {modele}",
    "En ligne · {modele}": "Online · {modele}",
    "{raison} · {modele}": "{raison} · {modele}",
  });

  const texteParDefaut = {
    personnalite: "directe et bienveillante",
    ton: "calme",
  };
  let infos;
  let salutation;
  let fournisseurChoisi = "";
  let controleurChat;
  let voixSysteme = [];
  let reconnaissanceActive;
  let reconnaissanceVocale;
  let conversationVocale = false;
  let ecouteMotCle = false;
  let phraseEnCours = "";
  let transcriptionDirecte = "";
  let minuteurSilence;
  let commandeEnAttente = "";
  let surveillanceActive = { active: false, noms: [], intervalle: 2 };
  let minuteurSurveillance;
  let sequenceSurveillance = 0;

  const style = document.createElement("style");
  style.textContent = `
    .assistant-flottant { position: fixed; z-index: 80; right: 20px; bottom: 20px; width: min(440px, calc(100vw - 32px)); height: min(680px, calc(100vh - 40px)); display: grid; grid-template-rows: auto auto auto minmax(0, 1fr) auto; gap: 10px; padding: 14px; color: var(--encre); background: var(--carte); border: 1px solid var(--ligne-forte); border-radius: 14px; box-shadow: var(--ombre-forte); opacity: 0; transform: translateY(8px); transition: opacity .2s ease, transform .2s ease; }
    .assistant-flottant.visible { opacity: 1; transform: none; }
    .assistant-entete { display: grid; gap: 8px; }
    .assistant-entete h2 { margin: 0; }
    .assistant-entete-actions { display: flex; align-items: center; flex-wrap: wrap; gap: 8px; }
    .assistant-entete-actions .btn { flex: 1 1 120px; min-width: 0; white-space: normal; }
    .assistant-actions { display: flex; align-items: center; gap: 8px; }
    .assistant-confidentialite { margin: 0; color: var(--doux); font-size: 12px; }
    .assistant-moteur { margin: 0; min-height: 17px; font-size: 12px; color: var(--violet); overflow-wrap: anywhere; }
    .assistant-moteur.cloud { color: #a05a00; }
    .assistant-moteur.local { color: #1d7a4d; }
    .assistant-messages { overflow: auto; display: flex; flex-direction: column; gap: 8px; min-height: 0; padding: 2px; }
    .assistant-message { max-width: 90%; padding: 9px 11px; border: 1px solid var(--ligne); border-radius: 10px; white-space: pre-wrap; overflow-wrap: anywhere; }
    .assistant-message.utilisateur { align-self: flex-end; background: var(--violet-clair); }
    .assistant-message.assistant { align-self: flex-start; background: var(--surface); }
    .assistant-compose { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 8px; align-items: end; }
    .assistant-compose textarea { width: 100%; min-height: 42px; max-height: 120px; resize: vertical; }
    .assistant-actions { justify-content: flex-end; flex-wrap: wrap; }
    .assistant-etat { min-height: 18px; color: var(--doux); font-size: 12px; }
    .assistant-flottant .assistant-lire { margin-top: 6px; }
    .assistant-conversation.actif { background: var(--violet-clair); color: var(--violet); border-color: var(--violet); }
    .assistant-voix { display: grid; justify-items: center; gap: 6px; padding: 8px; border: 1px dashed var(--ligne-forte); border-radius: 12px; background: var(--surface); }
    .assistant-orb { width: 34px; height: 34px; border-radius: 50%; background: radial-gradient(circle at 34% 30%, #fff9, transparent 42%), var(--violet); }
    .assistant-orb.ecoute { animation: assistant-voix-pulse 1.3s ease-out infinite; }
    @keyframes assistant-voix-pulse { 0% { box-shadow: 0 0 0 0 color-mix(in srgb, var(--violet) 45%, transparent); } 70% { box-shadow: 0 0 0 15px transparent; } 100% { box-shadow: 0 0 0 0 transparent; } }
    .assistant-transcription { min-height: 18px; text-align: center; font-size: 12.5px; color: var(--doux); overflow-wrap: anywhere; }
    @media (prefers-reduced-motion: reduce) { .assistant-orb.ecoute { animation: none; } }
    @media (max-width: 560px) { .assistant-flottant { right: 8px; bottom: 8px; width: calc(100vw - 16px); height: calc(100vh - 16px); } }
  `;
  document.head.append(style);

  async function initialiser() {
    infos = await api("/api/assistant/etat", {});
    const presence = await api("/api/assistant/salutation", {});
    salutation = presence.cle;
    window.CENTRE_ASSISTANT = { identite: infos.identite, salutation, mode: infos.mode };
    appliquerMode(infos.mode);
    demarrerSurveillance(infos.surveillance);
    horloge();
    return infos;
  }

  async function attendreVoix() {
    if (!window.speechSynthesis) return [];
    const synthese = window.speechSynthesis;
    const initiales = synthese.getVoices();
    if (initiales.length) {
      voixSysteme = initiales;
      return voixSysteme;
    }
    await new Promise(resolve => {
      let minuteur;
      const terminer = () => {
        clearTimeout(minuteur);
        synthese.removeEventListener("voiceschanged", terminer);
        resolve();
      };
      synthese.addEventListener("voiceschanged", terminer, { once: true });
      minuteur = setTimeout(terminer, 2500);
    });
    voixSysteme = synthese.getVoices();
    return voixSysteme;
  }

  function texteParle(texte) {
    return String(texte || "")
      .replace(/```[\s\S]*?```/g, " ")
      .replace(/`([^`]+)`/g, "$1")
      .replace(/!?\[([^\]]+)\]\([^)]*\)/g, "$1")
      .replace(/^\s{0,3}#{1,6}\s*/gm, "")
      .replace(/^\s*[-*+>]\s+/gm, "")
      .replace(/\*\*|__|~~/g, "")
      .replace(/[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}]/gu, "")
      .replace(/\s+/g, " ")
      .trim();
  }

  async function lireAvoix(texte, vocal = false) {
    if (!voixActivee()) return;
    if (!window.speechSynthesis || !window.SpeechSynthesisUtterance) {
      toast(t("La synthèse vocale n'est pas disponible dans ce navigateur."), "erreur");
      return;
    }
    voixSysteme = await attendreVoix();
    window.speechSynthesis.cancel();
    const identite = infos?.identite;
    const aDire = vocal ? texteParle(texte).slice(0, 700) : texte;
    const parole = new window.SpeechSynthesisUtterance(aDire);
    parole.volume = Math.max(0, Math.min(1, Number(identite?.volume ?? 80) / 100));
    const voix = voixSysteme.find(x => x.name === identite?.voix);
    if (voix) parole.voice = voix;
    else parole.lang = I18N.locale();
    window.speechSynthesis.speak(parole);
  }

  function icoMicro() {
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    svg.setAttribute("viewBox", "0 0 24 24");
    svg.setAttribute("fill", "none");
    svg.setAttribute("stroke", "currentColor");
    svg.setAttribute("stroke-width", "1.9");
    svg.setAttribute("stroke-linecap", "round");
    svg.setAttribute("class", "ico");
    svg.setAttribute("aria-hidden", "true");
    svg.innerHTML = '<path d="M12 15a3 3 0 0 0 3-3V6a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3Z"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>';
    return svg;
  }

  function sansAccents(texte) {
    return String(texte || "").normalize("NFD").replace(/\p{M}/gu, "").toLocaleLowerCase();
  }

  function majIndicateurVocale() {
    const bloc = $("#assistant-flottant .assistant-voix");
    const bouton = $("#assistant-flottant .assistant-conversation");
    const mot = $("#assistant-flottant .assistant-motcle");
    if (bouton) {
      bouton.classList.toggle("actif", conversationVocale);
      bouton.setAttribute("aria-pressed", String(conversationVocale));
      bouton.replaceChildren(icoMicro(), " ", document.createTextNode(
        t(conversationVocale ? "Désactiver la conversation vocale" : "Activer la conversation vocale")));
    }
    if (mot) {
      mot.classList.toggle("actif", ecouteMotCle);
      mot.setAttribute("aria-pressed", String(ecouteMotCle));
      mot.replaceChildren(icoMicro(), " ", document.createTextNode(
        t(ecouteMotCle ? "Désactiver l'écoute au mot-clé" : "Activer l'écoute au mot-clé")));
    }
    if (!bloc) return;
    const actif = conversationVocale || Boolean(reconnaissanceVocale);
    bloc.hidden = !actif;
    bloc.querySelector(".assistant-orb")?.classList.toggle("ecoute", actif);
    const texte = bloc.querySelector(".assistant-transcription");
    if (texte) texte.textContent = conversationVocale
      ? (transcriptionDirecte || t("Parlez, puis marquez une pause."))
      : (infos?.identite?.mot_cle ? t("Mot-clé actif : dites « {mot} ».", { mot: infos.identite.mot_cle }) : t("Je vous écoute…"));
  }

  function appliquerMode(mode) {
    const modes = ["standard", "concentration", "presentation", "silencieux"];
    const valeur = modes.includes(mode) ? mode : "standard";
    document.documentElement.dataset.mode = valeur;
    window.CENTRE_ASSISTANT = { ...(window.CENTRE_ASSISTANT || {}), mode: valeur };
  }

  function modeVoix() {
    const valeur = infos?.identite?.mode_voix || "annonces";
    return ["annonces", "silencieuse", "texte"].includes(valeur) ? valeur : "annonces";
  }

  function voixActivee() {
    return modeVoix() === "annonces";
  }

  function dicteeActivee() {
    return modeVoix() !== "texte";
  }

  function appliquerPreferencesVoix() {
    const panneau = $("#assistant-flottant");
    if (!panneau) return;
    const parler = panneau.querySelector(".assistant-parler");
    const lire = panneau.querySelector(".assistant-lire");
    if (parler) {
      parler.hidden = !dicteeActivee();
      if (parler.hidden) reconnaissanceActive?.stop();
    }
    if (lire) lire.hidden = !voixActivee();
    if (!voixActivee()) window.speechSynthesis?.cancel();
    if (!dicteeActivee()) desactiverEcoute();
    majIndicateurVocale();
  }

  function demarrerSurveillance(reglages) {
    clearTimeout(minuteurSurveillance);
    const sequence = ++sequenceSurveillance;
    surveillanceActive = reglages || { active: false, noms: [], intervalle: 2 };
    if (!surveillanceActive.active || document.hidden) return;
    minuteurSurveillance = setTimeout(async () => {
      if (sequence !== sequenceSurveillance) return;
      try { await api("/api/assistant/surveiller", {}); }
      catch (erreur) { console.error("Surveillance des processus indisponible.", erreur); }
      if (sequence === sequenceSurveillance) demarrerSurveillance(surveillanceActive);
    }, surveillanceActive.intervalle * 1000);
  }

  document.addEventListener("visibilitychange", () => demarrerSurveillance(surveillanceActive));

  function jouerSignal() {
    const Audio = window.AudioContext || window.webkitAudioContext;
    if (!Audio) return;
    const contexte = new Audio();
    const oscillateur = contexte.createOscillator();
    const gain = contexte.createGain();
    oscillateur.frequency.value = 660;
    gain.gain.setValueAtTime(0.035, contexte.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, contexte.currentTime + 0.16);
    oscillateur.connect(gain);
    gain.connect(contexte.destination);
    oscillateur.onended = () => contexte.close();
    oscillateur.start();
    oscillateur.stop(contexte.currentTime + 0.16);
  }

  function reconnaissanceDisponible() {
    return Boolean(window.SpeechRecognition || window.webkitSpeechRecognition);
  }

  function demarrerEcoute({ conversation = false, motCle = false } = {}) {
    if (!dicteeActivee()) {
      toast(t("La conversation vocale n'est pas disponible dans ce navigateur."), "erreur");
      return false;
    }
    if (!reconnaissanceDisponible()) {
      toast(t("La reconnaissance vocale n'est pas disponible dans ce navigateur."), "erreur");
      return false;
    }
    clearTimeout(minuteurSilence);
    try { reconnaissanceVocale?.stop(); } catch (erreur) { console.error(erreur); }
    reconnaissanceVocale = null;
    conversationVocale = conversation;
    ecouteMotCle = motCle;
    phraseEnCours = "";
    transcriptionDirecte = "";
    const Reconnaissance = window.SpeechRecognition || window.webkitSpeechRecognition;
    const reconnaissance = new Reconnaissance();
    reconnaissance.lang = I18N.locale();
    reconnaissance.continuous = true;
    reconnaissance.interimResults = true;
    reconnaissance.maxAlternatives = 1;
    reconnaissanceVocale = reconnaissance;
    reconnaissance.onstart = () => {
      window.speechSynthesis?.cancel();
      majIndicateurVocale();
    };
    reconnaissance.onresult = evenement => {
      let final = "", interimaire = "";
      for (let i = evenement.resultIndex; i < evenement.results.length; i += 1) {
        const resultat = evenement.results[i];
        const dit = resultat[0]?.transcript || "";
        if (resultat.isFinal) final += dit + " ";
        else interimaire += dit;
      }
      transcriptionDirecte = (final + interimaire).trim();
      if (interimaire && window.speechSynthesis?.speaking) window.speechSynthesis.cancel();
      if (final.trim()) {
        const brut = final.trim();
        const normalise = sansAccents(brut).replace(/[^a-z0-9 ]/g, " ").replace(/\s+/g, " ").trim();
        const mot = infos?.identite?.mot_cle || "";
        if (!conversationVocale && mot && normalise.includes(sansAccents(mot))) {
          conversationVocale = true;
          phraseEnCours = brut.replace(new RegExp(`^\\s*${mot}\\s*[,:]?\\s*`, "i"), "").trim();
          ouvrirChatSilencieux();
          lireAvoix(t("Je vous écoute…"), true);
        } else if (conversationVocale) {
          phraseEnCours = `${phraseEnCours} ${brut}`.replace(new RegExp(`^\\s*${mot || "§§"}\\s*[,:]?\\s*`, "i"), "").trim();
        }
        if (conversationVocale && phraseEnCours) {
          clearTimeout(minuteurSilence);
          minuteurSilence = setTimeout(() => {
            const phrase = phraseEnCours.trim();
            phraseEnCours = "";
            transcriptionDirecte = "";
            majIndicateurVocale();
            if (phrase) traiterPhraseVocale(phrase);
          }, 1400);
        }
      }
      majIndicateurVocale();
    };
    reconnaissance.onerror = evenement => {
      if (["not-allowed", "service-not-allowed"].includes(evenement.error)) {
        ecouteMotCle = false;
        conversationVocale = false;
        toast(t("Micro refusé : autorisez l'accès dans les réglages du navigateur."), "erreur");
      } else if (evenement.error !== "no-speech" && evenement.error !== "aborted") {
        toast(t("La reconnaissance vocale n'est pas disponible dans ce navigateur."), "erreur");
      }
    };
    reconnaissance.onend = () => {
      if (reconnaissanceVocale !== reconnaissance) return;
      reconnaissanceVocale = null;
      majIndicateurVocale();
      if (conversationVocale || ecouteMotCle) {
        setTimeout(() => {
          if (!reconnaissanceVocale && dicteeActivee() && (conversationVocale || ecouteMotCle)) {
            demarrerEcoute({ conversation: conversationVocale, motCle: ecouteMotCle });
          }
        }, 400);
      }
    };
    try { reconnaissance.start(); return true; }
    catch (erreur) {
      reconnaissanceVocale = null;
      conversationVocale = false;
      ecouteMotCle = false;
      toast(I18N.traduire(erreur.message || t("La reconnaissance vocale n'est pas disponible dans ce navigateur.")), "erreur");
      return false;
    }
  }

  function arreterConversation() {
    conversationVocale = false;
    phraseEnCours = "";
    transcriptionDirecte = "";
    clearTimeout(minuteurSilence);
    if (reconnaissanceVocale) {
      const enCours = reconnaissanceVocale;
      reconnaissanceVocale = null;
      try { enCours.stop(); } catch (erreur) { console.error(erreur); }
    }
    if (ecouteMotCle) setTimeout(() => {
      if (!reconnaissanceVocale && ecouteMotCle) demarrerEcoute({ conversation: false, motCle: true });
    }, 400);
    else majIndicateurVocale();
  }

  function desactiverEcoute() {
    conversationVocale = false;
    ecouteMotCle = false;
    phraseEnCours = "";
    transcriptionDirecte = "";
    clearTimeout(minuteurSilence);
    if (reconnaissanceVocale) {
      const enCours = reconnaissanceVocale;
      reconnaissanceVocale = null;
      try { enCours.stop(); } catch (erreur) { console.error(erreur); }
    }
    majIndicateurVocale();
  }

  async function ouvrirChatSilencieux() {
    const panneau = $("#assistant-flottant");
    if (!panneau || panneau.hidden) await ouvrirChat();
  }

  async function traiterPhraseVocale(phrase) {
    await ouvrirChatSilencieux();
    const panneau = $("#assistant-flottant");
    if (panneau?.traiter) await panneau.traiter(phrase, true);
  }

  async function basculerConversation() {
    if (conversationVocale) {
      arreterConversation();
      toast(t("Conversation vocale désactivée"));
      return;
    }
    await ouvrirChatSilencieux();
    if (demarrerEcoute({ conversation: true, motCle: ecouteMotCle })) {
      toast(t("Conversation vocale active"));
      lireAvoix(t("Je vous écoute…"), true);
      majIndicateurVocale();
    }
  }

  function basculerMotCle() {
    if (ecouteMotCle) {
      const garderConversation = conversationVocale;
      desactiverEcoute();
      if (garderConversation) demarrerEcoute({ conversation: true, motCle: false });
      toast(t("Écoute au mot-clé désactivée"));
      return;
    }
    if (demarrerEcoute({ conversation: conversationVocale, motCle: true })) {
      toast(t("Écoute au mot-clé activée"));
      majIndicateurVocale();
    }
  }

  CENTRE_EVENTS.subscribe("*", evenement => {
    if (evenement.state !== "échoué") return;
    const mode = infos?.mode || "standard";
    if (infos?.notifications && document.hidden && !["concentration", "presentation"].includes(mode) &&
        "Notification" in window && Notification.permission === "granted") {
      try { new Notification(t("Centre de commandement"), { body: t("Une action a rencontré un problème.") }); }
      catch (erreur) { console.error("Notification du bureau indisponible.", erreur); }
    }
    if (infos?.son_erreurs && voixActivee() && !["silencieux", "presentation", "concentration"].includes(mode)) {
      try { jouerSignal(); } catch (erreur) { console.error("Signal sonore indisponible.", erreur); }
    }
  });
  CENTRE_EVENTS.subscribe("assistant.mode", evenement => {
    if (evenement.state === "confirmé" && evenement.detail?.mode) {
      infos = { ...(infos || {}), mode: evenement.detail.mode };
      appliquerMode(evenement.detail.mode);
    }
  });
  CENTRE_EVENTS.subscribe("processus.surveille", evenement => {
    if (evenement.state !== "confirmé" || !evenement.detail?.nom || !evenement.detail?.action) return;
    toast(t("Processus {nom} {action}", {
      nom: evenement.detail.nom,
      action: I18N.traduire(evenement.detail.action),
    }), "", 3500);
  });
  CENTRE_EVENTS.subscribe("accomplissement.tache", evenement => {
    if (evenement.state === "confirmé") toast(t("Tâche accomplie !"), "succes", 1800);
  });

  function construireChat() {
    let panneau = $("#assistant-flottant");
    if (panneau) return panneau;
    const messages = el("div", { class: "assistant-messages", "aria-live": "polite" });
    const etatChat = el("div", { class: "assistant-etat", role: "status" });
    const saisie = el("textarea", { maxlength: 6000, placeholder: t("Écrire un message…"), "aria-label": t("Écrire un message…") });
    const boutonEnvoyer = el("button", { class: "btn principal", onclick: envoyer }, t("Envoyer"));
    const boutonParler = el("button", { class: "btn assistant-parler", title: "Dicter" }, icone("message-square"), " ", t("Dicter"));
    const boutonConversation = el("button", { class: "btn assistant-conversation", type: "button", title: t("Conversation vocale"), "aria-pressed": "false", onclick: basculerConversation },
      icoMicro(), " ", t("Activer la conversation vocale"));
    const boutonMotCle = el("button", { class: "btn discret assistant-motcle", type: "button", title: t("Écoute au mot-clé"), "aria-pressed": "false", onclick: basculerMotCle },
      icoMicro(), " ", t("Activer l'écoute au mot-clé"));
    const blocVoix = el("div", { class: "assistant-voix", hidden: "" },
      el("div", { class: "assistant-orb", "aria-hidden": "true" }),
      el("div", { class: "assistant-transcription", "aria-live": "polite" }, t("Parlez, puis marquez une pause.")));
    const boutonArreter = el("button", { class: "btn", hidden: "", onclick: () => controleurChat?.abort() }, t("Interrompre"));
    const boutonEffacer = el("button", { class: "btn discret", onclick: effacer }, t("Effacer l'historique"));
    const boutonNouveau = el("button", { class: "btn discret", onclick: () => {
      window.CENTRE_ASSISTANT.conversation = "";
      commandeEnAttente = "";
      messages.replaceChildren();
      etatChat.textContent = "";
      saisie.focus();
    } }, t("Nouvelle conversation"));
    const badgeMoteur = el("p", { class: "assistant-moteur", role: "status",
      title: t("Moteur utilisé pour cette réponse") }, "");
    const forcer = ordre => {
      const reste = saisie.value.trim().replace(/^\/\s*(?:local|cloud|en ligne|online|hors ligne)\s*/i, "").trim();
      saisie.value = `/${ordre}` + (reste ? " " + reste : "");
      saisie.focus();
    };
    const boutonLocal = el("button", { class: "btn petit discret", type: "button", title: t("Forcer le moteur avec /local ou /cloud."),
      onclick: () => forcer("local") }, t("Local"));
    const boutonCloud = el("button", { class: "btn petit discret", type: "button", title: t("Forcer le moteur avec /local ou /cloud."),
      onclick: () => forcer("cloud") }, t("En ligne"));
    panneau = el("section", { id: "assistant-flottant", class: "assistant-flottant", role: "dialog",
      "aria-label": t("Conversation"), hidden: "" },
      el("div", { class: "assistant-entete" },
        el("h2", {}, icone("message-square"), " ", t("Conversation")),
        el("div", { class: "assistant-entete-actions" },
          boutonConversation,
          boutonMotCle,
          boutonNouveau,
          boutonEffacer,
          el("button", { class: "icone-btn", type: "button", title: "Fermer", "aria-label": "Fermer", onclick: fermerChat }, icone("x")))),
      el("p", { class: "assistant-confidentialite" }, t("La conversation est conservée sur ce PC. Son contenu sera envoyé au fournisseur choisi.")),
      badgeMoteur,
      blocVoix,
      messages,
      el("div", {},
        etatChat,
        el("div", { class: "assistant-compose" }, saisie, el("div", { class: "assistant-actions" }, boutonParler, boutonEnvoyer)),
        el("div", { class: "assistant-actions" }, boutonLocal, boutonCloud, boutonArreter)));

    async function traiterMessage(texteBrut, vocal = false) {
      const texte = String(texteBrut || "").trim();
      if (!texte || controleurChat) return;
      const utilisateur = el("div", { class: "assistant-message utilisateur" }, texte);
      const sortie = el("span", { class: "assistant-texte" });
      const reponse = el("div", { class: "assistant-message assistant" }, sortie);
      messages.append(utilisateur, reponse);
      messages.scrollTop = messages.scrollHeight;
      etatChat.textContent = "";
      badgeMoteur.textContent = "";
      badgeMoteur.className = "assistant-moteur";

      // Les commandes locales fonctionnent même sans fournisseur IA.
      let messageAEnvoyer = texte;
      let confirmerCommande = false;
      const normalise = sansAccents(texte).replace(/[^a-z0-9 ]/g, " ").replace(/\s+/g, " ").trim();
      if (commandeEnAttente && ["oui", "confirme", "confirmer", "d accord", "vas y", "allez"].includes(normalise)) {
        messageAEnvoyer = commandeEnAttente;
        commandeEnAttente = "";
        confirmerCommande = true;
      } else if (commandeEnAttente && ["non", "annule", "annuler", "stop"].includes(normalise)) {
        commandeEnAttente = "";
        sortie.textContent = t("Action annulée.");
        lireAvoix(sortie.textContent, vocal || voixActivee());
        return;
      } else {
        // Toute autre phrase remplace la confirmation en attente.
        commandeEnAttente = "";
      }
      let commande = null;
      try { commande = await api("/api/assistant/commande", { message: messageAEnvoyer, confirmer: confirmerCommande }); }
      catch (erreur) { console.error("Commande locale indisponible.", erreur); }
      if (commande?.action === "confirmer") {
        commandeEnAttente = messageAEnvoyer;
        sortie.textContent = commande.message || "";
        messages.scrollTop = messages.scrollHeight;
        lireAvoix(sortie.textContent, vocal || voixActivee());
        return;
      }
      commandeEnAttente = "";
      if (commande?.action) {
        sortie.textContent = commande.message || "";
        CENTRE_EVENTS.publish("assistant.action", "assistant", "confirmé", commande.action);
        if (commande.action === "arret") window.speechSynthesis?.cancel();
        if (commande.action === "ouvrir" && commande.vue && window.VUES?.[commande.vue]) montrerVue(commande.vue);
        messages.scrollTop = messages.scrollHeight;
        lireAvoix(commande.message || "", vocal || voixActivee());
        return;
      }
      if (!infos?.moteur_configure) {
        sortie.textContent = t("Aucun fournisseur IA n'est configuré. Les fonctions locales restent disponibles.");
        etatChat.textContent = sortie.textContent;
        return;
      }

      controleurChat = new AbortController();
      boutonEnvoyer.disabled = true;
      boutonArreter.hidden = false;
      boutonNouveau.disabled = true;
      boutonEffacer.disabled = true;
      boutonParler.disabled = true;
      reconnaissanceActive?.stop();
      reconnaissanceActive = null;
      let recu = false;
      try {
        const resultat = await fetch("/api/assistant/stream", {
          method: "POST",
          headers: { "Content-Type": "application/json", "X-Mes-Outils": "1" },
          body: JSON.stringify({ message: texte, conversation_id: window.CENTRE_ASSISTANT.conversation || undefined, vocal: Boolean(vocal || conversationVocale) }),
          signal: controleurChat.signal,
        });
        if (!resultat.ok) {
          const corps = await resultat.json().catch(() => ({}));
          throw new Error(I18N.traduire(corps.erreur || "Erreur " + resultat.status));
        }
        if (!resultat.body) throw new Error(t("Flux de réponse indisponible."));
        const lecteur = resultat.body.getReader();
        const decodeur = new TextDecoder();
        let tampon = "";
        let conversation = "";
        const traiter = trame => {
          const lignes = trame.split(/\r?\n/).filter(x => x.startsWith("data:"));
          if (!lignes.length) return;
          const charge = lignes.map(x => x.slice(5).replace(/^ /, "")).join("\n").trim();
          if (!charge || charge === "[DONE]") return;
          let evenement;
          try { evenement = JSON.parse(charge); }
          catch { throw new Error(t("Flux de réponse invalide.")); }
          if (evenement.type === "moteur") {
            const libelle = evenement.local ? t("Local · {modele}", { modele: evenement.modele })
              : t("En ligne · {modele}", { modele: evenement.modele });
            badgeMoteur.textContent = evenement.raison ? `${evenement.raison} · ${evenement.modele}` : libelle;
            badgeMoteur.className = "assistant-moteur " + (evenement.local ? "local" : "cloud");
          } else if (evenement.type === "conversation") {
            conversation = evenement.conversation_id;
            window.CENTRE_ASSISTANT.conversation = conversation;
          } else if (evenement.type === "delta") {
            sortie.textContent += evenement.text;
            recu = true;
            messages.scrollTop = messages.scrollHeight;
          } else if (evenement.type === "termine") {
            conversation = evenement.conversation_id;
          } else if (evenement.type === "erreur") {
            throw new Error(I18N.traduire(evenement.message || "Erreur du fournisseur IA."));
          }
        };
        while (true) {
          const bloc = await lecteur.read();
          if (bloc.done) break;
          tampon += decodeur.decode(bloc.value, { stream: true });
          let separateur = /\r?\n\r?\n/.exec(tampon);
          while (separateur) {
            traiter(tampon.slice(0, separateur.index));
            tampon = tampon.slice(separateur.index + separateur[0].length);
            separateur = /\r?\n\r?\n/.exec(tampon);
          }
        }
        tampon += decodeur.decode();
        if (tampon.trim()) traiter(tampon);
        if (conversation) window.CENTRE_ASSISTANT.conversation = conversation;
        if (!recu) throw new Error(t("Aucune réponse reçue du fournisseur IA."));
        const boutonLire = el("button", { class: "btn petit assistant-lire", onclick: () => lireAvoix(sortie.textContent) },
          icone("bell"), " ", t("Lire à voix haute"));
        boutonLire.hidden = !voixActivee() && !vocal;
        reponse.append(boutonLire);
        if (vocal || conversationVocale) lireAvoix(sortie.textContent, true);
      } catch (erreur) {
        if (!recu) reponse.remove();
        if (controleurChat.signal.aborted) etatChat.textContent = t("Réponse interrompue");
        else {
          etatChat.textContent = erreur.message;
          toast(erreur.message, "erreur");
        }
      } finally {
        controleurChat = null;
        boutonEnvoyer.disabled = false;
        boutonArreter.hidden = true;
        boutonNouveau.disabled = false;
        boutonEffacer.disabled = false;
        boutonParler.disabled = false;
        saisie.focus();
      }
    }

    async function envoyer() {
      const texte = saisie.value.trim();
      if (!texte) return;
      saisie.value = "";
      await traiterMessage(texte, conversationVocale);
    }

    async function effacer() {
      if (!await confirmer(icone("trash-2"), t("Effacer l'historique"), t("Cette action ne peut pas être annulée."), t("Effacer"))) return;
      try {
        await api("/api/assistant/effacer_historique", {});
        window.CENTRE_ASSISTANT.conversation = "";
        commandeEnAttente = "";
        messages.replaceChildren();
        etatChat.textContent = "";
      } catch (erreur) { toast(erreur.message, "erreur"); }
    }

    boutonParler.title = t("Dicter");
    boutonParler.setAttribute("aria-label", t("Dicter"));
    boutonParler.onclick = () => {
      const Reconnaissance = window.SpeechRecognition || window.webkitSpeechRecognition;
      if (!Reconnaissance) {
        toast(t("La reconnaissance vocale n'est pas disponible dans ce navigateur."), "erreur");
        return;
      }
      if (reconnaissanceActive) { reconnaissanceActive.stop(); reconnaissanceActive = null; }
      const reconnaissance = new Reconnaissance();
      reconnaissance.lang = I18N.locale();
      reconnaissance.continuous = false;
      reconnaissance.interimResults = false;
      reconnaissanceActive = reconnaissance;
      reconnaissance.onresult = e => {
        const dicte = Array.from(e.results).map(resultat => resultat[0]?.transcript || "").join(" ").trim();
        if (!dicte) return;
        const actuel = saisie.value.trimEnd();
        saisie.value = actuel ? `${actuel} ${dicte}` : dicte;
        saisie.focus();
        saisie.setSelectionRange(saisie.value.length, saisie.value.length);
      };
      reconnaissance.onerror = evenement => {
        const motifs = {
          "not-allowed": t("Micro refusé : autorisez l'accès dans les réglages du navigateur."),
          "service-not-allowed": t("Service de dictée indisponible dans ce navigateur."),
          "no-speech": t("Aucune parole détectée. Réessayez."),
        };
        toast(motifs[evenement.error] || t("La reconnaissance vocale n'est pas disponible dans ce navigateur."), "erreur");
      };
      reconnaissance.onend = () => { if (reconnaissanceActive === reconnaissance) reconnaissanceActive = null; };
      try { reconnaissance.start(); }
      catch (erreur) { reconnaissanceActive = null; toast(I18N.traduire(erreur.message), "erreur"); }
    };
    saisie.addEventListener("keydown", e => {
      if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); envoyer(); }
    });
    panneau.envoyer = envoyer;
    panneau.traiter = traiterMessage;
    panneau.messages = messages;
    panneau.moteur = badgeMoteur;
    document.body.append(panneau);
    appliquerPreferencesVoix();
    majIndicateurVocale();
    return panneau;
  }

  async function ouvrirChat() {
    const panneau = construireChat();
    if (!panneau.hidden) { fermerChat(); return; }
    try {
      infos = await api("/api/assistant/etat", {});
      window.CENTRE_ASSISTANT = { ...(window.CENTRE_ASSISTANT || {}), identite: infos.identite };
      appliquerMode(infos.mode);
      appliquerPreferencesVoix();
      demarrerSurveillance(infos.surveillance);
      const saisie = panneau.querySelector("textarea");
      const envoyer = panneau.querySelector(".assistant-compose .btn.principal");
      const messages = panneau.messages;
      const etatChat = panneau.querySelector(".assistant-etat");
      const historique = await api("/api/assistant/historique", {});
      const dernier = historique.conversations.slice(-1)[0];
      messages.replaceChildren();
      if (dernier) {
        window.CENTRE_ASSISTANT.conversation = dernier.id;
        for (const message of dernier.messages || []) {
          messages.append(el("div", { class: "assistant-message " + (message.role === "user" ? "utilisateur" : "assistant") }, message.content));
        }
      }
      envoyer.disabled = false;
      etatChat.textContent = infos.moteur_configure ? "" : t("Aucun fournisseur IA n'est configuré. Les fonctions locales restent disponibles.");
      const routage = infos.routage || {};
      if (panneau.moteur && routage.mode === "local" && routage.local_nom) {
        panneau.moteur.textContent = `${t("Moteur local")} · ${routage.local_nom}`;
        panneau.moteur.className = "assistant-moteur local";
      } else if (panneau.moteur && routage.mode === "cloud" && routage.cloud_nom) {
        panneau.moteur.textContent = `${t("Moteur en ligne")} · ${routage.cloud_nom}`;
        panneau.moteur.className = "assistant-moteur cloud";
      }
      panneau.hidden = false;
      requestAnimationFrame(() => panneau.classList.add("visible"));
      saisie.focus();
    } catch (erreur) { toast(erreur.message, "erreur"); }
  }

  function fermerChat() {
    const panneau = $("#assistant-flottant");
    if (!panneau || panneau.hidden) return;
    controleurChat?.abort();
    reconnaissanceActive?.stop();
    reconnaissanceActive = null;
    window.speechSynthesis?.cancel();
    panneau.classList.remove("visible");
    setTimeout(() => { panneau.hidden = true; }, 240);
  }

  document.addEventListener("keydown", e => {
    if (e.key === "Escape" && !$("#voile")?.classList.contains("visible")) fermerChat();
    if (e.ctrlKey && e.altKey && (e.key === "v" || e.key === "V")) {
      e.preventDefault();
      basculerConversation();
    }
  });

  async function enregistrer(valeurs) {
    const evenements = Object.keys(valeurs).map(cle =>
      CENTRE_EVENTS.publish("assistant.identite", "assistant", "demandé", cle));
    try {
      const resultat = await api("/api/assistant/configurer", valeurs);
      await Promise.all(evenements);
      for (const cle of Object.keys(valeurs)) CENTRE_EVENTS.publish("assistant.identite", "assistant", "confirmé", cle);
      infos.identite = resultat.identite;
      window.CENTRE_ASSISTANT = { ...(window.CENTRE_ASSISTANT || {}), identite: infos.identite, salutation };
      appliquerPreferencesVoix();
      horloge();
      toast(t("Enregistré"), "succes", 1400);
    } catch (erreur) {
      for (const cle of Object.keys(valeurs)) CENTRE_EVENTS.publish("assistant.identite", "assistant", "échoué", cle);
      toast(erreur.message, "erreur");
    }
  }

  function carteFournisseur() {
    const types = [
      ["openai-compatible", "OpenAI compatible"],
      ["groq-responses", "Groq Responses API"],
      ["gemini", "Gemini"],
      ["anthropic", "Anthropic"],
      ["ollama", "Ollama (local)"],
    ];
    const choix = el("select", {}, types.map(([id, nom]) => el("option", { value: id }, nom)));
    const nom = el("input", { maxlength: 40, placeholder: "Cloud personnel" });
    const modele = el("input", { maxlength: 100, placeholder: "Nom du modèle" });
    const url = el("input", { maxlength: 300, placeholder: "https://…" });
    const cle = el("input", { type: "password", maxlength: 4096, autocomplete: "new-password" });
    const champCle = el("label", { class: "champ" }, t("Clé API"), cle);
    const listeModeles = el("datalist", { id: "modeles-ollama-" + Math.random().toString(36).slice(2) });
    modele.setAttribute("list", listeModeles.id);
    const decouverte = el("p", { class: "aide", role: "status" }, "");
    const revelation = el("button", { class: "btn discret", type: "button", onclick: () => {
      const visible = cle.type === "password";
      cle.type = visible ? "text" : "password";
      revelation.textContent = t(visible ? "Masquer" : "Afficher");
    } }, t("Afficher"));
    const liste = el("div", { class: "liste-reg" });
    const retour = el("p", { class: "aide", role: "status" });
    const selecteur = el("select", { onchange: () => remplir() });

    const urlOllama = "http://127.0.0.1:11434/v1";

    function majType() {
      const local = choix.value === "ollama";
      champCle.hidden = local;
      revelation.hidden = local;
      if (local && (!url.value || !url.value.startsWith("http://127.0.0.1:"))) url.value = urlOllama;
    }

    const boutonDetecter = el("button", { class: "btn", type: "button", onclick: async () => {
      try {
        const r = await api("/api/assistant/ollama_modeles", {});
        listeModeles.replaceChildren(...r.modeles.map(m => el("option", { value: m })));
        decouverte.textContent = r.modeles.length
          ? t("Modèles détectés : {modeles}", { modeles: r.modeles.join(", ") })
          : t("Aucun modèle Ollama détecté. Démarrez Ollama puis créez un modèle avec « ollama create » ou « ollama pull ».");
        if (r.modeles.length && !modele.value) modele.value = r.modeles[0];
      } catch (erreur) { decouverte.textContent = erreur.message; }
    } }, t("Détecter les modèles Ollama"));
    const boutonOpenAI = el("button", { class: "btn discret", type: "button", onclick: () => {
      choix.value = "openai-compatible";
      nom.value = "OpenAI";
      modele.value = "gpt-4o-mini";
      url.value = "https://api.openai.com/v1";
      majType();
      cle.focus();
    } }, "OpenAI");
    const boutonInstaller = el("button", { class: "btn principal", type: "button", onclick: async () => {
      try {
        const r = await api("/api/assistant/ollama_configurer", {});
        infos = r;
        fournisseurChoisi = r.routage.local;
        await actualiser();
        CENTRE_EVENTS.publish("assistant.routage", "assistant", "confirmé", "ollama");
        decouverte.textContent = t("Ollama local configuré avec {modele}.", { modele: r.modele });
        toast(decouverte.textContent, "succes");
      } catch (erreur) { decouverte.textContent = erreur.message; toast(erreur.message, "erreur", 8000); }
    } }, t("Configurer Ollama automatiquement"));

    function remplir() {
      fournisseurChoisi = selecteur.value;
      const f = infos.fournisseurs.find(x => x.id === fournisseurChoisi);
      choix.value = f?.type || choix.value || "openai-compatible";
      if (!f) {
        nom.value = "";
        modele.value = "";
        url.value = "";
      } else {
        nom.value = f.nom;
        modele.value = f.modele;
        url.value = f.url;
      }
      cle.value = "";
      cle.type = "password";
      revelation.textContent = t("Afficher");
      majType();
    }

    async function actualiser() {
      infos = await api("/api/assistant/etat", {});
      selecteur.replaceChildren(
        el("option", { value: "" }, t("Nouvelle configuration")),
        ...infos.fournisseurs.map(f => el("option", { value: f.id }, `${f.nom} · ${f.modele}${f.cle_enregistree ? "" : " · " + t("Moteur IA non configuré")}`)));
      selecteur.value = fournisseurChoisi;
      remplir();
      liste.replaceChildren(...infos.fournisseurs.map(f => el("div", {},
        el("span", {}, `${f.nom} · ${f.modele}`),
        f.id === infos.fournisseur_defaut ? el("span", { class: "etat-txt vert" }, t("Par défaut")) : null,
        el("button", { class: "btn petit", onclick: async () => {
          try {
            await api("/api/assistant/fournisseur_definir_defaut", { id: f.id });
            CENTRE_EVENTS.publish("assistant.fournisseur", "assistant", "confirmé", "défaut");
            infos = await api("/api/assistant/etat", {});
            await actualiser();
            toast(t("Fournisseur par défaut mis à jour"), "succes");
          } catch (erreur) { toast(erreur.message, "erreur"); }
        } }, t("Définir par défaut")),
        el("button", { class: "btn petit", onclick: async () => {
          if (!await confirmer(icone("trash-2"), t("Supprimer"), f.nom, t("Supprimer"))) return;
          try {
            await api("/api/assistant/fournisseur_supprimer", { id: f.id });
            fournisseurChoisi = "";
            await actualiser();
          } catch (erreur) { toast(erreur.message, "erreur"); }
        } }, t("Supprimer")))));
      retour.textContent = infos.moteur_configure
        ? (choix.value === "ollama" ? t("Le moteur local ne nécessite aucune clé API.")
          : t("La clé est enregistrée dans le coffre du système."))
        : t("Aucune configuration IA. Les fonctions locales restent disponibles.");
    }

    const valeursFournisseur = () => ({ id: fournisseurChoisi || undefined, type: choix.value, nom: nom.value,
      modele: modele.value, url: url.value,
      cle: choix.value === "ollama" ? undefined : (cle.value || undefined) });
    const sauvegarder = el("button", { class: "btn principal", onclick: async () => {
      const valeurs = valeursFournisseur();
      try {
        const resultat = await api("/api/assistant/fournisseur_enregistrer", valeurs);
        CENTRE_EVENTS.publish("assistant.fournisseur", "assistant", "confirmé", "connexion");
        fournisseurChoisi = resultat.fournisseur.id;
        cle.value = "";
        infos = await api("/api/assistant/etat", {});
        await actualiser();
        retour.textContent = t("La connexion au fournisseur a été testée avec succès.");
        toast(t("Configuration enregistrée"), "succes");
      } catch (erreur) {
        CENTRE_EVENTS.publish("assistant.fournisseur", "assistant", "échoué", "connexion");
        retour.textContent = erreur.message;
        toast(erreur.message, "erreur", 8000);
      }
    } }, t("Tester et enregistrer"));
    const tester = el("button", { class: "btn", onclick: async () => {
      try {
        const resultat = await api("/api/assistant/tester_configuration", valeursFournisseur());
        CENTRE_EVENTS.publish("assistant.fournisseur", "assistant", "confirmé", "connexion");
        retour.textContent = t("La connexion au fournisseur a été testée avec succès.");
        toast(t("Connexion confirmée pour {modele}.", { modele: resultat.modele }), "succes");
      } catch (erreur) {
        CENTRE_EVENTS.publish("assistant.fournisseur", "assistant", "échoué", "connexion");
        retour.textContent = erreur.message;
        toast(erreur.message, "erreur", 8000);
      }
    } }, t("Tester la connexion"));

    choix.addEventListener("change", () => {
      if (choix.value === "ollama") url.placeholder = urlOllama;
      else if (choix.value === "gemini") url.placeholder = "https://generativelanguage.googleapis.com/v1beta";
      else if (choix.value === "anthropic") url.placeholder = "https://api.anthropic.com/v1";
      else if (choix.value === "groq-responses") url.placeholder = "https://api.groq.com/openai/v1";
      else url.placeholder = "https://api.openai.com/v1";
      majType();
    });
    actualiser().catch(erreur => { retour.textContent = erreur.message; });
    return el("section", { class: "carte-reg" },
      el("h3", {}, icone("brain"), " ", t("Moteur IA")),
      el("p", { class: "aide" }, t("Le contenu de la conversation est envoyé au fournisseur IA configuré.")),
      el("label", { class: "champ" }, t("Fournisseur"), choix),
      el("label", { class: "champ" }, t("Nom de la configuration"), nom),
      el("label", { class: "champ" }, t("Modèle"), modele),
      el("label", { class: "champ" }, t("Adresse du serveur compatible"), url),
      champCle,
      el("div", { style: "display:flex;gap:8px;flex-wrap:wrap" }, revelation, sauvegarder, tester),
      el("p", { class: "aide" }, t("Le moteur local ne nécessite aucune clé API.")),
      el("p", { class: "aide" }, t("« OpenAI » préremplit le fournisseur en ligne : collez votre clé ci-dessus.")),
      el("div", { style: "display:flex;gap:8px;flex-wrap:wrap" }, boutonDetecter, boutonInstaller, boutonOpenAI),
      decouverte,
      listeModeles,
      retour,
      el("label", { class: "champ" }, t("Configurations enregistrées"), selecteur),
      liste);
  }

  function carteRoutage() {
    const mode = el("select", {}, [
      el("option", { value: "auto" }, t("Auto (local d'abord, en ligne si complexe)")),
      el("option", { value: "local" }, t("Toujours local")),
      el("option", { value: "cloud" }, t("Toujours en ligne")),
    ]);
    const local = el("select", {});
    const enLigne = el("select", {});
    const statut = el("p", { class: "aide", role: "status" }, "");
    const remplir = async () => {
      infos = await api("/api/assistant/etat", {});
      const r = infos.routage || {};
      const optionVide = () => el("option", { value: "" }, t("Aucun"));
      local.replaceChildren(optionVide(), ...infos.fournisseurs.filter(f => f.type === "ollama")
        .map(f => el("option", { value: f.id }, `${f.nom} · ${f.modele}`)));
      enLigne.replaceChildren(optionVide(), ...infos.fournisseurs.filter(f => f.type !== "ollama")
        .map(f => el("option", { value: f.id }, `${f.nom} · ${f.modele}`)));
      mode.value = r.mode || "auto";
      local.value = r.local || "";
      enLigne.value = r.cloud || "";
      statut.textContent = !infos.fournisseurs.length
        ? t("Aucune configuration IA. Les fonctions locales restent disponibles.")
        : `${t("Moteur local")} : ${r.local_nom || t("Aucun")} · ${t("Moteur en ligne")} : ${r.cloud_nom || t("Aucun")}`;
    };
    for (const canal of ["assistant.routage", "assistant.fournisseur"]) {
      CENTRE_EVENTS.subscribe(canal, evenement => {
        if (evenement.state === "confirmé") remplir().catch(() => {});
      });
    }
    const enregistrer = el("button", { class: "btn principal", onclick: async () => {
      try {
        infos = await api("/api/assistant/routage_configurer", {
          mode: mode.value, local: local.value, cloud: enLigne.value,
        });
        toast(t("Enregistré"), "succes", 1400);
        await remplir();
      } catch (erreur) { toast(erreur.message, "erreur", 8000); }
    } }, t("Enregistrer"));
    remplir().catch(erreur => { statut.textContent = erreur.message; });
    return el("section", { class: "carte-reg" },
      el("h3", {}, icone("brain"), " ", t("Routage IA")),
      el("p", { class: "aide" }, t("Le routage auto garde les conversations et les tâches simples sur ce PC. Les tâches complexes vont en ligne.")),
      el("label", { class: "champ" }, t("Mode"), mode),
      el("label", { class: "champ" }, t("Moteur local"), local),
      el("label", { class: "champ" }, t("Moteur en ligne"), enLigne),
      statut,
      el("p", { class: "aide" }, t("Forcer le moteur avec /local ou /cloud.")),
      enregistrer);
  }

  function carteMode() {
    const mode = el("select", {}, [
      el("option", { value: "standard" }, t("Normal")),
      el("option", { value: "concentration" }, t("Concentration")),
      el("option", { value: "presentation" }, t("Présentation")),
      el("option", { value: "silencieux" }, t("Silencieux")),
    ]);
    mode.value = infos.mode || "standard";
    const notifications = el("input", { type: "checkbox", checked: infos.notifications ? "" : null,
      disabled: "Notification" in window ? null : "" });
    const sons = el("input", { type: "checkbox", checked: infos.son_erreurs ? "" : null,
      disabled: window.AudioContext || window.webkitAudioContext ? null : "" });
    const enregistrerMode = el("button", { class: "btn principal", onclick: async () => {
      try {
        const permission = notifications.checked && "Notification" in window
          ? (Notification.permission === "default" ? Notification.requestPermission() : Promise.resolve(Notification.permission))
          : Promise.resolve("unsupported");
        infos = await api("/api/assistant/mode_configurer", {
          mode: mode.value, notifications: notifications.checked, son_erreurs: sons.checked,
        });
        appliquerMode(infos.mode);
        const refusees = notifications.checked && await permission === "denied";
        toast(t(refusees ? "Les notifications ont été refusées par le navigateur." : "Enregistré"),
          refusees ? "erreur" : "succes", 1400);
      } catch (erreur) { toast(erreur.message, "erreur"); }
    } }, t("Enregistrer"));
    return el("section", { class: "carte-reg" },
      el("h3", {}, icone("settings"), " ", t("Mode de travail")),
      el("label", { class: "champ" }, t("Mode de travail"), mode),
      el("label", { class: "champ" }, el("span", {}, t("Notifications sur le bureau")), notifications),
      el("label", { class: "champ" }, el("span", {}, t("Son en cas d'erreur")), sons),
      el("p", { class: "aide" }, t("Les notifications et les sons concernent uniquement les erreurs.")),
      el("p", { class: "aide" }, t("Les modes Concentration et Présentation coupent les alertes externes. Le mode Silencieux coupe les sons.")),
      el("p", { class: "aide" }, t("Autoriser les notifications dans le navigateur pour les erreurs.")),
      enregistrerMode);
  }

  function carteSurveillance() {
    const reglage = infos.surveillance || { active: false, noms: [], intervalle: 2 };
    const active = el("input", { type: "checkbox", checked: reglage.active ? "" : null });
    const noms = el("input", { maxlength: 820, placeholder: "Ex. code.exe, chrome.exe", value: reglage.noms.join(", ") });
    const intervalle = el("select", {}, [2, 5, 10].map(n => el("option", { value: n }, t("Toutes les {n} secondes", { n }))));
    intervalle.value = String(reglage.intervalle);
    const statut = el("p", { class: "aide", role: "status" }, reglage.active
      ? t("Surveillance active") : t("Surveillance désactivée"));
    const enregistrerSurveillance = el("button", { class: "btn principal", onclick: async () => {
      const liste = noms.value.split(",").map(n => n.trim()).filter(Boolean);
      try {
        const resultat = await api("/api/assistant/surveillance_configurer", {
          active: active.checked, noms: liste, intervalle: Number(intervalle.value),
        });
        infos.surveillance = resultat.surveillance;
        demarrerSurveillance(infos.surveillance);
        statut.textContent = infos.surveillance.active ? t("Surveillance active") : t("Surveillance désactivée");
        toast(t("Enregistré"), "succes", 1400);
      } catch (erreur) { toast(erreur.message, "erreur"); }
    } }, t("Enregistrer"));
    return el("section", { class: "carte-reg" },
      el("h3", {}, icone("eye"), " ", t("Surveillance des processus (facultative)")),
      el("label", { class: "champ" }, t("Activer la surveillance"), active),
      el("label", { class: "champ" }, t("Noms de processus (séparés par des virgules)"), noms),
      el("label", { class: "champ" }, t("Intervalle de vérification"), intervalle),
      el("p", { class: "aide" }, t("Seuls les noms indiqués sont comparés. Aucun PID ni argument n'est lu ; les changements récents transitent brièvement en mémoire, sans historique sur disque.")),
      statut,
      enregistrerSurveillance);
  }

  function champ(label, valeur, maximum, multilignes = false) {
    const entree = el(multilignes ? "textarea" : "input", {
      value: valeur || "",
      maxlength: maximum,
      rows: multilignes ? "3" : null,
    });
    return el("label", { class: "champ" }, t(label), entree);
  }

  async function afficher() {
    if (!infos) await initialiser();
    const identite = infos.identite;
    const nom = champ("Nom affiché", identite.nom, 40);
    const personnalite = champ("Personnalité", identite.personnalite || texteParDefaut.personnalite, 500, true);
    const ton = champ("Ton", identite.ton || texteParDefaut.ton, 120);
    const presets = {
      personnalise: null,
      neutre: { personnalite: "directe et bienveillante", ton: "calme" },
      siri: { personnalite: "concise, douce et serviable", ton: "clair et doux" },
      jarvis: { personnalite: "formelle, précise et loyale", ton: "posé et professionnel" },
    };
    const preset = el("select", { onchange: () => {
      const valeur = presets[preset.value];
      if (!valeur) return;
      personnalite.querySelector("textarea").value = valeur.personnalite;
      ton.querySelector("input").value = valeur.ton;
    } }, [
      el("option", { value: "personnalise" }, t("Personnalisé")),
      el("option", { value: "neutre" }, t("Neutre (équilibré)")),
      el("option", { value: "siri" }, t("Siri (concis et doux)")),
      el("option", { value: "jarvis" }, t("Jarvis (formel et précis)")),
    ]);
    const voix = await attendreVoix();
    const voixSelect = el("select", {}, [
      el("option", { value: "" }, t("Voix système")),
      ...voix.map(x => el("option", { value: x.name, selected: identite.voix === x.name ? "" : null }, x.name)),
    ]);
    if (identite.voix && !voix.some(x => x.name === identite.voix)) {
      voixSelect.append(el("option", { value: identite.voix, selected: "", disabled: "" },
        `${t("Voix enregistrée indisponible")} : ${identite.voix}`));
    }
    const volume = el("input", { type: "range", min: 0, max: 100, value: identite.volume });
    const modeVoix = el("select", {}, [
      el("option", { value: "annonces", selected: identite.mode_voix === "annonces" ? "" : null }, t("Lecture vocale active")),
      el("option", { value: "silencieuse", selected: identite.mode_voix === "silencieuse" ? "" : null }, t("Silencieuse")),
      el("option", { value: "texte", selected: identite.mode_voix === "texte" ? "" : null }, t("Texte seulement")),
    ]);
    const motCle = el("select", {}, [
      el("option", { value: "" }, t("Aucun (bouton seulement)")),
      el("option", { value: "batcave" }, "Batcave"),
      el("option", { value: "jarvis" }, "Jarvis"),
    ]);
    motCle.value = identite.mot_cle || "";
    const actionsVocales = el("input", { type: "checkbox", checked: identite.actions_vocales === false ? null : "" });
    $("#vue-assistant").replaceChildren(
      el("div", { class: "barre-vue" }, el("h2", {}, icone("brain"), " ", t("Assistant"))),
      el("div", { class: "reglages" },
        el("section", { class: "carte-reg" },
          el("h3", {}, icone("user-round"), " ", t("Identité et présence")),
          el("p", { class: "aide" }, t("Ce nom est utilisé dans l'interface et les annonces.")),
          el("label", { class: "champ" }, t("Préréglage"), preset),
          nom, personnalite, ton,
          el("label", { class: "champ" }, t("Voix"), voixSelect),
          el("label", { class: "champ" }, t("Volume des annonces"), volume),
          el("label", { class: "champ" }, t("Mode de voix"), modeVoix),
          el("label", { class: "champ" }, t("Mot-clé"), motCle),
          el("label", { class: "champ" }, el("span", {}, t("Actions dans Batcave")), actionsVocales),
          el("p", { class: "aide" }, t("Autorise l'assistant à ouvrir un onglet, créer une tâche ou une note, donner l'heure et résumer la journée.")),
          el("p", { class: "aide" }, t("L'écoute au mot-clé garde le micro ouvert et peut envoyer l'audio au service du navigateur.")),
          el("p", { class: "aide" }, t("La lecture vocale concerne la synthèse et les annonces ; « Silencieuse » garde la dictée, « Texte seulement » la désactive aussi.")),
          el("button", { class: "btn principal", onclick: () => enregistrer({
            nom: nom.querySelector("input").value,
            personnalite: personnalite.querySelector("textarea").value,
            ton: ton.querySelector("input").value,
            voix: voixSelect.value,
            volume: Number(volume.value),
            mode_voix: modeVoix.value,
            mot_cle: motCle.value,
            actions_vocales: actionsVocales.checked,
          }) }, t("Enregistrer l'identité"))),
        el("p", { class: "aide" }, t("Activez la conversation vocale avec le bouton ou le mot-clé.")),
        el("p", { class: "aide" }, t("Raccourci : Ctrl + Alt + V.")),
        el("p", { class: "aide" }, t("La reconnaissance vocale dépend du moteur du navigateur et peut utiliser un service en ligne.")),
        el("button", { class: "btn", onclick: ouvrirChat }, t("Conversation")),
        carteFournisseur(),
        carteRoutage(),
        carteMode(),
        carteSurveillance()));
  }

  window.assistantInitialiser = initialiser;
  window.ouvrirAssistant = ouvrirChat;
  $("#btn-assistant").onclick = window.ouvrirAssistant;
  VUES.assistant = {
    afficher: () => afficher().catch(erreur => toast(erreur.message, "erreur")),
    titre: "Assistant",
    icone: "brain",
    groupe: "quotidien",
    ordre: 5,
    description: "Assistant personnalisable et annonces locales.",
    profils: ["freelance", "assistant_virtuel", "assistant_direction", "developpeur"],
  };
})();
