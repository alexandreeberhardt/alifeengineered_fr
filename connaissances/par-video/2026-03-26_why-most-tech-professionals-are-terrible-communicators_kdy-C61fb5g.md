# Why Most Tech Professionals Are Terrible Communicators

[Voir la vidéo](https://www.youtube.com/watch?v=kdy-C61fb5g) · 9 takeaways

## Une carrière bloquée vient souvent de la façon de communiquer, pas de la technique

*0:00 · Steve Huynh · opinion · Communication*

On construit vers sa conclusion au lieu de commencer par elle, et on donne tout ce qu'on sait quand deux phrases suffisaient. Steve, près de 20 ans chez Amazon puis principal engineer, dit avoir coaché des milliers d'ingénieurs sur ce problème. La première technique, s'il ne faut en retenir qu'une : dire son point d'abord.

> You're building up to your point when you should be leading with it, and you're giving people everything you know when all they needed was two sentences.

## BLUF : mettre la conclusion en premier (bottom line up front)

*0:33 · Steve Huynh · méthode · Communication*

Imaginer une pyramide avec le point en haut et tout le reste en soutien. Avant d'expliquer, se demander quel est son point et le dire en premier ; les détails viennent si on les demande. Signal qu'on est parti du bas : après 3 minutes, on dit « en gros, ce que je veux dire, c'est… ». S'entraîner sans enjeu : mettre la demande ou la conclusion en première phrase du prochain e-mail.

> Instead, use a simple framework called BLUF, bottom line up front.

## Répondre à un VP qui demande pourquoi les livraisons ralentissent

*2:12 · Steve Huynh · exemple · Communication*

Mauvais : raconter chronologiquement les raccourcis accumulés et le module d'authentification ; le VP repose la question. Bon : « La livraison a ralenti à cause de la dette technique, surtout dans l'authentification. Il nous faut environ 6 semaines de nettoyage pour retrouver la vélocité ; je propose de suspendre un chantier le trimestre prochain. » Le VP objecte, et les détails (prototype, six services dépendants, SSO et MFA demandés) passent alors à sa demande. L'ordre chronologique paraît naturel parce qu'on l'a vécu, mais l'auditoire veut la réponse.

> Feature delivery has slowed down because we've accumulated too much technical debt, especially in the authentication module.

## Contexte juste à temps : donner seulement ce qu'il faut pour la situation

*5:33 · Steve Huynh · méthode · Communication*

On sur-explique parce qu'omettre les nuances et cas limites semble bâclé. Mais une explication complète et une explication utile ne sont presque jamais la même chose : l'interlocuteur veut décider ou passer à l'étape suivante, pas atteindre votre niveau. Trouver ce qu'il veut faire et lui donner exactement assez.

> But a complete explanation and a useful explanation are almost never the same thing.

## Expliquer la dette technique à un product manager

*6:38 · Steve Huynh · exemple · Communication*

Mauvais : taxonomie (dette délibérée, accidentelle, bit rot) appliquée à trois systèmes. Bon (suite à 7:11) : « nous avons pris des raccourcis pour livrer vite et ils nous ralentissent ; le pire est l'authentification, censée être temporaire, dont six services dépendent ; SSO et MFA, attendus par les clients, sont devenus des projets de plusieurs mois ». La première version montre ce qu'on comprend, la seconde donne ce dont le PM a besoin.

> Your PM needs to know how to talk about this in a planning meeting. They did not need a taxonomy of debt types.

## Écrire ce que la personne doit faire avec l'information et filtrer avec

*7:44 · Steve Huynh · méthode · Communication*

Compléter, au besoin par écrit : « ce que cette personne doit faire avec cette information est ___ ». Tout contexte qui ne sert pas ce besoin est retiré ; on pourra l'ajouter si on le demande. L'objectif est de réduire l'écart entre ce qu'on dit et ce que l'autre comprend.

> What does this person need to do with this information? Literally write it down if you have to.

## Le zoom avant : aller en profondeur une couche à la fois

*8:18 · Steve Huynh · méthode · Communication*

Partir de ce que l'autre sait déjà, descendre d'une couche, la découper en deux ou trois catégories, choisir celle qui compte, creuser seulement celle-là et recommencer jusqu'à ce qu'il puisse passer à l'étape suivante. En pratique, trois ou quatre phrases. Contrairement à l'explication de bas en haut, on ne cherche pas à bâtir le tableau complet, et cela ne revient pas à simplifier à outrance.

> You take someone from what they already know to what they need to know one layer at a time without losing anything important.

## Expliquer un tenseur à un ingénieur front-end en trois zooms

*9:26 · Steve Huynh · exemple · Communication*

La définition mathématique (produit tensoriel de vecteurs et covecteurs) est juste mais inutile pour lire la documentation PyTorch la semaine suivante. Partir du vecteur (liste de nombres), puis la matrice (lignes et colonnes), puis le cube et au-delà : un tenseur est un tableau à plusieurs dimensions. La précision formelle viendra plus tard si nécessaire ; la compréhension passe d'abord.

> They can code. They know data structures. They know what a vector is, but they do not have a math PhD.

## Briefer un nouveau manager sur la baisse de vélocité

*11:04 · Steve Huynh · exemple · Communication*

Zoom 1 : la vélocité a baissé à cause de la dette technique. Zoom 2 : la dette est dans trois systèmes et l'authentification fait le plus mal. Zoom 3 : prototype d'il y a trois ans dont six services dépendent, donc tout changement demande de coordonner les six et une fonctionnalité d'une semaine en prend trois. Il peut alors décider.

> You started where they were, not where the problem started.

