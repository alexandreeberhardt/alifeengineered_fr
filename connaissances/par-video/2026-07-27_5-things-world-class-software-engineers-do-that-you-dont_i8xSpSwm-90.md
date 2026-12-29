# 5 Things World Class Software Engineers Do That You Don’t

[Voir la vidéo](https://www.youtube.com/watch?v=i8xSpSwm-90) · 12 takeaways

## « Qu'ai-je su faire ce mois-ci que je ne savais pas faire le mois dernier ? »

*1:05 · Kun Chen · question · Apprentissage*

Cette question mensuelle détecte la stagnation tôt. Attendre une promotion manquée est un indicateur très tardif : on a déjà perdu au moins un an.

> what did I do this month that I couldn't do

## Chaque début de mois, écrire « à la fin du mois, je saurai… »

*2:11 · Steve Huynh · méthode · Apprentissage*

Une nouvelle capacité par mois, évitant à la fois une compétence par an et l'apprentissage éparpillé à chaque nouvel outil. La formuler comme une action (déployer une application, diagnostiquer un incident de production, concevoir un système), pas comme un sujet (« apprendre Kubernetes »). Après un an, douze progrès tangibles.

> At the start of each month, write one sentence. "By the end of this month, I'll be able to"

## La production individuelle a un plafond : passer par les autres

*3:17 · Michael Novati · anecdote · Promotion et niveaux*

Passé de stagiaire à principal chez Meta en 6 ans en étant la « machine à coder », il a heurté un mur ; le retour était d'élargir son influence, pas de coder plus. Il a organisé un sommet sur la santé du code réunissant une douzaine de personnes chargées de migrations difficiles, ce qui lui a valu de monter.

> There's only so much one person can do themselves. The coding machine is a lone wolf kind of thing.

## Être un amplificateur, pas un oracle

*3:49 · Steve Huynh · conseil · Leadership*

Le senior qui sait tout et approuve chaque conception se croit précieux mais est le plus gros goulot d'étranglement. Faire progresser les autres profite à eux, à l'entreprise et à vous, qui êtes crédité d'un impact au-delà de vos deux mains.

> World-class engineers are amplifiers, not oracles. You want to be an improver, not an approver, because software is a team sport.

## Absorber la complexité pour le client : get object, put object

*5:31 · Steve Huynh · exemple · Technique et métier*

Selon Christopher Brown (distinguished engineer chez Nvidia, ingénieur fondateur d'EC2), aux débuts de S3 les ingénieurs voulaient exposer leur structure sophistiquée et Bezos a exigé get object, put object, redondant et rapide. Chez Prime Video, Steve a fouillé logs et télémétrie pour que le bouton lecture marche : le client se moque de l'élégance de l'architecture.

> the customer doesn't care how intellectually stimulating your architecture is. They care about whether your video plays.

## Avant de choisir un chantier : « si je le résous parfaitement, qu'est-ce qui s'améliore pour le client ? »

*6:04 · Steve Huynh · méthode · Productivité*

Poser la question pour choisir sur quoi travailler et privilégier les chantiers où la réponse est claire. Michael Novati ajoute qu'une très bonne solution au mauvais problème est pire que ne rien faire.

> If I solve this perfectly, what gets better for the customer or user?

## Le problème imaginaire : une échelle qu'on n'aura jamais

*6:36 · Steve Huynh · exemple · Technique et métier*

Une équipe voulait passer des mois sur des schémas infiniment extensibles et un basculement multirégion pour des milliers de requêtes par seconde alors qu'elle n'en avait pas une. Il fallait lancer une nouvelle région avec quelques fonctions. Au lieu de parler de bricolage, il a fait préciser quelle dimension devait réellement passer à l'échelle.

> a version of the wrong problem I saw constantly at Amazon is the imaginary problem.

## Dimensionner pour le prochain ordre de grandeur, pas pour l'infini

*7:09 · Steve Huynh · méthode · Technique et métier*

À 1 000 utilisateurs, se demander ce qui casse à 10 000 et concevoir pour cela : un système bâti pour un futur qui n'arrive pas coûte du temps et de l'argent. À chaque conception, demander quel est le prochain niveau réaliste et ce qui casse précisément.

> World-class engineers scale for the next order of magnitude, not for infinity.

## Son test de charge omis : 8 heures de panne, puis un outil utilisé partout

*7:43 · Carlos Arguelles · anecdote · Technique et métier*

Jeune testeur chez Amazon, il a sauté le test de charge d'un composant avant le Black Friday ; il a fait tomber la base de données. Son directeur a demandé comment l'empêcher de se reproduire ; il a bâti TPS Generator, un outil générique de test de charge utilisé par presque tous les pipelines d'Amazon et AWS. Il est aujourd'hui senior principal.

> How are you going to prevent this from ever happening again?

## En entretien, l'échec importe moins que ce qu'on a fait après

*8:48 · Carlos Arguelles · critère · Entretien comportemental*

Son histoire : nous avons sauté les tests et causé une panne, nous avons bâti l'infrastructure et formé l'entreprise. L'ingénieur moyen corrige vite et espère qu'on oublie ; l'excellent demande ce qu'il peut changer pour que personne ne refasse l'erreur.

> I don't care that you failed. I care what you did after the failure.

## Approuver une PR, c'est y mettre son nom

*10:27 · Steve Huynh · opinion · Technique et métier*

La revue de code répartit la responsabilité ; un tampon automatique signe du code non lu. Seul un humain peut juger si le changement convient au système et résout le vrai problème du client. Les agents accélèrent l'écriture mais la revue ne suit pas.

> So a rubber stamp just puts your name on code that you didn't read.

## La compétence la plus profonde : se réinventer

*11:34 · Steve Huynh · anecdote · Apprentissage*

En près de 20 ans, le poste pour lequel on l'avait embauché a disparu au moins six fois (outils, produits, langages). Ont réussi ceux qui devenaient vite utiles dans un domaine inconnu. Carlos Arguelles s'est reconstruit trois fois et l'IA raccourcit la durée de vie du savoir.

> the deepest skill isn't any specific tool or language. It's meta learning.

