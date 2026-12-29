# Journal de vérification

## 2026-12-24 — Points de contrôle 1 (contrat), 2 (plan), 3 (consignes aux sous-agents)

Verdict : écarts mineurs (contrat conforme ; sonnet et effort medium vérifiés dans les métadonnées des agents lancés ; lots = 127 vidéos + 172 shorts).

| N° | Ce que l'utilisateur a dit | Ce que fait le travail, et où | Gravité | Correction |
|---|---|---|---|---|
| 1 | « récupérer les takeway de façon détaillée » | `_travail/consigne.md`, « Quantité » : « interview longue 20 à 45 » plafonne les longues vidéos. Constaté : 23 à 41 takeaways pour 11 000 à 16 000 mots (1 pour 300 à 650 mots), contre 1 pour 170 à 260 sur les vidéos courtes. 32 vidéos de plus de 8 000 mots portent 63 % du texte des vidéos longues. | à corriger | Repère proportionnel sans plafond (environ 1 takeaway par 250 mots) et seconde passe sur les vidéos sous ce seuil. |
| 2 | « Inclure et dédoublonner » + « Garder, avec le nom » | `verification/plan.md`, étape 4 : la fusion garde les sources, mais rien ne dit qu'elle garde les noms (`qui`) ni les détails propres à chaque version. | détail | La fiche fusionnée garde tous les détails distincts et le nom attaché à chaque source. |

Décisions prises sans l'utilisateur
- 19 sujets fixes, un seul par takeaway (contrat, section 4).
- Publicités et appels à s'abonner ignorés ; le skill n'est pas créé (contrat, section 4).
- Consignes de lancement des shorts : « Beaucoup de shorts sont des extraits d'interviews » (hypothèse non vérifiée, effet limité à l'attribution).

Ce que l'utilisateur dirait en lisant
« C'est bien ce que j'ai demandé, mais les grandes interviews ne doivent pas être moins détaillées que les petites vidéos. »

## 2026-12-24 — Points de contrôle 4 (résultats de l'extraction) et 3 (consigne de tri)

Verdict : écarts mineurs sur l'ensemble, mais un bloquant localisé (noms faux dans une vidéo). Le volume et le détail répondent à la demande (écart n° 1 précédent réglé : 1 takeaway pour 271 à 281 mots au-dessus de 8 000 mots). Échantillon fidèle aux textes. v14 non examiné.

| N° | Ce que l'utilisateur a dit | Ce que fait le travail, et où | Gravité | Correction |
|---|---|---|---|---|
| 1 | « Garder, avec le nom » | `jsonl/efC1_kSIGhA.jsonl` : 17 takeaways sur 41 attribués à « Philip Su », absent de la transcription. Ce sont les récits de l'invité Christophe Bisciglia (3:21, 5:04, 9:31...). | bloquant | Remplacer par « Christophe Bisciglia », relancer `prepare.py`. |
| 2 | « Garder, avec le nom » | Mêmes personnes sous deux noms : « Philip » (33) et « Philip Su » (56) ; « Dimitri » (44, rMi8, uInD, y9as) et « Demetri Spanos » (41, probable, à confirmer). | à corriger | Unifier avant le tri (la consigne de tri compare les noms). |
| 3 | « Inclure et dédoublonner » ; « doublons fusionnés au tri par sujet en gardant les liens vers toutes les sources » (réponse rapportée au contrat) | `consigne-tri.md` + `prepare.py` : un agent par sujet ne voit que son sujet. Un short classé ailleurs que sa source n'est jamais fusionné (ex. « Un logiciel bien moins cher fera naître des formats inédits », entreprendre-et-contenu, et « Comme YouTube, l'IA créera des formats qu'on n'imagine pas », ia). Sur 184 takeaways de shorts proches d'un passage source, 33 ont un autre sujet que leurs voisins (majorant). | à corriger | Avant le tri, avec `shorts_origine.json`, placer le takeaway du short dans le même fichier que son jumeau, ou faire une passe de fusion entre sujets. |
| 4 | « cas douteux marqués » (contrat, réponses) | `prepare.py` : les noms déduits pour 107 takeaways de shorts (clé `deduit`, déduction par proximité de 45 s) n'apparaissent comme déduits ni dans `tri/*.txt` ni dans le plan. | détail | Le signaler dans les fiches (« nom déduit de la vidéo source »). |

Décisions prises sans l'utilisateur
- Noms d'intervenants de shorts déduits de la vidéo d'origine (`prepare.py`).
- Seuil de doublon short/vidéo : 25 % de suites de 6 mots communes (`croise.py`).

Ce que l'utilisateur dirait en lisant
« Très bien pour le détail, mais je ne veux pas qu'on mette les paroles d'un invité sous le nom d'un autre. »
