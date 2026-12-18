# Bruitages pour vidéo verticale

## Source et limites

- Utilise ce skill pour ponctuer une vidéo verticale explicative sans visage, avec voix off et sous-titres, par des bruitages rares et synchronisés aux images.

- Inspire-toi de la structure de la vidéo TikTok de Al-Minhaj du 14 décembre 2026 environ, https://www.tiktok.com/@alminhajapp/video/7719152237615877409, sans recopier son contenu religieux, son texte ni ses sons.

- Distingue toujours les faits vérifiés des règles d'application déduites. Dans la vidéo source, la voix française quasi continue, les deux citations récitées et l'absence de musique structurante ont été vérifiées, mais les bruitages ponctuels éventuels n'ont pas pu être identifiés de façon fiable depuis le navigateur.

- Présente donc ce skill comme une méthode de ponctuation sonore déduite de cette structure, jamais comme la copie exacte des bruitages de la vidéo source.

## Principe directeur

- Traite la voix comme l'instrument principal et les bruitages comme une ponctuation.

- Place un seul bruitage à la fois, dans la micro-pause juste avant ou juste après le mot important, jamais sur le mot clé lui-même.

- Garde le même son pour la même fonction pendant toute la vidéo, afin de créer une identité sonore reconnaissable.

- Vise environ 12 à 18 bruitages pour 90 secondes, soit un toutes les 5 à 7 secondes, concentrés sur les transitions et les révélations.

- Laisse les scènes d'explication pure sans effet, pour que chaque son garde sa valeur de signal.

- Règle les bruitages nettement sous la voix, environ 15 à 20 décibels plus bas, et vérifie qu'aucune consonne n'est masquée.

## Palette de sons

- Utilise un pop sec pour l'ouverture et pour la signature de fin, en écho, afin de boucler proprement sur l'accroche.

- Utilise un whoosh court de 0,2 à 0,4 seconde pour chaque changement de scène, toujours le même, calé sur le changement d'image.

- Utilise un tick ou un clic bref pour chaque élément qui apparaît, carte, numéro ou pictogramme, un son par élément.

- Utilise le même tick après chaque chiffre important prononcé, et trois ticks identiques pour une énumération en trois temps.

- Réserve un impact grave très bref aux moments de gravité ou de révélation, une à deux fois maximum par vidéo, suivi d'une micro-pause.

- Coupe tout bruitage pendant une citation, une source affichée ou une preuve, et laisse ce moment respirer en silence.

- Réserve un pop aigu ou un petit ding au seul moment d'humour ou de chiffre décalé, une fois, sans enchaîner.

- Préfère des sons secs et graphiques comme le clic, le tick, le pop, le tampon et le crayon quand l'image est en noir et blanc.

## Placement dans une vidéo de 9 scènes

- Ouvre la première scène par le pop d'ouverture, puis laisse l'accroche parlée sans autre effet.

- Marque chaque transition de scène par le whoosh, placé légèrement avant le début de la phrase suivante.

- Place les ticks de chiffres dans la scène des données, juste après les nombres prononcés.

- Place l'impact grave au pivot de la vidéo, là où le propos change de regard ou révèle son enjeu.

- Laisse la scène de conclusion presque nue, avec seulement le pop de signature à la toute fin.

- Termine par une fin nette, sans fondu sonore long, pour favoriser la lecture en boucle.

## Fabrication et mixage

- Fabrique les bruitages par synthèse ou prends des sons libres de droits, et ne réutilise jamais l'audio d'une vidéo source sans autorisation.

- Génère chaque son en mono ou en stéréo centré, avec une attaque nette et une extinction rapide, puis assemble-les sur une piste séparée aux temps des scènes.

- Mélange la piste de bruitages sous la voix avec un limiteur, puis écoute ou mesure le résultat pour vérifier que la voix reste devant.

- Vérifie la durée finale, les temps des transitions et l'absence de saturation avant de livrer la vidéo.

## À éviter

- Évite toute musique qui concurrence la voix quand le format repose sur la parole continue.

- Évite les risers de plus d'une seconde, les empilements de whoosh, pop et impact, et un bruitage sur chaque sous-titre.

- Évite de changer de son pour une même fonction, de couvrir les mots clés et de finir par un effet qui empêche la boucle.

- Évite de présenter une règle déduite comme un bruitage réellement entendu dans la vidéo source.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [TikTok](https://www.tiktok.com/@alminhajapp/video/7719152237615877409) for the source video. Carry the exact link into `browser.browse` and verify the spoken structure and visuals there before reusing any detail.

## Alternatives for better results

- Propose une version sans aucun bruitage quand l'utilisateur veut comparer et choisir à l'oreille.

- Propose de réduire la palette à trois sons, pop, whoosh et tick, quand la vidéo dépasse 90 secondes ou quand la voix est déjà très rythmée.
