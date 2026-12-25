# PLAY-beta

Bêta isolée de PLAY avec Creole (profil interne GIB-BBO), destinée aux essais live.

Source immuable : [CapGui13/play, PR #3](https://github.com/CapGui13/play/pull/3), commit `2be93755ca29df81e01bf485b263a8ba6fad7c07`. Le site de production PLAY et son dépôt ne sont pas modifiés par ce workflow.

- Préférences et sessions locales isolées dans le namespace `PLAY-beta:v1:` ; cache PWA séparé, aucune suppression de caches de production ou navigation de leurs fenêtres.
- Même domaine GitHub Pages pour compatibilité CORS, mêmes services de connexion existants ; créer uniquement de nouvelles salles de test. Aucune modification du serveur.
- PONS reste le défaut, Creole est un choix live, mode différé inchangé.
- Déploiement statique sans serveur d’inférence. Le modèle et les licences proviennent du commit épinglé, pas d’une régénération à chaque déploiement.
