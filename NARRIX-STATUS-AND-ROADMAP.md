# NARRIX — État actuel, évolutions et feuille de route

**Document de transmission — 22 décembre 2026**  
**Dépôt :** https://github.com/neV-WORLD/NARRIX  
**Branche de référence du produit :** `main`  
**Branche de travail de l'importateur :** `feat/import-existing-manga-pages`

---

> **Mise à jour du 22 décembre 2026 (après ce dossier)** : les PR #1 et #2 sont réunies et testées sur `integration/pr1-pr2` (version 0.8, non publiée). Détail dans `CHANGELOG.md`. Les sections ci-dessous décrivent l'état avant cette intégration.

## 1. Résumé exécutif

NARRIX est le logiciel de création, de préparation et d'organisation de mangas, webtoons et bandes dessinées. Il est distinct de neV.MANGA :

- **NARRIX** sert à créer une œuvre ou à préparer une œuvre déjà créée.
- **neV.MANGA** est la plateforme destinée à présenter et publier les œuvres finalisées.
- La connexion native de NARRIX vers neV.MANGA a été retenue comme orientation fonctionnelle, mais elle n'est pas encore implémentée.

La version présente dans `main` est une bêta statique **Studio Beta 0.7**. Le dépôt comporte actuellement un seul fichier applicatif principal, `index.html`, ainsi que deux fichiers documentaires.

Deux pull requests sont ouvertes en brouillon :
- **PR #1** : correction de l'historique Annuler/Rétablir.
- **PR #2** : import de plusieurs pages dessinées à la main ou créées dans un autre logiciel, avec sauvegarde locale IndexedDB.

Aucune de ces deux pull requests n'est fusionnée dans `main`. Les nouvelles fonctions ne sont donc pas encore disponibles sur le site public. La syntaxe du JavaScript des modifications a été vérifiée, mais les tests interactifs dans un vrai navigateur restent à effectuer.

## 2. Identité et périmètre validés

### Faits et décisions validées

1. NARRIX est un logiciel de création de mangas, et non le site de publication.
2. neV.MANGA est destiné à présenter et publier les œuvres terminées.
3. L'orientation choisie pour leur connexion est une **connexion native**.
4. Trois parcours doivent coexister dans NARRIX :
   - **Création intégrale** : partir d'une idée et construire l'œuvre dans NARRIX.
   - **Importation d'une œuvre existante** : apporter un manga déjà dessiné à la main ou réalisé dans un autre outil, puis le préparer à la publication.
   - **Création hybride** : combiner dessin manuel, outils numériques et assistance IA.
5. L'assistance IA doit rester facultative. Elle ne doit jamais modifier automatiquement le dessin original d'un artiste.

### Éléments proposés, non encore livrés

Les fonctions approfondies de scénarisation, de gestion des personnages, de nettoyage avancé des scans, de publication automatisée, de synchronisation cloud et d'assistance IA sont des pistes de développement. Elles ne doivent pas être présentées comme déjà disponibles.

## 3. État du dépôt GitHub

### Structure vérifiée sur `main`

Le dépôt est public et sa branche principale est `main`.

| Fichier | État observé | Rôle |
|---|---|---|
| `index.html` | Présent, 16 203 octets sur `main` lors de l'audit | Application complète de la bêta, HTML/CSS/JavaScript intégrés |
| `MISSION-DELIVERABLES.md` | Présent | Fiche de référence de la bêta 0.7 et de ses limites |
| `README.md` | Présent, contient seulement `# NARRIX` | Documentation d'accueil très minimale |

Le dépôt ne contient pas encore de structure applicative séparant frontend, backend, API, services IA ou tests automatisés. La bêta actuelle fonctionne comme une application web statique dans un seul fichier.

**Dernier commit relevé sur `main` lors de l'audit :**  
`30f75d4e4442f3b73c2eeb9d76b73deaac3a41c5` — « docs: align NARRIX baseline with deployed beta 0.7 », daté du 8 décembre 2026.

## 4. Fonctionnalités déjà présentes dans la bêta 0.7

Les éléments suivants ont été observés dans le code de `main` :

- création d'un projet de type Manga, Webtoon, Comic ou projet libre ;
- format de page portrait, paysage, webtoon ou carré ;
- outils de dessin au crayon et à la gomme ;
- outils de ligne, rectangle, ellipse et case ;
- ajout de bulles et de texte ;
- gestion de calques, visibilité et renommage ;
- navigation entre les pages ;
- import d'une image dans la page active ;
- sauvegarde locale dans le navigateur avec `localStorage` ;
- export d'une page en PNG ;
- export du projet en fichier JSON portant l'extension `.NRX`.

### Limites présentes dans la bêta 0.7

