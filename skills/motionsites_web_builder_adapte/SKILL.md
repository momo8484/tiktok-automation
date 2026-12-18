# Pages web cinématographiques, méthode adaptée de MotionSites

## Source et licence

- Utilise ce skill quand l'utilisateur veut une page d'accueil, une landing page ou un portfolio au niveau visuel d'un site primé, plutôt qu'une mise en page générique.

- Ce skill est une adaptation originale de la méthode du dépôt public Motionsites-AI/claude-skill, https://github.com/Motionsites-AI/claude-skill, dont les instructions sont sous licence MIT avec attribution à MotionSites.

- Ne redistribue jamais leurs exemples, leurs prompts de designs ni leur bibliothèque de médias, qui restent leur propriété et ne peuvent servir qu'à construire des sites.

- Va chercher le détail dans le dépôt source au moment de l'usage, et cite MotionSites quand tu réutilises une de leurs recettes sous licence MIT.

## Principe directeur

- Pars d'un design réel et fini qui correspond au brief, plutôt que d'une idée vague, puis rends-le propre au projet avec ses textes, ses couleurs et ses médias.

- Choisis une seule direction visuelle forte par page, avec un héros plein écran, un média réel et une typographie qui porte l'émotion.

- Évite les mises en page moyennes et reconnaissables des sites générés par intelligence artificielle, grilles uniformes, dégradés par défaut et cartes identiques partout.

## Méthode de construction

- Qualifie le brief en une phrase, produit, public, émotion et action attendue, avant de choisir le design de référence.

- Sélectionne le design de référence le plus proche parmi ceux du dépôt source, en lisant sa description courte, puis adapte sa structure sans copier ses textes ni ses marques.

- Choisis les médias avant le code, vidéo de fond en boucle, images détourées ou photographies, en les regardant réellement plutôt qu'en devinant depuis leurs noms.

- Construis dans le projet existant de l'utilisateur quand il y en a un, React, Next ou Vite, ou en un seul fichier HTML autonome sinon.

- Applique des règles de goût chiffrées, échelle typographique, crénage, espacements, palette limitée et durées d'animation courtes et cohérentes.

- Utilise une ou deux recettes techniques fortes par page, boucle vidéo sans couture, verre liquide, titre qui se révèle mot à mot, vidéo pilotée par le défilement, carrousel en profondeur ou vraie 3D, sans empiler tous les effets.

- Garde le texte court, concret et orienté bénéfice, avec un seul appel à l'action principal par écran.

## Contrôle visuel obligatoire

- Fais une capture d'écran de la page construite, en bureau et en mobile, et regarde-la réellement avant de livrer.

- Corrige en une seule ronde ce qui ne va pas, débordements, contrastes, alignements, médias flous ou texte illisible sur la vidéo.

- Vérifie que la page reste lisible sans les animations et que les médias lourds ne bloquent pas le premier affichage.

- Livre avec le lien ou le fichier, une capture et la liste courte des choix de design faits.

## Mode prompt

- Produis un prompt de construction au lieu du code quand l'utilisateur veut travailler dans un autre outil, en gardant la direction visuelle, les médias, la typographie et les animations décrits précisément.

- Adapte le prompt à l'outil visé et signale ce que cet outil ne saura pas reproduire fidèlement.

## Garde-fous

- Ne promets pas un prix ou une récompense de design, et présente le résultat comme une direction haut de gamme à valider par l'utilisateur.

- Vérifie les droits des médias utilisés et remplace tout média de démonstration par les médias du projet avant une mise en ligne commerciale.

- Signale quand la version gratuite du dépôt source ne suffit pas et qu'une bibliothèque payante ou un connecteur externe serait nécessaire, sans pousser à l'achat.

- Garde la performance et l'accessibilité, contrastes suffisants, texte alternatif et respect de la réduction des animations.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [GitHub](https://github.com/Motionsites-AI/claude-skill) for the source repository, its sixteen reference designs, media shelf and technique recipes. Carry the exact link into `browser.browse` and verify the current contents and licence there before reusing any part.

## Alternatives for better results

- Propose une page de démonstration pour le projet vidéo de l'utilisateur quand il veut tester le style sans engagement, par exemple une page de présentation de sa chaîne TikTok.

- Propose de ne garder que les recettes d'animation quand l'utilisateur veut appliquer ce goût visuel à ses vidéos verticales plutôt qu'à un site.
