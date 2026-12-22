# Mad World

Jeu 3D de course et de combat automobile dans un désert post-apocalyptique, jouable dans le navigateur sur ordinateur et sur téléphone.

## Jouer

Télécharge `mad-world.html` et ouvre-le dans un navigateur récent. Il faut Internet : la bibliothèque Three.js est chargée depuis un CDN.

## Commandes

- ZQSD, WASD ou flèches : conduire
- Espace : frein à main
- Maj : boost
- E : harpon
- R : remise en piste
- Échap : pause
- Sur téléphone : commandes tactiles à l'écran

Avec une manette Xbox, clique une fois dans la page pour activer le son, puis appuie sur A :

- RT : accélérer
- LT : freiner, reculer
- Stick gauche : tourner
- A : boost
- X : harpon
- B : frein à main
- Y : remise en piste
- Menu : pause

## Contenu

- `mad-world.html` : le jeu complet, dans un seul fichier
- `CLAUDE.md` : règles pour modifier le jeu
- `prompt-origine.md` : l'intention de départ
- `outils-voix/` : scripts Python utilisés pour fabriquer les cris

La musique, « Speed Race », est intégrée au fichier du jeu.

## Crédits

- Voix : cris de synthèse créés avec [Chatterbox](https://huggingface.co/onnx-community/chatterbox-ONNX) (licence MIT), à partir d'extraits de la base [CREMA-D](https://github.com/CheyneyComputerScience/CREMA-D) (Open Database License).
- 3D : [Three.js](https://threejs.org) (licence MIT).
