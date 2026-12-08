# NARRIX — état des livrables et de la bêta

Mise à jour : 8 décembre 2026.

## Identité et objectif
- Nom : **NARRIX**.
- Signature : **MANGA CREATION STUDIO**.
- Projet distinct de neV.MANGA, destiné à accompagner la création et l'organisation de mangas et de récits.

## Livrable logiciel vérifié
La version **Studio Beta 0.7** existe dans le dépôt et son déploiement Render a été confirmé comme `live` le 8 décembre 2026.

Fonctions présentes dans cette bêta :
- création de projets Manga, Webtoon, Comic ou libres ;
- pages au format portrait, paysage, webtoon ou carré ;
- outils de dessin, formes, cases, bulles et texte ;
- calques, visibilité des calques et navigation entre pages ;
- import d'images ;
- annulation et rétablissement ;
- export d'une page en PNG et export du projet au format `.NRX`.

## Limites vérifiées
- Les projets sont conservés dans le stockage local du navigateur.
- Il n'existe pas encore de synchronisation cloud ni de stockage multi-appareils.
- Aucun moteur de génération IA n'est connecté dans la bêta.
- L'export et la réouverture du format `.NRX` doivent encore faire l'objet d'une recette complète sur plusieurs navigateurs et appareils.

## Statut
**Bêta 0.7 publiée et déployée.** Il s'agit d'un prototype utilisable, pas d'une version de production achevée.

## Prochaines vérifications
1. Tester le cycle complet création → sauvegarde locale → fermeture → reprise.
2. Tester l'export PNG et l'export/import `.NRX`.
3. Vérifier le comportement sur mobile et sur plusieurs navigateurs.
4. Corriger les défauts constatés avant d'élargir le périmètre.

La publication de cette fiche décrit les fonctions observées dans le code de la bêta ; elle ne certifie pas les fonctions non testées.