# Plan
1. Extraction : 1 pilote + 17 lots de vidéos + 2 lots de shorts, un agent Sonnet medium par lot. Sortie `_travail/jsonl/<ID>.jsonl`.
1 bis. Seconde passe des agents sur leurs vidéos de plus de 8 000 mots, sans plafond (écart n° 1 du superviseur).
2. Contrôle par script : 299 vidéos présentes, citations exactes, horodatages, sujets valides. Relecture d'un échantillon.
3. Par vidéo : un script génère `par-video/<nom>.md`.
4. Par sujet : un script regroupe par sujet, puis des agents Sonnet medium ordonnent chaque sujet en sous-thèmes et repèrent les doublons. Un script fusionne : toutes les sources sont gardées, avec le nom de qui parle et les détails propres à chaque version ; aucun takeaway ne disparaît sans être rattaché à un autre.
5. `index.md` : sujets, nombre de takeaways, mode d'emploi court pour le skill.
