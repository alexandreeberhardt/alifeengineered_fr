# A Month of Dev Work in 90 Minutes With Arjay McCandless

[Voir la vidéo](https://www.youtube.com/watch?v=hOYzvUQKq8s) · 62 takeaways

## Steve a arrêté de coder pour son entreprise et sa chaîne, puis s'est remis à niveau sur l'IA auprès de créateurs

*0:37 · Steve Huynh · anecdote · Choix de carrière*

Après près de 20 ans chez Amazon, il a quitté l'ingénierie pour développer son business et sa chaîne YouTube, un choix qu'il juge bon à l'époque. En octobre 2026, l'IA étant devenue indéniable, il a décidé de se faire enseigner l'état de l'art par des amis créateurs, plus jeunes que lui.

> when the student is ready, the teacher appears.

## Enchaîner architecture, déploiement, tests et CI/CD entièrement via l'agent

*2:17 · Arjay McCandless · méthode · IA*

Le plan de la session : créer et itérer les schémas d'architecture, puis faire écrire le CloudFormation via l'AWS CLI dans Claude Code, déployer une application serverless complète, la tester, mettre en place les tableaux de bord et la CI/CD dans GitHub.

> So we'll start by creating the architecture diagrams, iterating a little bit on exactly how we want everything to look.

## Avant de déployer, faire produire et valider un schéma d'architecture

*3:22 · Arjay McCandless · méthode · IA*

Première étape avec un agent comme Claude Code : lui dire ce qu'on construit (ici un clone de Medium, Conduit, sur AWS) et lui demander un schéma brouillon dans un outil comme Lucidchart. On relit, puis on donne un long retour (au besoin à la voix) pour corriger les choix, par exemple API Gateway, Lambda et DynamoDB plutôt que ALB, Fargate et Postgres. Le code vient après.

> The first thing I like to do before deploying any system is trying to get a complete visualization of what the design should look like.

## La première conception proposée par l'IA sert de base solide pour découvrir les composants

*4:28 · Arjay McCandless · opinion · IA*

Même imparfaite, elle donne un point de départ pour passer en revue des composants AWS qu'il fallait auparavant connaître d'avance. Stagiaire, Arjay ne savait pas concevoir une simple API CRUD.

> it gives you a really solid baseline for looking at all the components of an AWS system

## Un schéma fait d'icônes AWS reliées par des traits n'est pas une conception de système

*8:54 · Steve Huynh · critère · Entretien technique*

Steve raconte qu'un de ses agacements chez les SDE 1 et 2 était de recevoir comme « system design » des briques AWS assemblées comme des Lego. Ce qu'il attend, c'est la conception elle-même, pas un assemblage de services.

> like all these SD ones and twos coming in is like, here's my system design and it was just like a bunch of AWS icons with lines between them

## Confier la lecture d'un gros document à un sous-agent économise le contexte

*10:39 · Arjay McCandless · chiffre · IA*

Arjay salue les optimisations récentes : un sous-agent lit un document pour rapporter une seule réponse, au lieu de charger tout le document dans le contexte principal.

> using a sub agent to read a document to get one answer is actually very smart

## Donner à l'agent la taille d'équipe, la capacité de maintenance et le trafic attendu, sinon il sur-conçoit

*11:13 · Arjay McCandless · conseil · IA*

Sans main qui guide, le modèle propose une architecture démesurée (CloudFront, Elasticache, WAF, réplique de lecture, etc.). Indiquer au prompt initial la taille de l'équipe, sa capacité à maintenir et le nombre d'utilisateurs hebdomadaires attendus le calibre, surtout quand on connaît mal la stack.

> it can do if you don't have a guiding hand over it or you don't give it a rough estimate for how big your development team is

## Une à deux semaines de travail ramenées à quelques minutes

*12:19 · Steve Huynh · chiffre · IA*

Selon Steve, monter cette API serverless prenait avant l'IA une à deux semaines ; Arjay est d'accord pour une API de base avec endpoints et tables, et propose de le faire en cinq minutes.

## Beaucoup de « skills » ajoutés aux agents freinent désormais les modèles récents

*14:31 · Arjay McCandless · opinion · IA*

Pour les anciens modèles, des skills aidaient à maintenir la qualité du code et la réutilisabilité. Arjay juge qu'aujourd'hui ils gonflent le contexte sans rien apporter : le modèle sait écrire du bon code et pose de lui-même les questions sur les décisions importantes (par exemple l'infrastructure as code). Il fait de plus en plus confiance au modèle et à son environnement par défaut.

> think a lot of skills now will hold back your models.

## Concentrer sa revue sur les décisions critiques prises en amont plutôt que sur chaque ligne de code

*15:35 · Arjay McCandless · méthode · IA*

Ce qui compte est le produit final. Arjay relit l'architecture, la façon de tester et de déployer, faute de quoi on se retrouve avec trois VPC et 100 services inutiles. Une fois dans le code, il en lit très peu, mais reste attentif quand quelque chose ne marche visiblement pas.

> I spend most of my time reviewing the most critical decisions

## L'agent rate encore certaines bonnes pratiques récentes : il faut garder un œil de haut niveau

*16:43 · Arjay McCandless · exemple · Technique et métier*

Deux cas vécus : trop de workers par rapport aux cœurs, avec des performances FastAPI mauvaises (l'agent l'a ensuite profilé et trouvé), et une API Java sans virtual threads, pourtant très importants avec Spring Boot moderne. Il suppose que l'entraînement sur du code ancien fait manquer des pratiques vieilles de deux à trois ans.

> there's still some stuff like that, especially with newer features of older frameworks

## Beaucoup de seniors et principals ne lisent plus le code avant la PR, mais testent toujours les fonctions à la main

*19:26 · Arjay McCandless · opinion · IA*

D'après ses échanges, surtout dans les startups, l'étape de lecture dans l'IDE disparaît : la relecture se fait dans la pull request sur GitHub. En revanche ils demandent à tout lancer en localhost pour tester manuellement avant la production.

> they're definitely not reading the code until it's in GitHub.

## Garder le mode avec demandes d'autorisation sur un projet sérieux

*23:54 · Arjay McCandless · conseil · IA*

Le mode « auto » de Claude Code classe les actions un peu risquées et demande la permission, alors que le mode sans permissions fait tout (y compris un rm -rf) ; beaucoup l'activent pour laisser tourner 30 heures. Arjay les juge presque aussi efficaces, et plus loin recommande de voir où l'outil s'arrête quand le projet est sérieux, par exemple pour une migration de base.

> you could think of it running a Jev under the hood to classify anything that's, you know, a little bit risky

## Ouvrir plusieurs terminaux sur un même projet a-t-il un sens ?

*26:36 · Steve Huynh · question · IA*

Arjay répond que certains le font avec des git worktrees, mais qu'il est plutôt d'accord que non : la charge mentale de nombreux terminaux est énorme. La parallélisation vaut entre projets différents.

> it doesn't necessarily make a ton of sense to have multiple terminals open for the same project.

## Mener dix sessions d'agents en parallèle coûte cher mentalement

*27:09 · Arjay McCandless · conseil · Productivité*

Alterner entre cinq ou six projets (vidéo, app de mariage, reel) est désormais possible mais oblige à se rappeler où chacun en est, ce qui épuise bien plus vite qu'un seul problème de débogage. Il évite plusieurs terminaux sur un même projet, et recommande plutôt des chantiers sans rapport : comme chez Amazon avec trois tickets indépendants, on bascule quand l'un est bloqué.

> cognitive load that you take on by having 10 different terminals open is immense.

## Avoir plusieurs chantiers sans rapport pour basculer quand l'un bloque

*28:16 · Arjay McCandless · méthode · Productivité*

Chez Amazon, il aimait avoir trois tickets indépendants : une revue de code ou un chef de produit vous bloque, on passe à un autre. Les agents amplifient ce mode de travail ; un hook leur fait rendre la main quand une longue tâche sur machine virtuelle se termine.

> it's just nice to have work that you can switch off to

## Après un déploiement par agent, faire un contrôle de cohérence dans la console et dans l'application

*31:01 · Arjay McCandless · méthode · IA*

Arjay vérifie dans AWS (CloudFormation, API Gateway) que les ressources créées correspondent à ce qu'il attendait, puis essaie l'application publiée. On peut s'en passer si on fait très confiance, mais c'est un garde-fou peu coûteux.

> it's nice just to get a sanity check of

## Migrer une base avec des utilisateurs actifs en plusieurs phases, sans coupure

*36:59 · Arjay McCandless · méthode · Technique et métier*

La réponse dépend du nombre d'utilisateurs actifs, mais une minute d'indisponibilité reste très grave. Il ferait deux ou trois phases : les deux bases en parallèle, vérification que les données sont synchronisées, puis bascule.

> A minute of downtime is terrible, right?

## La dette technique pèsera moins, car les futurs modèles pourront la nettoyer

*37:34 · Arjay McCandless · opinion · IA*

Arjay pense que la dette prise aujourd'hui devient presque un investissement, puisque des modèles meilleurs la résorberont. C'est son pari, fondé sur l'hypothèse que les modèles continuent de progresser.

> as the models get better any tech debt you take on now is almost like tech investment

## La dette technique restera-t-elle un sujet quand le produit se plaint de la lenteur ?

*37:34 · Steve Huynh · question · Technique et métier*

Steve objecte que « nous avons accumulé de la dette » n'est pas une bonne réponse à un product manager qui demande pourquoi on n'avance pas plus vite, et demande si on pourrait faire planifier et rembourser cette dette par l'IA pendant qu'on dort. Arjay le pense.

## Une API mal conçue avec 150 clients : le coût réel est la migration

*38:41 · Arjay McCandless · anecdote · Technique et métier*

Une V2 incompatible n'apporte ses gains que lorsqu'on peut retirer l'ancienne version, donc quand tous les clients ont migré. C'est ce blocage qui figeait la dette, pas l'écriture de la nouvelle API.

> it was a poorly designed API.

## Les agents rendent faisables les migrations d'API chez 150 clients

*38:41 · Arjay McCandless · exemple · IA*

Arjay possédait chez Amazon un microservice à l'API mal conçue avec environ 150 clients actifs : une V2 incompatible n'aurait d'intérêt que si tous migraient. La solution identifiée était d'ouvrir la PR de migration chez chacun, mais personne ne voulait en écrire 150. Un agent peut désormais le faire, à condition d'avoir une très bonne CI/CD.

> if we opened a PR on every single person's repo doing the migration for them, it would probably work.

## Vendre la CD à des VP avec le seul argument de l'hygiène était difficile

*39:46 · Steve Huynh · anecdote · Technique et métier*

Steve portait le déploiement continu sur des milliers de pipelines chez Prime Video. Les VP demandaient ce que l'investissement rapportait face à de nouvelles fonctionnalités, et il n'avait guère mieux que « c'est hygiénique et ça permettra de passer à l'échelle ». Il constate que l'agentique pousse maintenant tout le monde vers la CI/CD.

> I didn't really have a good answer other than like it's the hygienic thing to do.

## Sans CI/CD, une organisation est condamnée à l'ère des agents

*40:22 · Arjay McCandless · opinion · Technique et métier*

Avec la vitesse de développement actuelle, ne pas déployer en continu empile les fonctionnalités : après deux jours, on livre 100 changements d'un coup en cascade, ce qui n'est pas tenable. La CI/CD est aussi un prérequis pour les migrations automatisées à grande échelle.

> CICD is a must have. If you don't have it in your org, you're cooked.

## Des tests et alertes générés à l'infini ne valent que si on peut les gérer

*41:59 · Arjay McCandless · exemple · IA*

Le fondateur de Nano Claw avait un agent qui testait chaque PR dans un navigateur et en ligne de commande, commentait les problèmes, qu'un autre agent corrigeait, puis on recommençait. Il l'a désactivé à cause du bruit. Arjay en retient que pouvoir générer des tests et alarmes sans limite ne signifie pas qu'il faille le faire.

> infinite tests and we can have infinite alarms on everything. But do we want to?

## Un redimensionnement de base annonçant 5 minutes de coupure après le clic

*43:02 · Arjay McCandless · anecdote · IA*

Sur Supabase, à 80 % de CPU, Arjay a cliqué sur redimensionner et n'a appris qu'ensuite qu'il y aurait 5 minutes d'indisponibilité (il n'y en a finalement pas eu). L'avertissement aurait dû venir avant ; il apprécie que les IA empêchent désormais de se tirer une balle dans le pied.

> you really should have said that upfront.

## Une mauvaise manipulation chez Amazon a modifié 70 millions de lignes en production

*43:36 · Steve Huynh · anecdote · Technique et métier*

À ses débuts, une petite interface permettait d'exécuter du SQL arbitraire sur la base Oracle de production, avec un contrôle d'accès rudimentaire. Quelqu'un a cliqué à côté, la requête a été validée automatiquement et a écrasé l'état d'environ 70 millions de lignes ; il a fallu l'avouer au métier et restaurer depuis les bandes.

> It auto committed everything, of course.

## Conserver l'ancienne base après une migration et ne la supprimer qu'à la main

*45:15 · Arjay McCandless · conseil · Technique et métier*

L'agent a gardé la table DynamoDB et l'a réglée pour ne pas être supprimée. La suppression se fait ensuite volontairement dans la console, en tapant le nom de la table. Steve juge la pratique saine.

> It mentioned it kept the DynamoDB table and it's set to not delete.

## Faire profiler par l'agent et garder la décision

*47:27 · Arjay McCandless · conseil · Technique et métier*

Beaucoup de développeurs hésitaient à faire du profilage poussé. L'agent peut installer les outils d'observabilité, trouver ce qui consomme du CPU et donner les résultats de haut niveau ; le développeur décide quoi faire.

> it'll just give you the high-level results and you as a developer can make the decisions around that

## À grande échelle, gagner 2 à 3 % de performance représente de l'argent réel

*48:01 · Steve Huynh · opinion · Technique et métier*

Faute de temps, on préférait souvent augmenter la dépense AWS et passer à l'échelle horizontalement. Pourtant le profilage révèle des gains (dépendances à retirer, nombre de threads, écriture des logs) qui, sur de grandes flottes, valent cher. Chez les équipes publicité d'Amazon, une requête non traitée dans le budget de latence est un revenu perdu.

> save like a marginal 2 to 3% on performance

## Le niveau de log est un arbitrage que chaque équipe apprend à ses dépens

*49:41 · Steve Huynh · anecdote · Technique et métier*

Chez Prime Video, les logs applicatifs étaient très bruyants ; les réduire à erreurs et fatales faisait perdre l'observabilité lors d'incidents, les garder coûtait en IO, et un niveau par défaut finit par remplir le disque. Steve imagine un classifieur local qui ne garderait que les messages probablement utiles.

> At some point, everybody has run into this thing where it's like you deploy with like the default log level and then your disk fills up

## Un agent saurait-il réutiliser les constructions CDK de tableaux de bord d'une grande base de code ?

*52:27 · Arjay McCandless · question · Technique et métier*

Arjay se demande s'il irait chercher le construct maison qui donne déjà P50, P95, P99 et l'utilisation. Cette capacité à interpréter un grand code d'entreprise reste une question ouverte, impossible à démontrer en dehors.

> open questions around how well it interprets a large-scale code base

## Le plus dur du monitoring est d'avoir des alarmes fiables

*53:00 · Steve Huynh · opinion · Technique et métier*

La lutte constante : une alarme bruyante, ou qui aurait dû se déclencher et ne l'a pas fait. Il faudrait pouvoir demander à l'agent de vérifier qu'une alarme se déclenche bien quand le CPU monte et que les données arrivent réellement parmi 200 métriques.

> constant struggle is like a noisy monitor

## Que vaut son savoir d'ingénieur sur ce projet ? Presque rien jusqu'ici

*54:07 · Steve Huynh · question · IA*

Pour un blog personnel, Steve estime n'avoir rien apporté d'autre que de faire simplifier le schéma d'architecture ; le reste, l'agent l'a fait correctement. Un « vibe coder » aurait obtenu une vingtaine de services AWS sur-conçus.

> I don't think I've guided it any way other than to have it step back from the

## Un site public doit se protéger du trafic automatisé des agents

*55:13 · Steve Huynh · exemple · Technique et métier*

Un membre de sa communauté, Cloud with Raj, a découvert que la majorité de son trafic venait de sources automatisées, surtout des agents, et a dû installer une protection lourde en façade pour rester en ligne.

> most of his traffic was coming from automated sources, like specifically agentic sources.

## Tester la charge depuis une petite instance EC2 avec un script léger

*57:25 · Arjay McCandless · méthode · Technique et métier*

Arjay fait créer une instance bon marché et une petite application Go qui bombarde l'endpoint, pour voir l'effet sur le tableau de bord. Sans précision, l'agent peut choisir une autre technologie, parfois coûteuse.

> I'll typically just have it spin up an EC2 instance and write a just lightweight go application

## Reconstruire sa confiance à chaque nouveau modèle, outil ou agent

*59:07 · Arjay McCandless · méthode · IA*

La confiance ne se transfère pas : un modèle peut changer de comportement (appel d'outils, recherche web). On repart de zéro, on monte progressivement la difficulté des tâches, puis on automatise davantage. Même démarche pour tout nouvel outil : se demander s'il peut détruire une newsletter ou envoyer du spam à 20 000 personnes, comme on n'arme pas un débutant au stand de tir.

> trust is not something that I carry over between models.

## Coût d'un test de charge chiffré à l'avance par l'agent

*1:01:53 · Arjay McCandless · chiffre · IA*

Instance T4g Nano à environ 0,004 dollar de l'heure, à détruire après usage ; le trafic coûte plus que la machine, mais 10 minutes à 20 requêtes par seconde ne représentent que quelques centimes. L'agent donne aussi l'estimation des coûts serverless.

## S'entraîner à prédire la prochaine action du modèle

*1:02:58 · Arjay McCandless · méthode · IA*

Mieux on anticipe ce que le modèle fera d'une instruction, mieux on s'en sert. Cela permet de savoir quand préciser (« cherche les bonnes pratiques dans la documentation AWS ») et quand dire simplement « fais-le » parce qu'on sait qu'il a la connaissance ou ira la chercher.

> the more you understand what it's going to do if you say this, the more effectively you can use it.

## Idée de « Vibe Code Olympics »

*1:04:07 · Steve Huynh · opinion · Entreprendre et créer du contenu*

Réunir les meilleurs développeurs adeptes de l'IA pour des épreuves chronométrées (monter un site, créer le jeu le plus amusant en 3 heures). Arjay suggère un jury qui ignore qui a fait quoi.

> I've been having this idea about like the Vibe Code Olympics.

## Quand l'agent échoue, on a deux problèmes au lieu d'un

*1:05:13 · Steve Huynh · opinion · IA*

La tâche reste en plan, et il faut en plus comprendre pourquoi le modèle n'a pas fait ce qu'il devait, ce qui fait chuter la confiance. Arjay répond qu'il faut alors travailler le contexte : que lui manquait-il ?

> when it doesn't work, you actually have two problems.

## Donner à l'agent tout ce dont il a besoin pour finir sa tâche

*1:06:20 · Arjay McCandless · méthode · IA*

Arjay donne délibérément accès à la base en lecture seule, aux logs de production, à des bacs à sable, à GitHub, à un simulateur et à un appareil physique pour les apps. Si une tâche échoue, se demander quel contexte il manquait et le corriger pour la suite.

> I'm quite deliberate with making sure that it has access to like 100% of what it could possibly need to complete a task.

## Les agents sentent mal la finition et la maladresse d'un produit

*1:06:53 · Arjay McCandless · opinion · IA*

Ce qui reste faible : percevoir qu'une interaction est maladroite ou manque de polish. Exemple : son app n'avait pas de retour haptique sur les boutons tant qu'il ne l'a pas demandé.

> I don't think it does a great feel for if something is clunky or not

## Premier échec de la session : une instance non éligible à l'offre gratuite

*1:08:34 · Arjay McCandless · exemple · IA*

L'agent a choisi T4g Nano, non éligible au free tier, puis est passé à Micro après l'échec du déploiement. Steve juge que c'était le bon choix vu le contexte donné (« le moins cher »), sans mention du free tier, comme il l'accepterait d'un SDE 1.

> it could have known that that wasn't free tier eligible.

## Écrire dans CLAUDE.md des principes de raisonnement, en restant sobre

*1:09:39 · Arjay McCandless · méthode · IA*

Arjay le garde aussi court que possible. Il y met plutôt des orientations de haut niveau sur la façon d'affronter les problèmes, une sorte de constitution, que des règles « toujours faire ». Attention aux effets : « privilégie toujours la haute disponibilité au coût » produit des conceptions surdimensionnées.

> it's like an interesting way to think about the types of instructions you actually put in there can be quite

## En équipe, empiler un CLAUDE.md personnel et un CLAUDE.md de dépôt

*1:10:48 · Arjay McCandless · méthode · IA*

Les fichiers s'héritent. Celui du projet contient des consignes propres au dépôt : quels tests unitaires mettre à jour quand on change tel endroit, où vivent les fonctions utilitaires et les constantes. L'agent peut le déduire du code, mais l'écrire ne coûte rien.

> You could have your parent cloud MD

## Choisir son langage par habitude n'est plus forcément le bon choix

*1:13:04 · Arjay McCandless · opinion · IA*

Arjay prend Java, Python ou TypeScript parce que ce sont ses langages, alors que, lisant moins le code, Rust serait peut-être meilleur. Les modèles penchent vers TypeScript par préférences humaines et pourraient un jour viser seulement la performance.

> now I'm not reading that much of the code. Maybe I should have written it in Rust

## Pourquoi l'IA ne choisit-elle jamais Java ?

*1:13:39 · Steve Huynh · question · IA*

Steve se demande si c'est parce que peu de Java d'entreprise est public sur GitHub, et donc si le modèle choisit le bon outil ou seulement ce qu'il connaît. Sur ses 18 ans chez Amazon, 17 étaient en Java. Arjay pense qu'entraîné sur du code d'entreprise il choisirait Java à chaque fois, et que les gens suivront de plus en plus la stack par défaut du modèle.

> Is it because that people typically don't check a bunch of Java in into GitHub and that most Java is like behind the doors of you know like corporate?

## Une boucle mal écrite contre SQS lui a valu un appel du développeur en pleine nuit

*1:15:17 · Steve Huynh · anecdote · Technique et métier*

Testant les services AWS en bêta pour bâtir un proto de CloudWatch, il vérifiait la taille de la file dans la boucle interne. Le responsable de SQS l'a appelé à cause du trafic et lui a fait sortir cette vérification de la boucle, puis est retourné dormir.

> I got a call from the the lead SQS developer

## Arjay vit de contenu et de deux produits après la big tech

*1:17:27 · Arjay McCandless · anecdote · Entreprendre et créer du contenu*

Il publie sur YouTube, Instagram et TikTok (system design, tests de charge) et dirige à plein temps avec sa femme une application du type Duolingo du system design et une application de planification de mariage à base d'IA comptant quelques milliers d'utilisateurs.

## S'exposer à des paradigmes absents de son quotidien pour le system design

*1:18:00 · Arjay McCandless · conseil · Entretien technique*

Chez Amazon, tout ce qu'il faisait était du CRUD avec API Gateway, Lambda et DynamoDB, sans jamais toucher Kafka et rarement SQS. Il recommande aussi LeetCode et Hello Interview pour aller en profondeur.

> Never exposed to things like Kafka.

## Construire un produit IA pour des non-initiés apprend ce qu'on n'apprend pas ailleurs

*1:18:32 · Arjay McCandless · exemple · IA*

Son app de mariage l'a fait travailler le harness, les evals et le cache de prompts. Ses clientes n'ont jamais utilisé ChatGPT : l'une, invitée par l'agent à joindre sa liste d'invités, l'a envoyée par email à Arjay.

> I've gotten to experience a lot of AI engineering and like building out a custom harness and writing evals

## Avoir un ou deux projets perso pour pousser l'IA à fond, puis ramener au travail ce qui est raisonnable

*1:19:05 · Arjay McCandless · conseil · Apprentissage*

Un projet où l'on peut tout lâcher (app gratuite, jeu rêvé) sert à trouver la limite de ce que l'IA sait faire ; on redescend ensuite à un niveau prudent au travail. Cela permet de rester à la pointe et devant les autres.

> It's cool to be building this stuff where you can really push the envelope on what's possible

## Même en poste dans une big tech, construire de zéro avec des outils extérieurs

*1:20:10 · Arjay McCandless · conseil · Apprentissage*

Pour un SDE II chez Amazon, Google ou Meta : un projet perso fait découvrir d'autres outils et modèles que ceux imposés en interne (Kiro, Muse) et travailler sans les garde-fous de l'écosystème. Beaucoup d'ingénieurs n'ont jamais fait du zéro à un : ils maintiennent, migrent ou ajoutent un endpoint, alors qu'on peut désormais monter un service web complet en une après-midi.

> I'm surprised by how many big tech engineers I meet have never gone zero to one on

## Développer son sens produit : savoir quoi construire compte de plus en plus

*1:21:47 · Arjay McCandless · conseil · Choix de carrière*

Connaître la stack reste utile, mais savoir quoi construire ou non devient déterminant. Les rôles produit, design et ingénierie convergent sans que l'un élimine l'autre, et comprendre plusieurs côtés ne peut que servir.

> knowing what to build and what not to build is increasingly becoming more and more important.

## Un projet avec de vrais utilisateurs apprend le contexte métier, utile pour monter en grade

*1:22:53 · Arjay McCandless · opinion · Entreprendre et créer du contenu*

Le bénéfice principal des projets perso reste éducatif, d'autant que beaucoup d'ingénieurs n'oseront jamais les annoncer. Mais recevoir des demandes de clients et décider s'il faut y répondre fait comprendre le métier, important quand on progresse comme ingénieur.

> understanding business context is important as you move up as a software engineer.

## Les métiers de développeur ne sont pas finis mais changent (paradoxe de Jevons)

*1:23:27 · Arjay McCandless · opinion · IA*

Un logiciel moins cher crée plus de demande. Exemple : une app de pêche pour 50 millions de pêcheurs américains peut se doubler d'une version pour la Gen Z (5 millions) ou pour des anciens, rentables parce qu'une seule personne peut les faire au lieu de cinq. Il prévoit beaucoup de petites entreprises aux publics différents plutôt qu'une méga-entreprise de 100 000 développeurs.

> No, but they're not going to be the same as they have been historically.

## Écrire le logiciel n'est qu'une petite partie de la bataille

*1:26:45 · Arjay McCandless · opinion · Entreprendre et créer du contenu*

Le nombre d'apps soumises a explosé alors que celles qui gagnent de l'argent baisse légèrement : beaucoup de mauvais logiciels. Un solo doit aussi raconter son produit et convaincre qu'il vaut le temps des gens ; les ingénieurs qui se lancent l'ignorent souvent.

> making software is only one small part of the battle and it always has been

## Les éditeurs historiques ne peuvent pas changer brutalement et risquent de se faire écraser

*1:28:25 · Arjay McCandless · opinion · Culture d'entreprise*

La confiance ancienne et les données sont des remparts, mais Apple ne peut pas bouleverser Siri pour toute sa base, ni Adobe remplacer les raccourcis de Photoshop par un chat. Ils devront adopter la technologie ou se faire dépasser par des concurrents natifs IA.

> either these companies have to embrace the fact that the new technology is here and we have to change, or they're going to get crushed

## Les exploits de génération massive restent expérimentaux

*1:30:04 · Arjay McCandless · opinion · IA*

Des milliers de PR par mois ou une réécriture TypeScript vers Rust montrent les limites possibles et ont de la valeur, mais le développeur moyen ne travaillera pas ainsi. Le code de production, stable et hautement disponible, reste un autre territoire.

> there's always going to be people doing crazy stuff because you can and they should.

## Les systèmes distribués restent difficiles : les pannes de GitHub viennent d'une charge multipliée

*1:30:37 · Arjay McCandless · opinion · Technique et métier*

La disponibilité n'est pas résolue comme le code, d'où la forte rémunération des rares ingénieurs de systèmes distribués. Les volumes de dépôts, commits et pushes ont explosé : chez Amazon, un commit par jour le plaçait dans le top 5 % de son organisation, il en fait aujourd'hui 30 à 40 par jour. GitHub n'a pas été conçu pour ça, et il ne croit pas que ses développeurs livrent du slop.

> availability is and distributed systems on the whole are still a very complex beast.

## Le code paraît résolu ; les laboratoires devraient traiter disponibilité et observabilité

*1:32:16 · Steve Huynh · opinion · IA*

Steve souhaite qu'ils mettent autant d'effort sur l'observabilité, la disponibilité et la résilience que sur la génération de code. L'attention s'est déplacée vers la QA, alors que les gens la détestent.

> I would love the labs to put a focus on observability, availability, resilience as much as they did on code generation.

