# PLAY-beta

Bêta isolée de PLAY avec Creole (profil interne GIB-BBO), destinée aux essais live.

Source immuable : [CapGui13/play, révision v12](https://github.com/CapGui13/play/commit/0c4c7d68ac103ace29d9950dfda5dd87e9767323), commit `0c4c7d68ac103ace29d9950dfda5dd87e9767323`. PLAY classique reste inchangé.

- Creole automatique est le moteur par défaut ; seuls PONS, BRL-SL et Creole sont proposés dans le menu.
- Préchargement local (~65 Mio) en arrière-plan dès l'accueil, activé par défaut sur ordinateur et mobile. Le joueur peut le désactiver ; les connexions Save-Data / 2G n'initient pas de gros téléchargement. Cache IndexedDB vérifié et indépendant des caches PWA. Serveur Railway tant que le moteur local n'est pas prêt, puis calcul local à l'annonce robot suivante, même au milieu de la donne. Une requête serveur en cours n'est pas interrompue. Le mode serveur explicite n’est plus proposé dans le menu normal.
- Sessions et préférences locales isolées dans le namespace `PLAY-beta:v1:` ; cache PWA séparé, aucune suppression de caches de production ou navigation de leurs fenêtres.
- Mode différé avec robots : PONS explicitement. Les salles Creole nécessitent un hôte live. Aucun changement backend ni modèle.
- Tests Chromium sur l'interface empaquetée ; iPhone physique à valider.

- Correctif du clic anticipé sur l’accueil : le téléchargement démarre même si la vérification initiale du cache est encore en cours.

Interface : un seul choix Creole ; préférences techniques uniquement dans le diagnostic explicitement ouvert ; fermeture du diagnostic par croix ou Échap. Le choix de backend demeure automatique. Liste visible : PONS, BRL-SL, Creole ; modèle FSP non disponible retiré du menu.

Option 1SA faible masquée par feature flag, conservée dans le code ; nouvelles salles en 1SA normal.

Interface v11 : classique v9 par défaut, bouton Classique ⇄ Refonte dans accueil, salon et table. La préférence locale est mémorisée dans le namespace bêta; aucune recharge ni réinitialisation de la partie. Retour possible à l'interface classique à tout moment. Recette : 135 cas refonte, 50 scénarios de bascule sur 5 tailles, transport simulé.

Refonte v12 : menu sous les mains sur écran large, sous la table sur mobile ; chat rétractable indépendamment, sans recouvrement des enchères. Retour à l'interface classique conservé, moteur et backend inchangés.
