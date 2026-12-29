# I Found The HARDEST LeetCode Question (79% FAILURE RATE)

[Voir la vidéo](https://www.youtube.com/watch?v=0XUzt0D3xMw) · 11 takeaways

## Les ingénieurs en FAANG ont davantage travaillé les problèmes difficiles

*0:32 · Steve Huynh · chiffre · Entretien technique*

Steve cite une étude d'interviewing.io : ceux qui se concentraient sur les problèmes hard étaient bien plus souvent en FAANG que ceux qui avaient résolu des centaines de medium. C'est vrai même si les entreprises posent surtout des easy et des medium. L'étude croise plus de 100 000 entretiens techniques avec les profils LeetCode et LinkedIn de plus de 700 personnes.

> Engineers who focused on hard problems were much more likely to work at Fang companies than those who solved hundreds of medium ones

## Commencez : le volume compte, mais plafonne

*1:39 · Steve Huynh · conseil · Entretien technique*

Le nombre total de problèmes résolus compte, avec un plafond net : inutile de dépasser 500. L'important est de démarrer si vous êtes à zéro ; la médiane est déjà atteinte vers 300 problèmes.

> the total number of problems you solve matters but there's a clear ceiling so don't go over 500

## 135 problèmes hard sur 210 valent 690 problèmes surtout medium

*2:46 · Steve Huynh · chiffre · Entretien technique*

Exemple hypothétique tiré des données : Alex a résolu 690 problèmes dont 630 medium, Cara 210 dont 135 hard, et ils auraient à peu près la même performance en entretien. Les hard obligent à combiner plusieurs techniques (programmation dynamique avec fenêtre glissante, parcours d'arbre avec sommes préfixes), alors que les autres testent souvent une seule idée. La difficulté compte bien plus que le nombre.

> according to the data these two would likely perform exactly the same in their interviews

## Les concours de programmation ne sont utiles que si vous les aimez

*3:20 · Steve Huynh · conseil · Entretien technique*

Aucune corrélation n'a été trouvée entre la performance en concours et l'embauche dans les grandes entreprises. Le concours optimise la vitesse et la solution parfaite sous pression ; votre temps est mieux utilisé ailleurs pour préparer un entretien.

> there was no correlation between contest performance and getting jobs at top tech companies

## En entretien, la communication et la démarche comptent plus que la vitesse

*3:54 · Steve Huynh · critère · Entretien technique*

Un très bon entretien peut commencer par 15 minutes à réfléchir et discuter l'approche avant d'écrire la moindre ligne, ce qui serait un désastre en concours. La communication et la façon de résoudre le problème pèsent beaucoup plus que la vitesse brute de codage.

> in an interview communication and problem solving approaches matter much more than raw coding speed

## Choisir ses problèmes hard selon trois critères

*3:54 · Steve Huynh · méthode · Entretien technique*

Prendre des problèmes au taux de réussite correct (donc faisables), qui reviennent souvent en vrais entretiens, et qui admettent plusieurs approches pour les attaquer sous différents angles. Ceux qui reposent sur une astuce précise rapportent peu.

> have multiple valid solution approaches so you can tackle

## Le hard le plus accessible : Reverse Nodes in k-Group

*7:16 · Steve Huynh · exemple · Entretien technique*

Il s'agit d'inverser une liste chaînée par groupes de k. Qui sait inverser une liste simple (un easy classique) a fait 80 % du chemin ; il reste à n'inverser que k nœuds à la fois et à garder les liens entre groupes. Amazon, Meta et Google l'aiment parce qu'il teste l'adaptation d'une compétence de base à un cas un peu plus complexe, comme au quotidien.

> if you can reverse a simple link list a classic easy problem you're 80% of the way there

## Problème le plus rentable à préparer : Longest Increasing Path in a Matrix

*11:44 · Steve Huynh · exemple · Entretien technique*

On cherche le plus long chemin strictement croissant dans une grille. On pense d'abord DFS, puis on voit qu'il faut de la programmation dynamique, et que c'est un graphe déguisé (tri topologique possible). Il combine huit concepts, a 54 % de réussite et a été posé par Amazon, Meta et Google dans les 6 derniers mois.

> you need dynamic programming because you're solving the same sub problems repeatedly

## Liste courte de problèmes « couteaux suisses » à préparer

*12:18 · Steve Huynh · méthode · Entretien technique*

Après Longest Increasing Path : Trapping Rain Water (deux pointeurs, programmation dynamique, pile), The Skyline Problem (diviser pour régner, BIT, tas), Word Break II (de la programmation dynamique aux tries) et Smallest Range Covering Elements from K Lists (fenêtre glissante et tas). Chacun fait travailler plusieurs outils utiles en entretien.

## Le hard le plus redoutable réellement posé : partitionner un tableau pour minimiser la différence

*14:01 · Steve Huynh · exemple · Entretien technique*

Il faut couper un tableau de taille paire en deux moitiés égales dont les sommes diffèrent le moins possible ; la force brute est impraticable et il faut combiner recherche binaire, programmation dynamique et manipulation de bits. Taux de réussite de 21 %, posé par Google, Meta et Amazon. Suivent Regular Expression Matching, Reverse Pairs, Median of Two Sorted Arrays et Max Points on a Line.

## Comprendre en profondeur plutôt qu'enchaîner des centaines de problèmes

*17:17 · Steve Huynh · conseil · Entretien technique*

Il n'est pas nécessaire de résoudre tout LeetCode ; visez une compréhension profonde des problèmes plutôt que la course au nombre. Et rien de cela ne sert si vous n'obtenez pas de rappels ni d'entretiens.

> focus on understanding problems deeply rather than racing through hundreds of them

