# Style tutorial-repo (tutoriel d'un dépôt ou produit, 16:9)

Tutoriel de PC pour de vraies personnes. On voit le produit s'installer, s'utiliser et s'adapter à une autre entreprise en le demandant à Claude Code. Tout se passe sur un vrai Mac en plein écran et suit la voix de Dayanne phrase par phrase.

**Exemples approuvés :**
- `proyectos/tutorial-crm/` (v3 : `salida/tutorial_crm.mp4` et `guion.md`, avec ce qu'on voit à chaque bloc de voix).
- Les 4 tutoriels de Whop : `proyectos/producto-*/salida/*_tutorial.mp4`. Le brief complet est dans `proyectos/BRIEF_TUTORIALES_PRODUCTOS.md`.

Les premières versions de CRM et ARM ont été rejetées : « c'est vraiment, vraiment pas bon ».

## Arc
1. **GitHub :** Safari avec le vrai dépôt. Il s'ouvre sur le README, jamais sur la racine (on y voit la ligne du commit, le ✕ de CI et « il y a X minutes »). Défilement lent, Code et copier l'URL. Pas d'accroche, d'image floue ni de méga zooms avant GitHub.
2. **Terminal :** `git clone`, `cd`, `code .` et VS Code avec le dépôt.
3. **Claude Code dans le terminal de VS Code :** la demande telle que la voix la dit. Il lit le README, installe avec les vraies commandes, résout une erreur réaliste et termine avec les URLs. On ne montre jamais de secrets.
4. **Le panneau démo :** les écrans que la voix nomme, dans cet ordre, avec de vraies captures.
5. **L'adaptation, faite pour vrai,** qui est le cœur de la vidéo :
   - Elle se fait sur une copie locale et change vraiment le produit : nom, logo, palette, typographie, modules renommés ou cachés, catalogue avec des prix québécois crédibles, et ton et règles de l'IA.
   - Ça ne suffit pas de changer le nom et une couleur.
   - La nouvelle marque doit avoir l'air professionnelle, au moins aussi soignée que l'originale.
6. **La preuve :** le simulateur répond avec les vraies données adaptées.
7. **Conclusion :** la dernière phrase de la voix sur le produit adapté. Jamais la phrase « Parce que l'avenir des entreprises, ce n'est pas d'avoir plus d'outils… ».

## Règles visuelles
- **Écran :** 1920×1080, vrai Mac en plein écran, avec curseur et clics.
- **Zooms :** doux et modérés, avec du contexte. On ne cadre pas de petits bouts ni ne coupe le menu ou un titre à moitié.
- **Sans le style de l'AI Challenge :** pas de fond crème, de cartes, de pastilles ni de panneaux, rien qui ressemble à un format cellulaire.
- **Rythme :** lent, pour qu'on comprenne ce qui se passe, sans pauses figées de plus de 3 s. Chaque changement tombe sur le mot qui le dit.
- **Leçons payées :**
  - l'iPhone ne cache pas le menu;
  - le curseur clique sur la ligne que le dialogue montre ensuite;
  - le CI en rouge s'ignore et ne se mentionne pas.

## Audio et livraison
- **Voix :** la vraie voix de Dayanne, intacte et continue.
- **Mix :** −14 LUFS, AAC à 192k.
- **Vidéo :** H.264 niveau 4.0 BT.709 avec `render.js --workers 1`.
- **Fichiers :** `salida/<p>_tutorial.mp4`, plus `tutorial_hoja_1fps.jpg` et `guion.md` avec les temps, la voix et ce qu'on voit.