- Aucun moteur de génération IA n'est connecté.
- Il n'existe pas de backend applicatif dédié.
- Il n'existe pas de compte utilisateur ni de synchronisation cloud.
- Le projet actif est conservé localement dans le navigateur.
- Une bibliothèque multi-projets complète n'est pas présente.
- L'export `.NRX` existe, mais un parcours fiable de réimportation/récupération d'un fichier `.NRX` n'est pas encore attesté.
- L'export PDF, CBZ ou EPUB n'est pas attesté.
- L'import d'image simple n'est pas la même chose qu'un parcours éditorial d'importation d'une œuvre complète.
- Le comportement de la bêta sur plusieurs navigateurs et appareils doit encore être testé.

## 5. Évolutions codées et enregistrées sur GitHub

### PR #1 — Annuler/Rétablir

**Lien :** https://github.com/neV-WORLD/NARRIX/pull/1  
**Branche :** `fix/undo-redo-project-history`  
**Commit de tête observé :** `3902fb73adcd8e89aaf5c0f91f9b796a734b6e82`  
**État :** ouverte, brouillon, non fusionnée.

Changements proposés :
- remplacement de l'historique basé sur des captures du canvas par des instantanés de l'état du projet ;
- restauration du modèle du projet et des éléments de l'interface ;
- prise en compte de la création de pages, de calques et du renommage des calques ;
- raccourcis clavier Ctrl/Cmd+Z, Ctrl/Cmd+Shift+Z et Ctrl/Cmd+Y ;
- remise à zéro de l'historique lors de la création d'un nouveau projet.

Vérification enregistrée dans la PR : le JavaScript extrait passe une vérification de syntaxe et des contrôles statiques ont été effectués. Aucun test interactif dans un navigateur n'est déclaré.

### PR #2 — Importation d'une œuvre dessinée en lot

**Lien :** https://github.com/neV-WORLD/NARRIX/pull/2  
**Branche :** `feat/import-existing-manga-pages`  
**État :** ouverte, brouillon, non fusionnée.  
**Commit de tête observé :** `cf41214357a0c45c2d2ece89547bd9268da4a737`.

Changements codés dans `index.html` :
- bouton « Importer une œuvre » ;
- sélection de plusieurs fichiers JPG, JPEG, PNG et WebP ;
- maximum de 30 fichiers par lot ;
- maximum de 10 Mo par image et 30 Mo par lot ;
- tri naturel des noms de fichiers (par exemple Page 1, Page 2, Page 10) ;
- création d'une page par image importée ;
- conservation des données de l'image originale dans le projet, sans retouche automatique ;
- conservation du nom de fichier et des dimensions originales dans les données de l'élément ;
- affichage de la page importée à une taille adaptée au canevas, sans étirer l'image ;
- passage de la sauvegarde principale à IndexedDB ;
- lecture de l'ancien `localStorage` si aucune sauvegarde IndexedDB n'existe, puis migration vers IndexedDB ;
- solution de secours vers `localStorage` si IndexedDB est indisponible ;
- protection contre le rendu tardif d'une image importée sur une autre page après un changement d'affichage.

**Important :** le stockage est toujours local au navigateur. IndexedDB ne crée pas de compte, de sauvegarde cloud ou de synchronisation. Le code conserve un seul projet actif sous une clé de stockage ; une véritable bibliothèque de plusieurs projets reste à concevoir.

Vérifications effectuées :
- syntaxe du JavaScript intégré vérifiée avec compilation via `new Function` ;
- contrôles statiques de présence des éléments d'interface, du stockage et du parcours d'importation ;
- comparaison GitHub effectuée : la branche est en avance sur `main` et ne présente pas de retard par rapport à sa base au moment de la vérification ;
- aucun test interactif réel dans un navigateur n'a encore été effectué ;
- aucun test de restauration d'un grand projet ni de quota de stockage n'a été effectué.

### Attention à la coordination des PR

Les PR #1 et #2 modifient toutes les deux `index.html`, mais elles partent toutes les deux de l'ancienne branche `main`. Il faut coordonner leur intégration et retester l'ensemble. Ne pas fusionner les deux sans vérifier leur interaction et résoudre tout conflit éventuel.

## 6. Publication et déploiement

- La fiche `MISSION-DELIVERABLES.md` indique que la bêta 0.7 a été déployée sur Render et confirmée « live » le **8 décembre 2026**.
- Ce déploiement correspond à l'état antérieur des pull requests.
- Les PR #1 et #2 ne sont pas fusionnées dans `main`.
- Aucun déploiement des nouvelles modifications n'a été déclenché.
- Aucun aperçu Render des pull requests n'a été confirmé ; la PR #1 indique que les aperçus de PR sont désactivés pour ce service.
- L'état actuel du service Render n'a pas été revérifié pendant la préparation de ce document. Le workspace Render doit être confirmé par le propriétaire avant toute lecture ou opération sur ce service.

**Conclusion :** la version publique ne doit pas être considérée comme contenant les évolutions de la PR #1 ou de la PR #2.

## 7. Feuille de route proposée

Les éléments ci-dessous sont des propositions de travail et non des fonctionnalités déjà codées ou des décisions détaillées déjà validées.

### Priorité 0 — Stabiliser les changements en cours

