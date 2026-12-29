# Do Engineers Actually Need to Understand AI Code?

[Voir la vidéo](https://www.youtube.com/watch?v=UqXg5l-8VZY) · 9 takeaways

## Ignorer les fondamentaux peut passer 2 ou 3 ans, pas forcément après

*0:32 · Demetri Spanos · opinion · IA*

À court terme, les modèles progressent tant et les profils « AI natives » sont si recherchés qu'on peut se passer de la compréhension bas niveau. Au-delà, c'est spéculatif : risque de ne plus savoir évaluer les réponses de l'IA sur des tâches dépassant le niveau junior.

> I think you could at least in the very short term like the next two or three years you could just ignore all that stuff and it would probably work

## Les décisions senior ont des conséquences longues et difficiles à mesurer

*1:39 · Demetri Spanos · critère · Promotion et niveaux*

Une tâche junior (une fonctionnalité, des bugs) a un succès clair. Plus senior, on choisit des systèmes à adopter dont l'effet est dur à isoler (réécrire en Rust : gain dû au langage, à la réécriture, à la charge ?). Là, l'intuition compte.

> the systems that you choose to to integrate or adopt those systems have long-term consequences that are harder harder to measure.

## Comprendre au moins un niveau sous celui où l'on travaille

*2:12 · Demetri Spanos · conseil · Technique et métier*

L'intuition sur un système vient de là. En Python : savoir ce que fait l'interpréteur, ses structures natives, la mémoire d'un dict face à une liste.

> that's coming from you having an understanding that's at least one level below wherever you're working.

## Lire ou non le code généré dépend de la personnalité et du travail

*4:58 · Demetri Spanos · opinion · IA*

L'invité lit le code : en calcul mathématique ou internes d'IA, un signe moins ou un entier au lieu d'un flottant ne se voit pas dans les sorties. D'autres gens brillants génèrent et testent avec une suite de tests. Chez ses clients, c'est plus un choix personnel que de management.

> those are all things that are very subtle and you have to read the code to verify the correctness

## Test du tableau blanc : savoir dessiner son système

*5:32 · Steve Huynh · critère · IA*

Question posée à l'invité, attribuée à Mitchell Hashimoto : comprendre assez son système pour le dessiner au tableau, avec le rôle et les interactions de chaque composant. L'invité juge cela très raisonnable.

> you should understand how your system works such that you could actually whiteboard the system out and talk about what each one of the components do

## Garder des leviers de contrôle sur le projet

*6:37 · Demetri Spanos · méthode · Technique et métier*

Mauvais cas : 100 000 lignes générées, aucune idée des sous-systèmes, du schéma ou des services. Bon cas : savoir que la latence vient de trois composants et comment agir, où placer un changement. Se demander quels boutons et curseurs on a dans son modèle mental.

> What knobs do you have?

## Faire en sorte que le directeur préfère passer par vous plutôt que par l'IA

*9:53 · Demetri Spanos · conseil · IA*

La valeur est la compréhension qui permet d'agir mieux que celui qui tape « améliore la latence P95 » dans un LLM. Sans tomber dans la rétention d'information pour se protéger. L'invité voit cela valable au moins 5 ans.

> make sure that someone at the director level still prefers to route that through you rather than routing it directly to the AI.

## Lire le code et connaître l'architecture pour garder l'avantage

*11:00 · Demetri Spanos · conseil · IA*

Pouvoir dire au directeur qu'on a lu le code, qu'on comprend l'architecture et où diriger le LLM. Mais le jugement informel de l'IA s'améliore, et on ne sait pas de combien.

> the director wouldn't know to do that.

## On délègue aux humains de confiance qui proposent des options

*12:07 · Demetri Spanos · critère · Promotion et niveaux*

Un senior dit par exemple : « il faut améliorer le P95 » et attend cinq pistes d'un plus junior, pour arbitrer l'impact business (coût cloud compris). Rester utile à ceux qui veulent déléguer.

> try to make sure that you remain useful to the people who would like to delegate to you

