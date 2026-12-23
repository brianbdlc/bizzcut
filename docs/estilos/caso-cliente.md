# Style caso-cliente (violet)

**Référence :** le reel « Fede » (9:16, 81 s) : un cas client dans un cabinet dentaire, avec Dayanne et Fede. La vidéo originale n'est pas dans le dépôt; ses photogrammes si, dans `referencia/img/`.

**Objectif :** reproduire le système visuel et **l'améliorer**, surtout les exemples graphiques.

**Il est aussi dans reel-studio** comme style `st_caso-cliente-violeta` (11 règles) : `reel-studio/st_caso-cliente-violeta.json`, s'importe avec `reel-studio/importar_estilo.sh` et s'applique avec `apply_style` (voir `docs/05-reel-studio.md`).

**Comment ça a été mesuré :**
- analyse de référence de reel-studio : `referencia/analisis_reel_studio.json`;
- `juez-reels` (github.com/Bizzgrowth/juez-reels) : `referencia/mediciones_juez.md`;
- photogrammes en pleine résolution, dans `referencia/img/`.

Les couleurs sortent de pixels de la vidéo. Les typographies ont été identifiées en les comparant côte à côte (`referencia/img/comparacion_fuentes.png`).

> Note : les citations ci-dessous reproduisent mot à mot ce que dit la voix dans la vidéo de référence (preuve de mesure, pas de la prose à traduire) — elles restent en espagnol, langue originale de l'enregistrement.

---

## 1. Structure (blocs)

| Temps | Ce qu'on voit | Ce qu'on entend | Fonction |
|---|---|---|---|
| 0,0–4,8 | Dayanne en vlog, caméra à la main, punch-in à 3,2 s. Insignes : 🦷 et la carte de la Colombie | « Acompáñame a automatizar un consultorio de uno de los mejores odontólogos del país » | Accroche |
| 4,8–16,0 | Entrée avec un flash de 0,17 s. Plan à deux : Dayanne interviewe Fede sur le fauteuil. Insignes : WhatsApp « +99 » et un robot avec « ? » | Fede : son temps part dans WhatsApp et à prendre des rendez-vous | Problème |
| 16,0–24,0 | B-roll : cellulaire avec WhatsApp réel | Voix hors champ : « convierte cada mensaje en un paciente agendado » | Promesse |
| 24,0–37,1 | **Graphiques 1 :** tache noire qui balaie, icônes Instagram et WhatsApp « +99 », fenêtre de verre, robot dans des anneaux | « Todo lo que vivía disperso… en un solo lugar… agente omnicanal » | Comment ça fonctionne |
| 37,1–41,2 | B-roll : iPad avec le dashboard | « cuánto está convirtiendo » | Preuve |
| 41,5–43,2 | Dayanne détourée sur fond violet avec une carte flottante (la pub) | « ¿Alguien dejó sus datos en un anuncio? » | Exemple |
| 43,4–54,0 | **Graphiques 2 :** carte de verre avec robot et onde vocale. La voix de l'agent se fait entendre | « un agente de voz lo llamará… » + échantillon de la voix de l'agent | Exemple |
| 54,2–62,6 | Plan à deux, debout, avec le portable | Voix hors champ : suivi, anniversaire, nettoyage | Autres fonctions |
| 62,6–67,0 | B-roll : portable avec Claude Code | « para recordarle su limpieza dental » | Preuve |
| 67,2–76,0 | **Graphiques 3 :** clinique en 3D emoji avec des patients qui se perdent; utilisateur + dans des anneaux | « deja de perder pacientes… atención de principio a fin » | Résultat |
| 76,1–81,2 | Plan à deux | « ¿Qué te parece el sistema? », Fede : « Excelente, demasiado práctico » | Conclusion |

**Rythme mesuré :**
- 7,4 coupes par minute, plan moyen de 7,4 s.
- Transitions : 40 % flash de 0,17 s, 40 % coupe et 20 % zoom.
- Punch-in au début d'une phrase, environ 1,5 par minute.
- Débit : 191 mots par minute, pauses de 0,26 s (maximum 0,4 s).
- 134 changements de texte par minute : le texte bouge tout le temps.

---

## 2. Tokens de design

**Sous-titres (la signature du style) :**

| Niveau | Typographie | Taille (sur 1080 de large) | Couleur | Détail |
|---|---|---|---|---|
| Remplissage (« Acompañarme a ») | Inter 700 (ou SF Pro Bold) | ~52 px | #FFFFFF | halo doux : ombre 0 2 6 rgba(40,0,60,.45) |
| **Clé** (« automatizar ») | **Tinos / Times 700** | ~96 px | dégradé vertical #E27CFF → #B23EE8 (médiane mesurée **#D05AF7**) | ombre 0 3 2 rgba(60,0,90,.6) + éclat violet; chevauche ~25 % la ligne du dessus |
| Finale (« del país ») | Inter 700 | ~40 px | #FFFFFF à 85 % | sous la clé |
| Clé de l'invité | Inter 700 sur la première ligne | ~52 px | **#AAE330** (vert lime mesuré) | quand Fede parle |

- **Position :** sur la caméra, centré à y ≈ 0,73 de la hauteur. Dans les graphiques, en haut, entre y 0,10 et 0,22.
- **Rythme :** de 1 à 4 mots par bloc. Celles qui ne sont pas encore dites apparaissent en estompé, à 35 %.
- **Entrée :** pop avec flou. La clé grossit de 80 à 100 % en environ 6 images.