1. Mettre en place un environnement de prévisualisation ou un test local reproductible.
2. Tester PR #1 : dessin, ajout de pages, ajout de calques, renommage, annulation, rétablissement, raccourcis clavier.
3. Tester PR #2 : import de 1, 2 et plusieurs dizaines d'images, ordre des pages, images portrait/paysage, fichiers invalides, limites de taille, stockage, rechargement et migration depuis `localStorage`.
4. Vérifier que les images restent visibles lorsqu'on navigue rapidement entre les pages.
5. Coordonner les deux PR, puis relancer tous les tests avant fusion.

### Priorité 1 — Transformer l'importateur en véritable atelier de préparation éditoriale

- import PDF multipage ;
- aperçu de toutes les pages avant validation ;
- réorganisation manuelle par glisser-déposer ;
- rotation, recadrage et ajustement du cadrage ;
- redressement et correction de perspective ;
- réglages facultatifs de luminosité, contraste et niveaux ;
- réduction du bruit et nettoyage facultatif ;
- comparaison avant/après et conservation permanente de l'original ;
- détection des pages vides ou de qualité insuffisante ;
- gestion des couvertures, pages liminaires et pages finales.

### Priorité 2 — Organisation éditoriale des œuvres

- fiche de l'œuvre : titre, titre secondaire, auteur, pseudonyme, description et langue ;
- série, tome, volume, chapitre et numéro de page ;
- sens de lecture et type de publication ;
- genres, catégories et avertissements de contenu ;
- crédits, ayants droit et déclaration d'autorisation de publication ;
- couverture, miniature et aperçu de lecture ;
- contrôle de l'ordre et de la complétude des pages.

### Priorité 3 — Gestion robuste des projets

- bibliothèque de plusieurs projets ;
- ouverture, duplication, archivage et suppression contrôlée ;
- importation et restauration fiable des fichiers `.NRX` ;
- sauvegardes et versions ;
- sauvegarde automatique avec indicateur clair ;
- gestion des erreurs de stockage et des quotas ;
- formats d'export adaptés à la publication : PDF, CBZ et archives d'images, après définition des spécifications.

### Priorité 4 — Création intégrale et outils avancés

- scénarisation et bible narrative ;
- fiches de personnages et cohérence des personnages ;
- storyboard et découpage en cases ;
- composition et modèles de planches ;
- outils de dessin, encrage, trames, lettrage, effets et onomatopées ;
- gestion des bulles, polices, queues de bulles et styles ;
- outils de colorisation et de retouche ;
- assistance IA au scénario et à la création graphique, toujours sous contrôle de l'auteur.

### Priorité 5 — Parcours hybride

Permettre de commencer une œuvre à la main, de poursuivre certaines étapes dans NARRIX, puis d'utiliser les outils numériques et l'assistance IA uniquement sur les parties choisies. L'original reste préservé et toute transformation doit être volontaire, visible et réversible.

### Priorité 6 — Publication native vers neV.MANGA

- validation de l'œuvre avant publication ;
- préparation du paquet éditorial ;
- transfert des pages et métadonnées vers neV.MANGA ;
- aperçu de la façon dont l'œuvre apparaîtra sur la plateforme ;
- confirmation explicite de l'auteur avant publication ;
- gestion des mises à jour et des versions publiées.

Cette intégration nécessitera un audit du dépôt neV.MANGA et la définition d'un contrat d'échange sécurisé. Elle n'est pas encore réalisée.

## 8. Principes à respecter

1. Ne pas réduire NARRIX à un générateur d'images ou de textes.
2. Accueillir aussi bien les artistes traditionnels que les créateurs numériques et hybrides.
3. Préserver l'œuvre originale ; aucun traitement IA destructif ou automatique.
4. Distinguer clairement les outils réellement utilisables, les prototypes, les propositions et les fonctions publiées.
5. Préserver les travaux existants et utiliser des branches/PR pour les évolutions qui nécessitent des tests.
6. Ne pas publier une modification touchant aux données ou au stockage avant les tests nécessaires.
7. neV.MANGA reste la plateforme de présentation/publication ; NARRIX reste le studio de création et de préparation.
8. Ne pas annoncer une connexion native, un stockage cloud ou une fonction IA comme opérationnels avant leur implémentation et leur vérification.

## 9. Résumé à transmettre à la personne chargée du développement

La tâche immédiate est de stabiliser les deux PR existantes, sans perdre les modifications de l'une ou de l'autre. La PR #2 introduit le premier parcours concret destiné aux artistes qui ont déjà terminé leurs dessins : import de plusieurs pages image en une fois et sauvegarde locale IndexedDB. Elle ne doit pas être confondue avec une importation PDF complète, une bibliothèque multi-projets ou une publication vers neV.MANGA.

Après les tests, poursuivre l'import éditorial (PDF, ordre, aperçu, retouches non destructives), puis la gestion des œuvres, les fonctions créatives avancées et enfin la connexion native sécurisée vers neV.MANGA.

**État de référence de ce document : 22 décembre 2026.** Toute évolution ultérieure doit mettre à jour les commits, PR, tests et état de déploiement à partir de résultats réellement vérifiés.
