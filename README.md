# PLAY-beta

Bêta isolée de PLAY avec Creole (profil interne GIB-BBO), destinée aux essais live.

Source immuable : [CapGui13/play, PR #8](https://github.com/CapGui13/play/pull/8), commit `e336b7f4829ce70736e63ef71ad0728045e30e50`. PLAY classique reste inchangé.

- Creole automatique devient le défaut des nouvelles installations ; les choix explicites PONS, BRL, Creole local et serveur sont conservés.
- Préchargement local (~65 Mio) en arrière-plan dès l'accueil, activé par défaut sur ordinateur et mobile. Le joueur peut le désactiver ; les connexions Save-Data / 2G n'initient pas de gros téléchargement. Cache IndexedDB vérifié et indépendant des caches PWA. Serveur Railway tant que le moteur local n'est pas prêt, puis calcul local à l'annonce robot suivante, même au milieu de la donne. Une requête serveur en cours n'est pas interrompue. Le mode serveur ne télécharge rien.
- Sessions et préférences locales isolées dans le namespace `PLAY-beta:v1:` ; cache PWA séparé, aucune suppression de caches de production ou navigation de leurs fenêtres.
- Mode différé avec robots : PONS explicitement. Les salles Creole nécessitent un hôte live. Aucun changement backend ni modèle.
- Tests Chromium sur l'interface empaquetée ; iPhone physique à valider.

- Correctif du clic anticipé sur l’accueil : le téléchargement démarre même si la vérification initiale du cache est encore en cours.

Interface : un seul choix Creole ; préférences techniques uniquement dans le diagnostic explicitement ouvert ; fermeture du diagnostic par croix ou Échap. Le choix de backend demeure automatique. Liste visible : PONS, BRL-SL, Creole ; modèle FSP non disponible retiré du menu.

Option 1SA faible masquée par feature flag, conservée dans le code ; nouvelles salles en 1SA normal.
