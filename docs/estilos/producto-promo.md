# Style producto-promo (vidéo de produit, 16:9, courte)

Vidéo de **75 à 100 s** qui vend un produit logiciel comme produit : ce que c'est, pour qui, quel problème ça résout et comment ça s'utilise au quotidien, le tout fonctionnant pour vrai. C'est une promo : chaque bloc pose quelque chose du côté affaires et le résout en peu de mots, sans s'étendre en explications.

Approuvé en décembre 2026 avec les 4 produits de Bizzgrowth pour Whop (commerce en ligne, esthétique, construction, avocats). Les exemples complets sont dans `proyectos/producto-*/`, et la référence la plus soignée est `producto-constructora/`.

## Arc (6 à 8 blocs, de 1 ou 2 phrases chacun)
1. **Accroche avec la douleur du secteur**, à la deuxième personne : « Si tu as une entreprise de construction, ça t'arrive : … ». Se termine par « Bizzgrowth X est… », une phrase qui dit ce que c'est.
2. **Le panneau :** « Voici comment ça fonctionne chez <entreprise d'exemple> ». Le nom de l'entreprise sort des données de démo du dépôt.
3. **De 2 à 4 moments clés de l'usage réel.** Un client écrit par WhatsApp (iPhone à côté du panneau), l'agent répond et le résultat apparaît dans le CRM au même moment : rendez-vous, commande, paiement, étape.
4. **Ce que l'IA ne fait pas,** s'il y a lieu : elle transfère les sujets médicaux ou légaux à une personne. Ça donne confiance.
5. **Conclusion :** le nom du produit et sa promesse en une ligne. Pas de prix, de cours, de Whop ni d'« inscris-toi ».

Le texte s'écrit en français québécois réel, avec les termes qui se disent en anglais en anglais (dashboard, lead, pipeline). Chaque phrase tombe sur ce qu'on voit à ce moment-là.

## Le visuel
- **Écran :** vrai Mac en plein écran dans Safari, avec de vraies captures du produit en marche. Jamais de boîtes HTML génériques.
- **Ouverture et fermeture dans le README du dépôt :** titre et slogan mis en évidence, défilement lent jusqu'au tableau « Ce que ça résout » et un zoom doux à la fin. **Jamais la racine du dépôt** : on y voit la ligne du commit, le ✕ rouge de CI, « il y a X minutes » et l'en-tête de GitHub sans session.
- **Zooms :** le bord gauche tombe juste sur le bord du menu latéral, ou le zoom est réduit jusqu'à ce que le menu et le titre entrent. En haut et en bas, ça coupe en blanc. Jamais un mot ou un titre à moitié coupé. Si une vue n'entre pas, elle passe sans zoom et on met en évidence l'important.
- **iPhone avec WhatsApp :** cache juste le menu latéral, sans laisser dépasser de texte. Les clavardages utilisent les textes du dépôt lui-même (réponses fixes, prix, horaires libres réels de l'API).
- **Données :** fictives et crédibles, et si le dépôt a des données de démo, on les utilise. Le dépôt **ne se modifie pas**. On remplit seulement les vues qui arrivent vides.
- **Sans le style de l'AI Challenge :** pas de palette crème, de cartes ni de pastilles.

## Production
1. **Scénario et storyboard :** l'agent construit `guion.md` et le storyboard (une photo par phrase). Le coordinateur les révise avec les règles ci-dessus et les approuve.
2. **Rendu muet avec voix guide :** la vidéo se rend **muette**, avec les temps d'une voix guide d'ElevenLabs. C'est la voix de Dayanne, `AhekHjUBPLXe4SvccrQL`, modèle `eleven_multilingual_v2`, et elle n'est pas livrée. Elle laisse 0,3 s d'air au début de chaque bloc. Les scènes s'animent sur les mots (`w("mot")` dans `video/tiempos.json`).
3. **Scripts à l'utilisateur :** on les remet par blocs, un paragraphe par bloc, avec le nom `<produit>_NN`. L'utilisateur génère la vraie voix dans `~/Música/<produit>/NN.mp3`.
4. **Caler la vraie voix :** avec `kit/herramientas/voz_real/`, voir son `LEEME.md`. On la transcrit, les animations se lient aux vrais mots, on rerend seulement les scènes qui ont changé et on assemble le tout à −14 LUFS. La vraie voix est souvent de 10 à 20 % plus rapide que la guide, et la vidéo raccourcit.
5. **Révision avant de livrer :** planche à 1 fps, photogrammes en pleine résolution aux transitions et aux clics, et le curseur qui clique sur la ligne que le dialogue montre ensuite.
6. **Livraison :** `salida/<produit>.mp4` (H.264 niveau 4.0, BT.709, AAC), `hoja_1fps.jpg` et `miniatura_<produit>.png`. La version muette reste dans `respaldo_guia/`.

**Machine (RX 560) :**
- `render.js --workers 1` sous le verrou de rendu. Il réutilise déjà les photogrammes immobiles : même image, de 2 à 4 fois plus rapide dans les scènes de clavardage.
- Une seule pile docker à la fois sous le verrou de l'appli, et `docker compose down` à la fin.
- Les processus lourds passent avec `nice -n 15 ionice -c3`.
