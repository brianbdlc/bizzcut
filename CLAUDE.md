# Bizzcut · instructions pour Claude

Bizzcut est le kit de montage de reels de Bizzgrowth. Les reels sont verticaux (1080×1920, 30 fps) et faits à partir de **prises brutes**. Dayanne raconte et filme; toi, tu prépares le montage, les sous-titres, les scènes graphiques, l'assemblage et la révision.

Chaque look est un **style** avec sa fiche dans `docs/estilos/<nom>.md` (et son code dans `kit/estilos/<nom>/` quand il en a un). Il y en a six :
- **caso-cliente** (violet) : reels de cas clients.
- **producto-promo** (16:9) : vidéos de produit qui vendent du logiciel (exemples dans `proyectos/producto-*/`).
- **tutorial-repo** (16:9) : tutoriels pour installer, utiliser et adapter un dépôt.
- **reel-promo** (9:16) : reel promotionnel **avec Dayanne** à la caméra.
- **promo-animada** (9:16) : promo animée d'un produit, **sans personnes**.
- **objeto-3d** : images 9:16 de produit, **sans personnes** (kit dans `kit/estilos/objeto-3d/`).

**Repère d'abord la demande dans UN style et lis seulement cette fiche. Ne mélange pas les règles entre les styles.** Si la demande rentre dans deux (par exemple, « une promo de BizzCut » : image, promo animée ou reel avec Dayanne), pose une seule question courte. Si elle ne rentre dans aucun, demande si on en construit un nouveau (voir « Ajouter un style » dans le README). Ne force pas caso-cliente partout.

## Ce qu'il y a d'autre dans le dépôt
- `challenge/` : l'AI Challenge au complet, avec son kit, ses skills et ses agents dans `challenge/.claude/`. Ses vidéos de cours utilisent le style **challenge** (palette crème), et ce style ne s'utilise pas en dehors des cours.
- `laboratorio/` : code propre à OpusVideos (engine-film et autres), comme source d'idées.
- `../reel-studio` : l'éditeur, qui s'installe avec `./instalar.sh`.

## Avant de commencer un reel
1. Lis `docs/01-flujo.md` (le flux complet, pareil pour tous les styles) et la fiche du style choisi (`docs/estilos/<style>.md`).
2. Regarde l'exemple du style : pour caso-cliente, `proyectos/fede/`. C'est l'étalon approuvé : sous-titres (`capa_subs.html`) et trois scènes.
3. Si l'environnement n'est pas installé (il manque `.venv/` ou `kit/herramientas/node_modules/`), lance `./instalar.sh`.

## Quand il arrive beaucoup de matériel
C'est normal : des dizaines de prises, des répétitions, des faux départs et des silences. Au début ça n'a pas de sens, et c'est normal.
1. `inventario.py` sur le dossier (`material/<session>/`). Transcrit une seule fois et reste en cache.
2. Lis `_inventario/inventario.md` au complet et regarde `tomas.jpg`.
3. Construis la **carte du matériel** : quels sujets ou reels il y a, quelles phrases disent chaque chose, quelle version utiliser parmi les répétées (★ est la dernière complète, mais écoute si tu doutes) et quelles prises sont du B-roll.
4. Montre-la à Dayanne avant de couper.
5. Coupe par phrases (`"frases": [...]` dans `montaje.json`). Les voix hors champ et les écrans se couvrent avec `"cubrir"`. Avant d'enlever un silence marqué ▲, regarde sa photo : ça peut être un geste ou quelque chose qu'on montre.
6. Vérifie : `transcribir.py` sur le montage avertit si un mot a été mangé ou ajouté.