**Palette :**
- Fond des graphiques : dégradé **#8E3DE2** (en haut) → **#A974EC** (au centre) → **#AC81E6** (en bas).
- Variante à plus fort contraste : #9B63DE → #7A4CB4.
- Courbe de lumière : blanc avec flou large.
- Tache de balayage : #000 aux bords organiques.
- Accent principal **#A460E1**; accent secondaire #DF90D0. Ce sont les dominantes de la vidéo.

**Insigne de verre :**
- Cadre arrondi (rayon ~22 %) en violet translucide (#B98CF0 à 55 %), avec bordure de 2 px #E6CCFF et éclat extérieur violet.
- À l'intérieur : une icône blanche ou un emoji. Sur les icônes d'applis, bulle rouge « +99 ».
- Taille : ~110 px sur la caméra et ~140 px dans les graphiques.

**Caméra et transitions :** vlog à la main, punch-in avec flou de mouvement, flash blanc de 5 images et whips aux entrées vers le B-roll.

**Son :**
- Aucune pause en silence (−30 dB) : il y a toujours un lit d'ambiance ou une musique discrète.
- Plus de graves dans les graphiques (−22 dB contre −31 dB sur la caméra).
- Un coup à 41,2 s, à la transition vers le détourage de Dayanne.

---

## 3. Ce qui est à améliorer (ce qu'il ne faut pas copier)

**Graphiques (le plus faible de la vidéo) :**
1. **Textes superposés.** À 27–31 s « Ahora » se retrouve sous « las citas viven ». À 44 s, « un agente / de voz / lo llamará » sont trois lignes chevauchées. → Dans les graphiques, une seule bande de sous-titres réservée et jamais deux blocs en même temps.
2. **Plans fixes et longs.** La carte du robot dure 43,4–54 s (~10 s) et seule l'onde change. Le robot dans les anneaux dure 32–37 s. → Maximum 2,5 s sans changement visible : une donnée apparaît, une animation avance ou la caméra change.
3. **Icônes génériques et mélangées.** Il y a un robot plat noir, un autre en verre, l'immeuble en 3D emoji d'Apple et les logos plats des applis. → Un seul système d'icônes, par exemple 3D emoji volumétrique (reel-studio a la bibliothèque `volume`) plus du verre pour les applis.
4. **Exemples abstraits au lieu de concrets.** La « fenêtre avec des applis » est vide et l'« agent vocal » n'est qu'une onde. → Montrer **le cas réel, recréé avec des données** :
   - **« tout au même endroit » :** une boîte de réception unifiée qui se remplit de messages réels (« Hola, ¿tienen cita el jueves? » venant d'Instagram et de WhatsApp) et qui se transforment en lignes de patients.
   - **« agent vocal » :** écran d'appel entrant (« Clínica Fede · llamando ») avec la transcription en direct de ce que dit l'agent, et à la fin un rendez-vous qui s'ajoute au calendrier.
   - **« suivi » :** ligne de temps du patient : rendez-vous → message une semaine après → anniversaire avec rabais → rappel à 6 mois.
   - **« dashboard » :** un compteur qui monte (leads → rendez-vous → % de conversion) au lieu de l'iPad flou.

   Les scènes de `proyectos/fede/` résolvent déjà la boîte de réception, l'appel de l'agent et le parcours du patient.
5. **Le balayage noir** de la transition ressemble à un bord de masque inachevé. → Balayage avec une forme violet foncé (#2A0E4A), douce, ou le remplacer par la courbe de lumière.

**Le reste :**
6. **Audio saturé.** Le vrai pic atteint +1,6 dBFS. → Limiteur à −1 dBTP et mastering à −14 / −15 LUFS.
7. **Accroche.** « Acompáñame a… » ne crée pas de tension. → Ouvrir avec le résultat ou la douleur (« Este odontólogo perdía pacientes por no contestar WhatsApp ») et montrer quelque chose de concret dès la première seconde.
8. **Appel à l'action.** Il n'y en a aucun. → Terminer avec un, parlé et à l'écran.
9. **Densité de texte.** 134 changements par minute, ça fatigue. → Dans les graphiques, que le sous-titre accompagne mais que la donnée visuelle soit la vedette.

---

## 4. Ce que le kit a déjà réglé de cette liste

| Amélioration | Où c'est |
|---|---|
| Sous-titres à 3 niveaux calibrés contre l'original | `kit/estilos/caso-cliente/` (`CC.subtitulos`) |
| Insignes de verre avec des icônes réelles (dent, Colombie avec sa silhouette réelle, WhatsApp +99, robot, gâteau) | `CC.insignia` |
| Boîte de réception unifiée avec l'agent au travail (clavardage qui s'ouvre, réponses, rendez-vous pris) | `proyectos/fede/escena_bandeja.html` |
| Appel de l'agent vocal avec transcription en direct et rendez-vous pris | `proyectos/fede/escena_voz.html` |
| Sans agent vs. avec agent + parcours du patient | `proyectos/fede/escena_resultado.html` |
| Audio à −14 LUFS avec plafond de −1,5 dBTP | `kit/herramientas/armar.py` |
| Une seule bande de sous-titres dans les graphiques, jamais deux textes superposés | mode `tenue`, `y: 0.15` |

En attente (idées, pas faites) : compteur du dashboard (leads → rendez-vous → %), accroche avec le résultat en premier, appel à l'action à la fin.
