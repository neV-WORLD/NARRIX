# Journal des évolutions NARRIX

## 0.8 (aperçu, non publiée) — 22 décembre 2026
Branche `integration/pr1-pr2` : regroupe la PR #1 (annuler/rétablir) et la PR #2 (import en lot).

### Ajouts
- Ouverture d'un fichier `.NRX`, avec validation (images distantes refusées, confirmation avant remplacement).
- Pages : avancer, reculer, supprimer (annulable).
- Outils et « Ouvrir .NRX » accessibles sur téléphone.
- Serveur Node (`server.js`) et `/api/health` pour un aperçu séparé du site public.
- Tests navigateur reproductibles : `npm test`.

### Corrections
- Les images ne recouvrent plus les traits dessinés après elles (rendu synchrone, ordre respecté).
- La gomme efface le calque au lieu de peindre en blanc par-dessus l'original ; l'import crée un calque « Retouches ».
- Annuler/Rétablir porte sur l'état du projet (import, format, pages, calques compris).
- Un nom de calque n'est plus interprété comme du HTML.
- Le format de page est enregistré avec le projet ; la page webtoon tient dans la zone de travail.
- La copie de secours `localStorage` est prioritaire quand elle existe, puis supprimée après une écriture IndexedDB réussie.
- Confirmation avant qu'un nouveau projet remplace un projet non vide.

### Non testé / limites
- Testé sur Chromium seulement (pas Firefox, Safari ni appareil réel).
- Quotas de stockage et très gros projets non testés.
- Deux assertions supplémentaires couvrent le secours `localStorage` lorsque IndexedDB est indisponible ; elles sont ajoutées à la suite, mais n'ont pas été exécutées pendant cette mission.
- Sur écran de moins de 900 px, le panneau calques/titre/sens de lecture reste masqué.
- Les anciens traits de gomme (0.7) restent des traits blancs.
- Un seul projet actif : pas encore de bibliothèque.
