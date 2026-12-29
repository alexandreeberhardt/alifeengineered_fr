# Shipping Faster Without Working Harder (Here’s How)

[Voir la vidéo](https://www.youtube.com/watch?v=gZv6QSUZNQg) · 11 takeaways

## Les meilleurs ingénieurs cherchent à être bloqués le plus tôt possible

*0:00 · Steve Huynh · opinion · Productivité*

La plupart du temps d'un projet, on attend : accès, approbations, réponses, ou on découvre trop tard que le besoin n'était pas clair. Les « 10x » que Steve a vus chez Amazon n'ont pas forcément travaillé plus d'heures ; ils suppriment presque toute cette attente en se cognant tôt aux obstacles.

> They try to get blocked as quickly as possible.

## Tester la connexion dès le premier jour au lieu d'organiser des réunions

*1:38 · Steve Huynh · exemple · Productivité*

Pour accéder à la base d'une autre équipe, le réflexe est une réunion avec la sécurité, des jours d'attente et des actions à faire, sans savoir si ça marche. Mieux : dès le jour 1, un script qui tente la connexion sur le port 443. S'il réussit, on évite les réunions ; s'il échoue, on a le journal d'erreur et un moyen de vérifier l'accès. Lui-même a perdu deux semaines sur un pare-feu non mis à jour puis un mauvais schéma.

## La preuve d'échec : pas de « bloqué » sans message d'erreur

*2:12 · Steve Huynh · méthode · Productivité*

Un blocage théorique est anticipé ; un vrai blocage est quand le système vous empêche physiquement d'avancer. Avant de vous déclarer bloqué, essayez de vous connecter et capturez l'écran d'accès refusé. Pour une décision, écrivez que vous allez procéder sauf objection motivée maintenant.

> Never declare yourself blocked until you've triggered an error message.

## Coder contre une API qui n'existe pas encore

*3:50 · Steve Huynh · exemple · Technique et métier*

Au lieu d'attendre le document de conception de l'autre équipe, il a écrit le client en définissant le contrat voulu et l'a exécuté. L'API livrée différait un peu, petits ajustements, mais son code a révélé des problèmes le jour même de la mise en ligne. Environ deux semaines gagnées.

> I wrote the client code assuming the API already existed. I defined the contract that I wanted and I tried to run it.

## Attendre la certitude est la forme de recherche la plus chère

*4:24 · Steve Huynh · conseil · Productivité*

Les messages d'erreur sont gratuits, la spéculation coûte des semaines. Si les exigences risquent de changer, construisez ce que vous comprenez maintenant pour forcer la conversation : au pire vous apprenez quelque chose, au mieux c'est déjà fait.

> Waiting for certainty is the most expensive form of research. Error messages are free.

## Escalader a révélé qu'il manquait juste un câble

*5:30 · Steve Huynh · anecdote · Manager et politique interne*

Son ticket d'installation d'un rack de serveurs dormait ; rappels, puis message au manager du groupe, sans réponse. Un collègue est allé voir le technicien au data center : il n'avait pas le bon câble et son manager était en vacances. Ils ont acheté le câble sur Amazon ; avec des messages polis, le ticket aurait attendu des semaines.

> My escalation wasn't rude. It was the only way to discover the actual problem

## Escalade progressive quand la date de livraison est menacée

*6:05 · Steve Huynh · méthode · Manager et politique interne*

Avec une preuve de blocage, on ne demande pas une faveur, on signale un dysfonctionnement. Ouvrir un ticket ou écrire au chef de projet avec l'erreur précise, transférer à son manager sans réponse, puis au niveau supérieur. Continuer jusqu'à ce qu'un dirigeant dise que rater l'échéance est acceptable, et l'obtenir par écrit pour se couvrir.

> Don't stop until someone in leadership tells you that missing the deadline is okay.

## Attaquer d'abord la partie qu'on comprend le moins

*6:38 · Steve Huynh · conseil · Productivité*

On repousse l'inconnu et on travaille sur ce qu'on maîtrise, alors que plus tard est le moment le plus cher pour apprendre : la confusion du jour 1 laisse du temps, celle du jour 90 coûte l'échéance, les nuits et les week-ends.

> Day one confusion gives you the most time to figure it out. Day 90 confusion costs you the deadline

## Le research spike : du code jetable pour comprendre

*7:43 · Steve Huynh · méthode · Technique et métier*

Pour une facturation récurrente avec un fournisseur mal documenté, il n'a écrit aucun code de production pendant deux semaines, seulement un prototype jetable pour faire passer un paiement test en sandbox. Il l'a supprimé puis a écrit l'intégration avec tests en 4 heures. Le critère : si vous ne pouvez pas l'expliquer à un junior, vous n'êtes pas prêt à écrire du code de production.

> The goal is to write trash code that proves that you understand how the system works.

## Le burnout vient de la friction et du sprint final, pas de la vitesse

*8:49 · Steve Huynh · opinion · Mental et équilibre*

Le plus épuisant est la friction : changements de contexte, attente, réunions. Le lent se laisse bloquer puis sprinte vers l'échéance ; le rapide est comme un marathonien d'élite qui a supprimé le gaspillage et tient une allure soutenable. C'est le même travail déplacé plus tôt, quand il coûte moins cher et stresse moins.

> They've allowed themselves to be blocked until they can't wait any longer. Then they exhaust themselves sprinting

## Passer d'attendre à provoquer donne une réputation de « bias for action »

*9:55 · Steve Huynh · critère · Promotion et niveaux*

Avancer le travail vous fait livrer plus et vous donne la réputation d'agir. Recevoir plus de travail que vos pairs signifie que vous opérez à un niveau supérieur, tenable si le rythme est durable. Il rappelle que tout cela ne sert à rien si votre travail n'est pas visible.

> If you get assigned more work than your peers, then guess what? You're operating at a higher level than your peers.

