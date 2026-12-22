# Prompt d'origine

Il décrit l'intention du jeu. Le jeu existe déjà : ne pas le recréer à partir de ce texte.

```text
Tu es un développeur de jeux senior et directeur artistique, spécialiste de
Three.js et du game feel. Crée un jeu de course et de combat automobile en
3D, jouable dans le navigateur. Deux priorités : une conduite agréable et un
rendu visuel vraiment beau.

UNIVERS
Désert post-apocalyptique original : bolides bricolés, rouille, pointes, fumée
noire, soleil écrasant. N'utilise aucun nom, personnage, véhicule ou logo
d'une œuvre existante.

FORMAT TECHNIQUE
- Un seul fichier HTML (CSS et JS inclus), Three.js récent en modules ES
  chargé depuis un CDN (import map), avec ses modules de post-traitement.
- Aucun autre fichier externe : modèles, textures et sons générés par le
  code (Web Audio pour les sons).
- Isole la création des véhicules dans une fonction, pour pouvoir y brancher
  des modèles GLB plus tard.
- 3 niveaux de qualité (bas, moyen, élevé) et résolution adaptative.
  Objectif : 60 images/s en moyen sur un ordinateur portable courant.
- InstancedMesh pour le décor, particules recyclées.
- Physique arcade maison, à pas de temps fixe.

DIRECTION ARTISTIQUE (priorité forte)
Style réaliste stylisé, comme un film d'action tourné au coucher du soleil.
Chaque image du jeu doit pouvoir servir d'affiche.
- Lumière : soleil bas et chaud, ombres longues et douces, reflets
  d'environnement sur les métaux, rendu HDR avec tone mapping ACES.
- Palette : sable orange et ocre, ombres bleu-vert, touches de rouge
  rouille. Aucune couleur criarde.
- Terrain : grandes dunes aux crêtes nettes, rides de sable en normal map,
  traces de pneus persistantes, canyon aux strates rocheuses.
- Profondeur : brume atmosphérique, silhouettes de ruines à l'horizon,
  ciel dégradé avec nuages de poussière.
- Véhicules : 6 modèles différents, reconnaissables de loin, carrosseries
  biseautées, moteurs apparents, échappements, arceaux, pointes, plaques
  soudées. Matériaux PBR : rouille, peinture écaillée, métal nu, chrome
  sale. Roues qui tournent, braquent et suivent le relief.
- Effets : poussière volumineuse éclairée par le soleil, étincelles,
  flammes d'échappement pendant le boost, explosions avec débris et fumée.
- Post-traitement dosé : bloom léger, vignettage, étalonnage des couleurs,
  flou de vitesse pendant le boost, distorsion de chaleur, anticrénelage.
- Mise en scène : travelling autour de la voiture sur l'écran titre et dans
  le garage, bref ralenti lors des destructions.

BOUCLE DE JEU
Garage > course de 3 à 4 minutes > gains en ferraille > améliorations >
course suivante. 3 courses de difficulté croissante.

COURSE
- 1 joueur contre 5 pilotes IA, sur une piste ouverte à checkpoints : dunes,
  canyon, carcasses, tremplins, 2 raccourcis risqués.
- Victoire en finissant premier ou en éliminant tous les adversaires.
- Défaite si la voiture est détruite. En panne sèche, elle avance au ralenti.
- Si le joueur est bloqué ou retourné : touche de remise en piste.

CONDUITE
- Sensation lourde et nerveuse : dérapages contrôlables, suspension visible,
  sauts, perte d'adhérence dans le sable mou.
- Caméra de poursuite souple : recul et champ de vision élargi avec la
  vitesse, secousses aux impacts, jamais à travers le décor.

SYSTÈMES DE JEU
1. Carburant : baisse en roulant, 4 fois plus vite pendant le boost. Se
   recharge avec des bidons sur la piste ou volés aux épaves.
2. Éperonnage : dégâts selon la vitesse et l'angle ; attaquer par le flanc
   est avantageux.
3. Harpon : s'accroche à un adversaire proche pour le freiner ou le dévier
   vers un obstacle. Recharge de 8 secondes.
4. Dégâts visibles : pièces qui se détachent, fumée, puis explosion.
5. Ferraille : gagnée au classement et aux destructions. Améliore moteur,
   blindage, réservoir et harpon (3 niveaux chacun), avec un changement
   visible sur la voiture.
6. Tempête de sable dans la dernière course : visibilité réduite, vent
   latéral, éclairs dans la poussière.

IA
3 comportements : le fonceur (éperonne), le tacticien (suit la meilleure
trajectoire), le charognard (vise les voitures abîmées). Les IA évitent les
obstacles, se débloquent seules et ne trichent pas de façon visible.

CONTRÔLES
- Clavier : ZQSD et WASD (positions physiques des touches) et flèches ;
  Espace = frein à main, Maj = boost, E = harpon, R = remise en piste,
  Échap = pause.
- Boutons tactiles sur mobile.

SON
Moteur dont le son suit le régime, vent, chocs métalliques, percussions
tribales qui s'intensifient avec l'action. Bouton pour couper le son.

INTERFACE EN FRANÇAIS
- Sobre, peu d'éléments, typographie forte de style pochoir.
- Écran titre, garage, position, vitesse, carburant, état de la voiture,
  recharge du harpon, mini-carte, pause, réglage de qualité, écran de fin
  avec bouton rejouer.

MÉTHODE
1. Code d'abord conduite + piste + caméra, et vérifie que c'est agréable.
2. Pose ensuite la lumière, le terrain et un premier véhicule soigné, pour
   fixer le niveau visuel de tout le jeu.
3. Ajoute l'IA, puis le combat, puis le garage, puis les effets.
4. Regroupe tous les réglages (vitesse, adhérence, dégâts, consommation,
   lumière) dans un objet CONFIG commenté en haut du code.
5. Teste une partie complète, du titre à l'écran de fin, sans erreur dans
   la console.
6. Fais des captures de l'écran titre, du garage, d'une course et d'une
   explosion. Critique-les (lumière, composition, lisibilité, aspect
   « prototype ») et corrige les 5 plus gros défauts avant de livrer.

Livre un jeu complet et jouable, sans fonction laissée vide ni « à faire ».
S'il faut réduire, garde la qualité de conduite et la beauté de l'image, et
retire des options de jeu.
```
