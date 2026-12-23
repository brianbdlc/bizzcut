# Style objeto-3d (images 9:16 pour réseaux)

Images de produit pour Instagram et TikTok (1080×1920). Le produit apparaît comme un **objet physique en 3D**, incliné, avec des couches et des ombres, et autour il porte un grand titre, des cartes et des autocollants. L'équipe l'a approuvé le 2026-12-14 avec les 3 pièces de BizzCut. Ça a l'air d'avoir été fait par un modèle d'image, mais c'est du HTML et du CSS, donc ça se modifie et se ressort en secondes. Ça vient de la même famille que les promos de BizzSound et Open Bot Avatar.

Les pièces approuvées sont dans `proyectos/editor-imagenes-ig/salida/` (`bizzcut_ig_1_reel_en_minutos_amarillo`, `_2_tomas_a_reel_violeta`, `_3_tu_lo_pides_coral`) et l'objet seul en PNG transparent dans `bizzcut_consola_pieza_amarilla.png`.

## Règles (ce qu'on a appris en 5 rondes)
- **Jamais de personnes.** Ni Dayanne ni personne d'autre : ni photos, ni photogrammes de prises, ni cellulaires avec quelqu'un dedans. Pas de promos déjà montées comme remplissage non plus.
- **Le protagoniste est le produit, comme objet.** BizzCut est une console de montage : écran avec une ligne de temps (pistes VIDÉO, TEXTE, FX et AUDIO, clips en dégradé, mots avec un surligné, silences découpés en rouge rayé et la tête de lecture), DEL, 4 molettes (COUPER, SOUS-TITRES, EFFETS, RYTHME) et 8 pads (COUPE, ZOOM, SOUS-TITRES, FX, B-ROLL, SFX, MUSIQUE, EXPORTER), avec 1 ou 2 pads allumés avec de l'éclat.
- **Une idée par pièce, et que ce soit un bénéfice concret :** « Ton reel prêt en minutes. », « De 14 prises à 1 reel. », « Tu le demandes. BizzCut monte. ». Ça va en Jakarta 800 de 136 à 150 px avec un tracking négatif, et la deuxième ligne dans un bloc de couleur tourné d'environ −2° ou dans la couleur d'accent.
- **Couleurs saturées, un fond par pièce :** jaune `#FFD60A` avec console noire et orange `#FF7A1A`; violet `#5B2BFF→#2A0E8F` avec console blanche et violet `#6E3BFF`; corail `#FF7A3D→#F2295F` avec console crème et rose `#F2295F`. L'accent de la console sort du fond.
- **Claude reste discret.** La pastille « ✦ Fonctionne avec Claude » en haut à droite, le curseur « Claude » sur un contrôle et des cartes « TOI À CLAUDE · <commande> », qui sont ce que la personne lui demande.
- **Couches autour de l'objet :** de 1 à 3 cartes blanches tournées entre −4° et 6° avec ombre longue (`0 24px 50px`), comme « −38 s de silences et d'erreurs », « 112 effets prêts », « 0:27 reel_final.mp4 · prêt » ou « 9:16 Prêt pour Reels et TikTok ». Pas plus de 4 éléments isolés.
- **En bas, fixe :** le bouton « Essaie-le aujourd'hui → » et « Reels · Cours / Tutoriels · Promos ».
- **L'objet peut déborder un peu du cadre,** mais on ne coupe jamais de textes ni de contrôles importants.

## Fichiers (`kit/estilos/objeto-3d/`)
- `disp.js` :
  - `bizzcut(el, T)` construit la console. `T` porte x, y, échelle, rx, rz, corps, tranche, pad, accent, écran, teinte, gris, éclairé, molette, del, sombra, état, clips, dégradés, mots et motAllumé.
  - `cursorClaude(el, x, y, couleur)`.
  - `commande(el, x, y, texte, couleur, rotation)`.
  - `h(balise, css, parent, html)`.
- `base.css` (canevas de 1080×1920, polices, grain) et `comun.js` (`logo()`, `onda()`, icônes `CHISPA` et `TIJERA`).
- `ejemplos/f1.html`, `f2.html` et `f3.html` : les 3 pièces approuvées. `ejemplos/solo1.html` : l'objet seul, sur fond transparent.
- `render.sh` :
  - `./render.sh ejemplos/f1.html salida/` sort un PNG de 2160×3840 et un JPG de 1080×1920;
  - `./render.sh --solo ejemplos/solo1.html salida/ [sombra]` sort un PNG transparent détouré, avec ou sans ombre au sol.

## Pour un autre produit
Copie une pièce de `ejemplos/`, change le titre, les textes des cartes et la palette. Si le produit n'est pas un éditeur, construis son objet dans une autre fonction, à côté de `bizzcut()`, avec la même recette : corps avec tranche en couches (`translateZ`), couvercle, écran avec son vrai contenu, contrôles avec `translateZ` et la vue `rotateX(46deg) rotateZ(-22deg)`. Vérifie l'aperçu et un extrait en pleine résolution avant de livrer.
