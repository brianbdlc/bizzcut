# Style reel-promo (reel promotionnel avec Dayanne, 9:16)

Reel pour IG et TikTok qui vend quelque chose de nous, par exemple l'éditeur BizzCut, avec **Dayanne protagoniste**. Elle parle à la caméra et les effets passent autour et derrière elle. Il doit accrocher et vendre, pas expliquer calmement.

- **Exemple :** `proyectos/editar-con-claude/`. La v3 (`salida/editar_con_claude.mp4`) a séduit Dayanne et c'est le niveau de qualité à maintenir. La v4 a changé le message : « notre éditeur, piloté par Claude ».
- **Nom de l'éditeur :** à l'écran c'est **BizzCut**, jamais « Reel Studio ». La v4 est sortie avec « Reel Studio » et ça reste à corriger.

## Référence approuvée
@vibha.in.progress (« c'est comme ça que je veux, c'est comme ça que je les aime ») : texte derrière la tête, cartes en orbite, liste de vérification, sceau, commentaire IG, compteur. Son code et ses designs ont une licence non commerciale, alors on en fait des versions maison. **Avant de construire, on montre des références à l'utilisateur.**

## Règles
- **reel-studio en premier, jamais à partir de zéro.** Les effets type Vibha existent déjà là (`knowledge/recipes/`, `studio/templates/`, `python -m studio` avec matting, depth, grade et son). L'utilisateur l'a répété « mille et une fois ».
- **Dayanne dans presque tout le reel,** avec les effets réellement appliqués sur ses prises. Seulement des prises brutes : jamais effacer ni cacher des sous-titres incrustés.
- **Rythme :** une coupe chaque 0,5 à 1,2 s, typographie promo grande et mouvement constant. Jamais la moitié de l'écran vide.
- **Le visage est respecté :**
  - jamais d'effets, de textes, de widgets ni de sceaux dessus (on détecte sa boîte et on laisse une marge);
  - texte derrière elle seulement avec un matting propre;
  - jamais un plan qui se termine ou se fige avec les yeux fermés (ça se vérifie avec le détecteur de clignement).
- **Rien de brisé ni d'infantile.** Pas de lignes isolées ni de cadres à moitié construits. Pas de personnages 2D ni de caricatures (« hoooorrible », « on dirait monté par un enfant »).
- **Comment ça se demande :** avec l'**appli de Claude** (réplique fidèle), pas le terminal. Pas besoin de dire dans quelle langue ça a été demandé.
- **Ce qu'on n'offre pas :** aucun outil audio (nettoyer l'audio, enlever le bruit).
- **Son :** les SFX passent subtils et sous la voix, avec le mix à −14 LUFS. S'il manque un son, on le génère avec ElevenLabs. On ne fait pas d'excuses de licence.
- **Conclusion :** le CTA « COMMENTE "MOT" », sans URL.
- **Avant de le montrer,** on révise le storyboard avec la question « est-ce que ça vend? ».
