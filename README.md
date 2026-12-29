# PLAY-beta

Bêta isolée de PLAY avec Creole (profil interne GIB-BBO), destinée aux essais live.

Source immuable : [CapGui13/play, PR #22](https://github.com/CapGui13/play/pull/22), commit `d5a5a3abb3e59fdd18e1b5e226abaa3084ffb933`. PLAY classique reste inchangé.

- Creole automatique est le moteur par défaut ; seuls PONS, BRL-SL et Creole sont proposés dans le menu.
- Préchargement local (~65 Mio) en arrière-plan dès l'accueil, activé par défaut sur ordinateur et mobile. Le joueur peut le désactiver ; les connexions Save-Data / 2G n'initient pas de gros téléchargement. Cache IndexedDB vérifié et indépendant des caches PWA. Serveur Railway tant que le moteur local n'est pas prêt, puis calcul local à l'annonce robot suivante, même au milieu de la donne. Une requête serveur en cours n'est pas interrompue. Le mode serveur explicite n’est plus proposé dans le menu normal.
- Sessions et préférences locales isolées dans le namespace `PLAY-beta:v1:` ; cache PWA séparé, aucune suppression de caches de production ou navigation de leurs fenêtres.
- Mode différé avec robots : PONS explicitement. Les salles Creole nécessitent un hôte live. Aucun changement backend ni modèle.
- Tests Chromium sur l'interface empaquetée ; iPhone physique à valider.

- Correctif du clic anticipé sur l’accueil : le téléchargement démarre même si la vérification initiale du cache est encore en cours.

Interface : un seul choix Creole ; préférences techniques uniquement dans le diagnostic explicitement ouvert ; fermeture du diagnostic par croix ou Échap. Le choix de backend demeure automatique. Liste visible : PONS, BRL-SL, Creole ; modèle FSP non disponible retiré du menu.

Option 1SA faible masquée par feature flag, conservée dans le code ; nouvelles salles en 1SA normal.



Interface v13 : classique imposée (même après une ancienne préférence refonte), bouton de bascule retiré. Correctifs techniques et moteur inchangés.

V14 candidate : Créole SEF V107 pour les nouvelles donnes live solo (trois robots). Même modèle natif, une décision par robot ; conventions validées, jugement naturel conservé dans les suites non certifiées, conflits identifiés bloqués. Profil bêta activé uniquement lors de l'empaquetage V14 ; serveur doit annoncer la capacité SEF. Les autres moteurs et PLAY normal sont inchangés. Reprise des anciennes donnes sans journal : Créole natif jusqu'à la donne suivante.

V15 : noms visibles Pons, BRL, Creole SEF en solo live éligible (Creole sinon). Les identifiants, les réglages et le moteur sont inchangés.
Alertes V15 : petit A sur les enchères conventionnelles reconnues dans le profil SEF, ouvrant une explication publique de l’accord, jamais des cartes détenues. Aucun changement de décisions ni de requêtes. Les séquences non identifiées ne sont pas alertées.

V16 candidate : unique Creole SEF en live de 1 à 4 robots. Sans repli silencieux ni effacement des anciennes séquences non vérifiables. Au plus deux donnes suivantes calculées localement si le cache est prêt et la table à quatre robots ; jamais de demande Railway spéculative. Correction V110 limitée au frein 3♠ après saut faible, autres accords inchangés.

V17 candidate : BRL (SL) est conservé tel quel, BRL-RL ajouté comme choix distinct. Modèle Apache-2.0 14,7 Mo converti statiquement à la construction, vérifié SHA256, distribué depuis Pages et mis en cache IndexedDB à la demande. Les nouvelles salles enregistrent leur moteur local ; aucune migration silencieuse d'une ancienne préférence. Les garde-fous G2 restent séparés. Creole SEF et Pons inchangés.

V18 : BRL-RL par défaut pour les nouveaux profils, quatrième choix après Pons, BRL et Creole SEF ; choix explicites et anciennes salles conservés. En kibbitz à quatre robots, Pons/BRL/BRL-RL précalculent aussi la première donne avant le premier affichage ; Creole local supprime les délais artificiels et garde jusqu'à douze donnes suivantes préparées. Pas de calcul Railway spéculatif. PLAY normal inchangé.

V21 : secours P2P automatique à huit chiffres si la réservation échoue par panne HTTP 502/503/504 ou réseau (pas de contournement de limitation volontaire). Namespace PeerJS direct bêta distinct, stockage local isolé, fonctions live et moteurs conservés, mode différé indisponible pendant le secours. Source immuable `7bb100cdd266e066fa43efdc01c73b2f2d6ea0df`. Recette locale : deux contextes Chrome, enchères et reprise locale, vrai moteur BRL-RL, signalisation simulée. Réseau réel et iPhone à confirmer.

V22 : présentation mobile de la salle directe, sélecteur moteur sans débordement, pulsation du joueur actif sans recréation de cellules identiques ni variation de bordures. Pas de modification des règles ou moteurs.

V23 (candidat) : réservation V2 et reprises réseau identiques au normal, import PBN borné, alertes publiques BRL-RL prudentes. L’adresse /play2/ et l’ancien lien /PLAY-beta/ gardent le même espace bêta ; modèles et modes de jeu inchangés. Validation du navigateur local, réseau physique à confirmer.

V24 : BRL-SL (WBridge5) sélectionné par défaut à chaque ouverture et création de salle. Seuls Pons et BRL-SL sont proposés, y compris en solo. Les modèles expérimentaux, leurs alertes et les anciennes salles épinglées demeurent disponibles pour une reprise fidèle, pas pour une nouvelle sélection. La ligne suivante du relevé s'affiche dès le début du nouveau tour ; sur téléphone/tablette le maintien de l'écran est activé par défaut (préférence manuelle préservée), sur ordinateur le bouton est masqué et aucune demande de verrouillage n'est envoyée. Tests locaux sur quatre donneurs, neuf anciennes préférences, 24 configurations appareil/préférence, et deux contextes Chromium avec vrais poids SL et transport simulé ; pas d'appel de production.

V25 : au changement de donne, cadrage mobile sur le liseré des mains au lieu des options, juste sous le bord utile/safe area, sans réserver la hauteur du raccourci Chat transparent. Repositionnement périmé ignoré, aucun changement de scroll desktop. Recette deux contextes Chromium à 375×627 avec poids SL réels, transport simulé : haut de main 4,2px, bas des options −1,8px, indicateur 580,2px dans viewport 627px. Le registre de convergence `CHECKLIST_VERSION_FINALE.md` se trouve dans la source, et suit tous les correctifs à conserver et les validations restantes.

### V26 — alertes BRL-SL et chargement anticipé
Le moteur BRL-SL (WBridge5) reste sélectionné par défaut et conserve ses poids et
ses décisions actuelles. Les alertes publiques reposent sur des essais spécifiques
à SL. Les poids immuables sont servis depuis l'origine de PLAY2, téléchargés
discrètement dès l'accueil et mémorisés après vérification SHA-256 ; invités,
Pons et réseaux contraints n'enclenchent pas ce préchargement. Le diagnostic local
indique le numéro du code et celui de la page, sans imposer de rafraîchissement.
Blackwood 5 clés : étude isolée, **non intégrée** à V26.

### V27 — reprise explicite des erreurs robots
Vérifie l'identité de la donne et le préfixe exact des annonces avant toute
réponse asynchrone. Pas de Passe de remplacement en cas d'erreur ; un bouton
Réessayer est proposé, et le reste d'une séance peut continuer. Décision bornée,
résultats périmés ignorés, pré-calcul et modes anciens conservés.

V28 (diagnostic explicite PLAY2) : lien `?direct-test=1`, création d’une salle directe à huit chiffres sans réservation ni stockage cloud ; même chemin de connexion que le secours automatique, sans modifier la création habituelle. Le paramètre est supprimé après création et dans le lien partagé. Vérifié sur trois parcours Chromium (0 requête API en test, aucun changement des refus cloud ni de la version normale) et deux négociations SDP avec PeerJS 1.5.4. Connexion physique PC/iPhone encore à valider. Source `b01a1f6d367c5beb61dfb95aa2a042d19c7d8d19`.