## Règles qu'on ne brise pas
- **Coupe sèche par défaut.** Les sauts dans le même plan se couvrent avec un punch-in, qui est automatique. Flashs : 1 ou 2 par reel maximum.
- **L'audio du B-roll ne s'utilise jamais.**
- **Zone sécuritaire de Reels/TikTok :** rien d'important au-dessus de 270 px, en dessous de 1440 px ni à droite de 940 px. Sous-titres de caméra : taille et position **fixes** en bas (`abajo: 1420`, `claveMax: 130`), sans mesurer le visage. Insignes fixes en haut (`y: 0.22`). Ça se vérifie avec `revisar.py --zonas`.
- **Seulement des prises brutes.** N'utilise jamais comme base une vidéo déjà montée, parce que ses sous-titres incrustés feraient doublon avec les nôtres. Ne couvre ni n'efface jamais de textes incrustés avec des flous, des correctifs ou des remplissages. S'il n'y a qu'une vidéo montée, avertis et demande les prises originales.
- **Données réelles du cas.** Noms, messages, heures, canaux et chiffres viennent du client. S'ils manquent, on les demande; on ne les invente pas.
- **Rien de sombre par défaut.** Les palettes sombres ont déjà été rejetées : des fonds clairs ou de couleur vive, comme le violet du style caso-cliente.
- **Vertical pensé pour le vertical.** On ne recadre jamais un design horizontal : chaque scène se compose pour 1080×1920.
- **Français québécois réel**, tel qu'on le parle. Les termes qui se disent en anglais (dashboard, lead) restent en anglais.
- **Animation déterministe.** Tout va dans la ligne de temps GSAP en pause :
  - rien de `tl.call`, `onUpdate`, `setTimeout`, `@keyframes`, `transition` ni `Math.random`;
  - les changements d'état se font avec `tl.set` et des tweens.
- **Sans débordements.** Respecte les règles de `docs/03-escenas.md` : flex pour le texte variable, largeur du texte le plus long, `nowrap` + `ellipsis`, écriture lettre par lettre avec le texte complet invisible dès le début.
- **Une seule bande de sous-titres** dans les scènes (`y: 0.15`, `modo: "tenue"`). Dans les segments avec scène, les blocs sortent de `capa_subs.html`.
- **Révision avec des photos.** Utilise `render.js --fotos` et `revisar.py`. N'ouvre pas de vidéos dans un lecteur pour les réviser. Révise avant de dire que quelque chose est prêt et dis ce que tu as révisé.
- **N'écrase pas** un `salida/final.mp4` que Dayanne a déjà ou a publié : sauvegarde la nouvelle version sous un autre nom (`final_v2.mp4`).

## Commandes (depuis la racine du dépôt; Python avec `source .venv/bin/activate`)
| Pour | Commande |
|---|---|
| Inventaire de plusieurs prises (première étape) | `python kit/herramientas/inventario.py material/<session>` |
| Nouveau reel | `./nuevo_reel.sh <nom>` |
| Couper (par phrases, par secondes ou l'export de reel-studio) | `python kit/herramientas/armar.py proyectos/<r>/montaje.json --solo-corte` |
| Transcrire le montage | `python kit/herramientas/transcribir.py proyectos/<r>/salida/corte.mp4 proyectos/<r>` |
| Photos d'une composition | `node kit/herramientas/render.js proyectos/<r> <comp>.html - --fotos 1,4,8 --carpeta proyectos/<r>/salida/fotos` |
| Couche de sous-titres | `node kit/herramientas/render.js proyectos/<r> capa_subs.html proyectos/<r>/salida/capa_subs.mov --alfa` |
| Scène | `node kit/herramientas/render.js proyectos/<r> escena_x.html proyectos/<r>/salida/escena_x.mp4` |
| Assembler | `python kit/herramientas/armar.py proyectos/<r>/montaje.json [--rapido]` |
| Réviser | `python kit/herramientas/revisar.py proyectos/<r>/salida/final.mp4 [--uniones t1,t2] [--en t --grande]` |

## reel-studio
Pour couper beaucoup de matériel, les punch-ins, les transitions, le découpage de la personne, la musique et le mastering, utilise **reel-studio** (`../reel-studio`, par MCP). Voir `docs/05-reel-studio.md`. Le style mesuré est `st_caso-cliente-violeta`. Ça s'exporte **sans sous-titres**, parce que les sous-titres sont ajoutés par ce kit.

## Où se trouve chaque chose
- `kit/estilos/caso-cliente/` : `caso.css` et `caso.js` (`CC.subtitulos`, `CC.insignia`, `CC.ICONOS`). API dans `docs/02-subtitulos.md`.
- `kit/herramientas/` : `render.js`, `armar.py`, `transcribir.py`, `revisar.py`.
- `proyectos/_plantilla/` : `capa_subs.html`, `escena_plantilla.html` et `montaje.json`.
- `referencia/` : mesures du reel original (tokens, analyse, photogrammes). C'est pour consultation seulement : il ne faut pas les modifier.
