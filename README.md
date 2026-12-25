# PLAY-beta

Bêta isolée de PLAY avec Creole (profil interne GIB-BBO), destinée aux essais live.

Source immuable : [CapGui13/play, PR #5](https://github.com/CapGui13/play/pull/5), commit `1d5e80b7e0d5426622b38f1dd9222c0331e8fa12`. PLAY classique reste inchangé.

- Creole automatique devient le défaut des nouvelles installations ; les choix explicites PONS, BRL, Creole local et serveur sont conservés.
- Préchargement local optionnel (~65 Mio) après l'accueil, activé par défaut sur ordinateur et proposé sur mobile. Cache IndexedDB vérifié et indépendant des caches PWA. Serveur Railway tant que le moteur local n'est pas prêt, puis calcul local à la donne suivante. Le mode serveur ne télécharge rien.
- Sessions et préférences locales isolées dans le namespace `PLAY-beta:v1:` ; cache PWA séparé, aucune suppression de caches de production ou navigation de leurs fenêtres.
- Mode différé avec robots : PONS explicitement. Les salles Creole nécessitent un hôte live. Aucun changement backend ni modèle.
- Tests Chromium sur l'interface empaquetée ; iPhone physique à valider.
