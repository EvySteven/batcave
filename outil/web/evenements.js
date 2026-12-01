"use strict";
(() => {
  let curseur = 0;
  let attente;
  let intervalle = 2000;

  async function lireEvenements() {
    try {
      const resultat = await api("/api/evenements/lire", { since: curseur });
      for (const evenement of resultat.evenements || []) CENTRE_EVENTS.receive(evenement);
      curseur = Math.max(curseur, Number(resultat.dernier_id) || 0);
      intervalle = 2000;
    } catch (erreur) {
      console.error("Lecture du bus d'événements impossible.", erreur);
      intervalle = Math.min(intervalle * 2, 30000);
    }
    if (!document.hidden) attente = setTimeout(lireEvenements, intervalle);
  }

  document.addEventListener("visibilitychange", () => {
    clearTimeout(attente);
    if (!document.hidden) lireEvenements();
  });
  lireEvenements();
})();
