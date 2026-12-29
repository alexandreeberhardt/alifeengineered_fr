# A Life Engineered : transcriptions et base de connaissances

Notes tirées de la chaîne YouTube [A Life Engineered](https://www.youtube.com/@ALifeEngineered) de Steve Huynh, ancien Principal Engineer chez Amazon. Dépôt personnel et non officiel, sans lien avec lui.

Version anglaise : [alifeengineered](https://github.com/alexandreeberhardt/alifeengineered).

Il contient les transcriptions de 299 vidéos et 2810 takeaways en français qui en sont tirés, triés en 19 sujets (promotion, entretiens, négociation, IA, etc.). La base est faite pour qu'un assistant y pioche de quoi conseiller sur une carrière ou faire passer un entretien simulé. L'assistant n'est pas dans ce dépôt.

## Contenu

| Chemin | Contenu |
|---|---|
| [index.md](index.md) | Les 329 vidéos trouvées sur la chaîne, avec leur lien. 299 ont une transcription. |
| [transcriptions/](transcriptions/) | 127 vidéos et 172 shorts, du 2021-02-13 au 2026-12-21. Sous-titres automatiques de YouTube, horodatés. |
| [connaissances/index.md](connaissances/index.md) | Point d'entrée de la base : les 19 sujets et leurs sous-thèmes. |
| [connaissances/par-sujet/](connaissances/par-sujet/) | 2429 fiches rangées par sujet puis par sous-thème. Chaque fiche dit qui parle et renvoie à la seconde de la vidéo. |
| [connaissances/par-video/](connaissances/par-video/) | Les 2810 takeaways, vidéo par vidéo. |
| [connaissances/_travail/](connaissances/_travail/) | Scripts, consignes données aux agents et données intermédiaires. |
| [connaissances/verification/](connaissances/verification/) | Ce qui était demandé, et le journal des écarts relevés en cours de route. |

## Comment c'est fait

1. Des agents Claude Sonnet lisent chaque transcription et écrivent les takeaways : qui parle, le sujet, le type (conseil, méthode, critère, question, exemple, anecdote, opinion, chiffre), le détail en français et une citation en anglais. La consigne est dans [connaissances/_travail/consigne.md](connaissances/_travail/consigne.md).
2. [connaissances/_travail/verifie.py](connaissances/_travail/verifie.py) refuse toute citation qui ne se retrouve pas mot pour mot dans le paragraphe horodaté de la transcription. 2766 takeaways sur 2810 portent une citation.
3. Un agent par sujet ordonne les takeaways en sous-thèmes et fusionne les doublons, par exemple un short tiré d'une interview. [connaissances/_travail/verifie_tri.py](connaissances/_travail/verifie_tri.py) vérifie que chaque takeaway apparaît une seule fois. Les 2810 takeaways donnent 2429 fiches.
4. [connaissances/_travail/rendu.py](connaissances/_travail/rendu.py) génère les fichiers Markdown. Il se lance depuis `connaissances/_travail/`.

## Limites

- Les sous-titres automatiques contiennent des fautes et ne disent pas qui parle. L'intervenant est déduit par le modèle. 80 takeaways restent sans nom, et 108 noms de shorts viennent de la vidéo d'origine.
- Seules les citations sont vérifiées par script. Les résumés en français sont écrits par un modèle et seul un échantillon a été relu.
- Cette relecture a trouvé 17 takeaways d'une même vidéo attribués au mauvais invité. C'est corrigé, mais il peut en rester ailleurs.
- 30 vidéos n'ont pas de transcription : 28 sont réservées aux membres, 1 n'a pas de sous-titres, 1 est indisponible.
- Chaque takeaway est rangé dans un seul sujet, parmi 19 fixés à l'avance.

## Droits

Les vidéos et ce qui y est dit appartiennent à Steve Huynh et à ses invités. Pour demander un retrait, ouvrir une issue.
