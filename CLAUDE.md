# Mad World (ancien nom : Dernier Bidon)

Jeu web 3D de course et de combat automobile dans un désert post-apocalyptique original.

## Fichiers
- `mad-world.html` : le jeu complet. C'est la version de référence.
- `prompt-origine.md` : l'intention de départ.
- `versions/` : copies des anciennes versions (à créer à la première modification).

## Travailler sur le disque
- Lis et modifie les fichiers directement dans ce dossier.
- Avant une modification, copie le jeu dans `versions/` avec la date dans le nom.
- Ne réécris jamais le jeu de zéro : pars de `mad-world.html`.

## Règles techniques
- Un seul fichier HTML, Three.js chargé depuis un CDN (Internet nécessaire), modèles, textures et sons générés par le code, sauf la musique (MP3 en base64 dans la balise `#musique` en fin de fichier, réglée dans `CONFIG.musique`) et les voix : MP3 en base64 dans `VOIX`, jouées par `Son.dire(moment, priorité)`, réglées dans `CONFIG.voix`.
- La clé de sauvegarde `dernier-bidon-v1` garde l’ancien nom : la changer effacerait les progressions.
- Les réglages (vitesse, adhérence, dégâts, difficulté, lumière) sont dans `CONFIG`, les circuits dans `COURSES`.
- Les niveaux Facile, Normal et Difficile sont dans `CONFIG.difficulte` (multiplicateurs).
- Manette Xbox : `manette(dt)` (API Gamepad, disposition standard), menus par `viser()`, réglages dans `CONFIG.manette`. La manette seule ne peut pas activer le son : il faut un clic ou une touche.
- Les voitures sont créées dans `creerVehicule`. Des modèles GLB pourront y être branchés.
- Garde le jeu fluide sur un ordinateur portable courant.

## Style
- Coucher de soleil, sable ocre, rouille, ombres froides.
- Aucun nom, véhicule ou logo d'une œuvre existante.
- Interface en français, sobre, typographie pochoir.

## Méthode
- Tutoie l'utilisateur et explique les changements simplement.
- Ne modifie que ce qui est demandé et signale les effets sur le reste.
- Teste une course complète, du titre à l'écran de fin, avant de livrer.
