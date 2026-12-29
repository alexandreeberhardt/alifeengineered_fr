# Two Pieces of Code That Nearly Got Me Fired From Amazon (Principal Engineer)

[Voir la vidéo](https://www.youtube.com/watch?v=IwFYaDuiqsk) · 5 takeaways

## Chez Amazon, cinq niveaux de sévérité et un post-mortem (COE) pour les incidents

*1:04 · Steve Huynh · méthode · Culture d'entreprise*

SEV5 est le moins grave, SEV4 bloque une personne, SEV3 une équipe, SEV2 exige qu'un astreinte réponde en 15 minutes, SEV1 touche l'entreprise avec conférence générale. Les SEV1 demandent un « correction of error » (COE), mécanisme précieux mais très inconfortable quand on est la cause.

> Coes are a great mechanism but they're they're very uncomfortable to deal with when it's clear that you're the root cause

## Histoire d'échec 1 : un préfixe « # » non échappé a supprimé presque tous les fichiers vidéo

*5:36 · Steve Huynh · anecdote · Entretien comportemental*

Dans l'équipe d'ingestion d'Unbox (précurseur de Prime Video), son code devinait qu'un transfert était fini quand la taille ne bougeait plus, ignorant que le logiciel partenaire préfixait les fichiers temporaires par « # ». La suppression des anciens morceaux S3 avec ce préfixe non échappé est devenue « tout supprimer ». Il a arrêté le code, S3 (interne à Amazon) a restauré en quelques jours, au lieu d'au moins un an de redemandes aux studios ; il a corrigé le filtrage et l'échappement, et gardé son poste.

> because I didn't properly escape the character the prefix I provided was Slash which meant that I was deleting everything in the source video bucket

## Histoire d'échec 2 : une commande de plus d'un milliard d'articles a bloqué toutes les commandes US d'Amazon

*9:31 · Steve Huynh · anecdote · Entretien comportemental*

Faute d'environnement de test, un bug bash passait de vraies commandes en production puis les annulait. Une quantité énorme saisie par quelqu'un de l'équipe a atteint le service de calcul des taxes, qui bouclait sur chaque article, épuisait la mémoire, plantait, et reprenait la même commande (« poison pill ») après chaque redémarrage.

> this one would prove particularly problematic because it halted all of Amazon's orders in the

## Une commande empoisonnée aurait pu être arrêtée à cinq endroits

*11:12 · Steve Huynh · méthode · Technique et métier*

Validation des entrées (front et back) et limites de quantité ; file de lettres mortes pour les messages qui échouent trop ; limites mémoire et circuit breakers avec redémarrage automatique ; véritable environnement de test ; isolation du service (partitionner la flotte pour que la moitié des commandes passe, ce qui permet aussi de retrouver la fautive par dichotomie). Chaque équipe a pris sa part sans accuser.

> we identified at least five different places where this could have been prevented

## Les gros incidents viennent de plusieurs failles alignées ; la vraie faute est de ne pas apprendre

*12:50 · Steve Huynh · opinion · Technique et métier*

Ils ont rarement une seule personne ou erreur pour cause : c'est le modèle des trous du gruyère. Dans un système complexe les erreurs sont inévitables, et chaque incident est une occasion de rendre systèmes, processus et équipes plus robustes, ce que permet la culture sans blâme d'Amazon.

> they're usually the result of multiple small gaps in the system lining up perfectly

