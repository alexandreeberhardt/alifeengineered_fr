# Technique et métier

Qualité du code, architecture, livraison, pratiques d'ingénierie.

Sous-thèmes, avec le nombre de fiches et la ligne où ils commencent :

- Choisir le bon problème et partir du client (15 fiches, ligne 20)
- Dimensionner et architecturer : simplicité, extensibilité, organisation (14 fiches, ligne 174)
- Mener un projet : ambiguïté, périmètre, délais, marge (14 fiches, ligne 314)
- Conception, revues et responsabilités d'ingénieur (9 fiches, ligne 462)
- Fondamentaux, qualité du code et performance (17 fiches, ligne 554)
- Déboguer et diagnostiquer (5 fiches, ligne 728)
- Qualité produit et zéro bug (5 fiches, ligne 780)
- Dette technique, migrations, réécritures et déploiement continu (8 fiches, ligne 832)
- Fiabilité, exploitation et incidents (21 fiches, ligne 912)
- Coder avec l'IA : comprendre, vérifier, rester responsable (19 fiches, ligne 1132)
- Travailler avec les agents et les LLM : architecture, outils, organisation (9 fiches, ligne 1326)
- L'open source face aux contributions générées par IA (4 fiches, ligne 1418)

## Choisir le bon problème et partir du client

### Le choix des projets est la partie la plus critique du métier

*Steve Huynh · conseil*

Un grand projet excellent bat 25 projets dont 10 faux départs, 10 sans problème réel et 5 sans intérêt. L'IA rend le démarrage peu coûteux, mais résoudre le mauvais problème est pire que ne rien faire.

> A solution to the wrong problem is worse than doing nothing at all.

Source : [If You're Worried About Layoffs in 2027, Watch This, 12:11](https://www.youtube.com/watch?v=7jKH8ROESz0&t=731s)

### Demander « faut-il le construire ? » puis doser l'effort au rayon d'impact

*Steve Huynh · méthode*

Se demander s'il faut construire, continuer ou pivoter, puis ce qui se passe si ça tourne mal. Un script qui récupère ses propres contributions se bricole ; modifier une API publique (porte à sens unique) exige de réunir les parties prenantes et qu'un humain tranche.

> be intentional about the blast radius of the change. If this goes wrong, how bad is it?

Source : [If You're Worried About Layoffs in 2027, Watch This, 13:20](https://www.youtube.com/watch?v=7jKH8ROESz0&t=800s)

### Absorber la complexité pour le client : get object, put object

*Steve Huynh · exemple*

Selon Christopher Brown (distinguished engineer chez Nvidia, ingénieur fondateur d'EC2), aux débuts de S3 les ingénieurs voulaient exposer leur structure sophistiquée et Bezos a exigé get object, put object, redondant et rapide. Chez Prime Video, Steve a fouillé logs et télémétrie pour que le bouton lecture marche : le client se moque de l'élégance de l'architecture.

> the customer doesn't care how intellectually stimulating your architecture is. They care about whether your video plays.

Source : [5 Things World Class Software Engineers Do That You Don’t, 5:31](https://www.youtube.com/watch?v=i8xSpSwm-90&t=331s)

### Un bon product manager apporte le problème et le contexte, pas la solution

*Steve Huynh · critère, méthode*

Un bon product manager connaît le problème, reste souple sur la solution, donne assez de contexte et explique le pourquoi, au lieu d'apporter aux développeurs des solutions précisant comment écrire le logiciel. Les exigences peuvent s'exprimer sous la forme « le système fait X pour que le client puisse Y ». Le product manager définit avec l'équipe technique ce qu'on construit, et ce contexte aide beaucoup sur un logiciel complexe. Le logiciel a des contraintes subtiles : sans comprendre le problème, les développeurs passent pour peu coopératifs et ne peuvent rien proposer. Côté développeur, clarifier ce que veut le PM et ne pas prendre sa solution pour argent comptant.

> a good product manager knows what problems they want to solve for customers but is agnostic or at least flexible

> if you're a Dev make sure you're clear on what the product managers want and don't take their solution at face value

Sources : [How To Deal With Toxic Coworkers, 4:56](https://www.youtube.com/watch?v=gd_q_evF6QI&t=296s) ; [What Makes A Great Product Manager?, 0:00](https://www.youtube.com/watch?v=sglsqMSHkeA&t=0s)

### Comme un DJ : faire d'abord le travail pour lequel on a été embauché

*Steve Huynh · conseil*

Ce qu'on aime faire et ce qui rapporte ne coïncident pas toujours ; un DJ de première partie ne passe pas que des bangers. Bien faire le travail demandé même hors de ses goûts : les ingénieurs entraînent souvent les projets dans des directions égoïstes, ce qu'on ne peut se permettre que quand on décide.

> do a good job for the job they hired you for it may not be your taste but you're a pro now

Source : [Is It Smarter Not To Help Others At Work?, 3:51](https://www.youtube.com/watch?v=lbhnKnzb3I4&t=231s)

### Vérifier que le jeu en vaut la chandelle avant un projet d'économies

*Steve Huynh · méthode*

Passer 3 mois à changer de base de données pour économiser 5 000 dollars par mois est un mauvais calcul : le temps de l'équipe et ce qu'elle aurait construit valent bien plus. Chercher un gros effet pour un effort minimal ; l'inverse montre un manque de jugement qui freine la promotion.

> if it takes more resources then you'll save that shows a lack of

Source : [Principal Engineer Reveals How To Be Promoted FAST, 9:23](https://www.youtube.com/watch?v=kpK1YHq2iUg&t=563s)

### Tester en A/B même les grosses fonctionnalités pour chiffrer leur impact

*Sundas Khalid · méthode*

Une fonctionnalité coûte à développer puis à maintenir ; le test A/B permet de montrer, par exemple, qu'elle rapporte 200 000 dollars pour 50 000 de coût d'exploitation, et justifie son maintien. Elle reconnaît que certaines équipes en abusent, parce que les PM veulent prouver que leur fonctionnalité marche et qu'une expérience en engendre d'autres. Chez Amazon, un simple changement de couleur de police augmentait les achats.

> if operational cost is $50,000, we're actually making $200,000 from this feature.

Source : [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 20:02](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=1202s)

### Dans les équipes produit, le vrai défi est l'adéquation produit-marché

*Kun Chen · opinion*

Chez Facebook l'infrastructure (cache, bases) existe déjà. La difficulté est de savoir quelles fonctionnalités seront adoptées et utiles, ce qui l'a amené à discuter avec les développeurs de jeux et les joueurs (quand, avec qui, quelles attentes de vie privée).

> The product teams, they mostly deal with product market fit, right?

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 23:51](https://www.youtube.com/watch?v=q3ca41YIZjc&t=1431s)

### Une plateforme à trois parties doit concilier leurs intérêts

*Kun Chen · conseil*

Plateforme, développeurs de jeux et joueurs ont des préoccupations différentes ; il faut naviguer entre les trois pour trouver ce qui convient.

> These three parties, they have different concerns and we kind of have to like navigate across all three parties

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 28:15](https://www.youtube.com/watch?v=q3ca41YIZjc&t=1695s)

### Chez Amazon, une équipe lente avait un problème de processus, pas de compétences

*Steve Huynh · anecdote*

On voulait former une équipe au code bogué et lente. Après une semaine d'observation : un déploiement prenait des jours, avec des dizaines d'étapes manuelles, d'où des lots de changements risqués. Coût : deux semaines-développeur par mois. Observer avant de construire une solution.

> There wasn't a skills gap at all. It was a pain gap.

Source : [Why Hard Work Doesn’t Lead To Career Growth (And What Actually Does), 8:11](https://www.youtube.com/watch?v=Xa0Dcxd-qA8&t=491s)

### Une macro Excel plutôt qu'un nouveau système

*Steve Huynh · exemple*

À Prime Video, les ingénieurs voulaient des systèmes de validation toujours plus complexes, mais les équipes opérationnelles préféraient les macros Excel écrites pour elles, au coût de développement quasi nul.

> Don't build a new system when you can just do it in Excel.

Source : [The New Standard Work Rules to Survive the AI Era, 2:44](https://www.youtube.com/watch?v=5s5e-CVfKDw&t=164s)

### Il a automatisé une vérification déjà inutile

*Steve Huynh · anecdote*

Nouveau dans l'équipe, Steve a passé quelques jours à automatiser la consultation d'un tableau de bord prévue par une procédure, avant de découvrir que ce tableau était déjà surveillé : la procédure datait d'avant et n'avait pas été retirée.

> The SOP was created before that monitoring existed.

Source : [The New Standard Work Rules to Survive the AI Era, 3:50](https://www.youtube.com/watch?v=5s5e-CVfKDw&t=230s)

### Construire sans vérifier qui utilise : six mois pour deux utilisateurs

*Carlos Arguelles · exemple*

Un principal de son équipe chez Google avait bâti une infrastructure supportant des millions de TPS sans savoir qui s'en servait ; après télémétrie, deux personnes. Partir du besoin client, pas de la technologie qu'on veut construire.

> Dude, you spent 6 months of your life working on something, don't you? Wouldn't know if somebody's getting any use out of it?

Source : [Why The Best Reinvent Themselves Every 2 Years | Carlos Arguelles, 47:21](https://www.youtube.com/watch?v=_ToZs0OVAUs&t=2841s)

### Construire une plateforme sur une hypothèse sans parler aux clients

*Kun Chen · anecdote*

L'équipe a bâti pendant des mois une plateforme de jeux autour du score et du classement, inspirée du jeu de basket dans Messenger, puis imposé le SDK aux développeurs sans discussion. Après les fêtes, la rétention était très mauvaise : les jeux au tour par tour ou multijoueur n'y entraient pas (27:10). Ils ont supprimé l'hypothèse, laissé les développeurs décider quoi publier et cela a décollé.

> We just like built things that we thought will will useful, will be successful. We assumed it's going to work.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 26:37](https://www.youtube.com/watch?v=q3ca41YIZjc&t=1597s)

### Un projet techniquement intéressant peut échouer sur le coût

*Steve Huynh · exemple*

Scout n'était pas viable économiquement : chaque robot et son logiciel coûtaient trop cher face à un livreur humain. Chris ajoute que percevoir le trottoir est très difficile, et que le plus dur n'est pas le dernier kilomètre mais les 50 derniers pieds jusqu'à la porte.

> It's just a limitation of the situation.

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 53:47](https://www.youtube.com/watch?v=frqiUkjxAOE&t=3227s)

## Dimensionner et architecturer : simplicité, extensibilité, organisation

### Dimensionner pour le prochain ordre de grandeur, pas pour l'infini

*Steve Huynh · méthode*

À 1 000 utilisateurs, se demander ce qui casse à 10 000 et concevoir pour cela : un système bâti pour un futur qui n'arrive pas coûte du temps et de l'argent. À chaque conception, demander quel est le prochain niveau réaliste et ce qui casse précisément.

> World-class engineers scale for the next order of magnitude, not for infinity.

Source : [5 Things World Class Software Engineers Do That You Don’t, 7:09](https://www.youtube.com/watch?v=i8xSpSwm-90&t=429s)

### La valeur d'une solution dépend aussi de la façon dont elle passe dans l'organisation

*Demetri Spanos · critère*

Une conception d'API qui évite d'impliquer une autre équipe peut coûter 15 ms de latence mais permettre de livrer deux mois plus tôt, sans adhésion à obtenir. Les seniors ont là un gros avantage : un junior ne peut pas savoir qu'obtenir l'accord d'une équipe sera un désastre si cela n'aide la promotion de personne chez elle.

> a solution is not mainly technical, but it's how it will thread through the organization

Source : [How Engineers Become Invaluable (AI Can't Do This), 1:04:24](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=3864s)

### Choisir des pratiques de code qui résistent au turnover et aux écarts de niveau

*Demetri Spanos · conseil*

Dans une équipe commerciale, les gens partent (promotion, renvoi, meilleure offre) et le niveau est inégal : en embauchant 50 personnes on obtient forcément une dispersion. Des motifs faciles à reprendre par un développeur moyen sont préférables, même s'ils sont moins élégants en qualité interne.

> any any coding practice you adopt has to deal with the fact that there's going to be a spread of talent and there's going to be churn on the team.

Source : [How Engineers Become Invaluable (AI Can't Do This), 51:14](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=3074s)

### Extensibilité contre simplicité : les deux avaient raison et tort

*Steve Huynh · anecdote*

Steve penche pour l'extensible, qui coûte plus de temps et d'adhésion. Un senior principal avec qui il s'opposait lui disait qu'on ne sait pas où on sera dans un an ni sur quelles dimensions étendre, et qu'un objet trop générique finira par casser. Personne n'a la réponse définitive : c'est un pari à assumer.

> I tend to be on the extensible side, which tends to take more time and more buy-in and all of that stuff.

Source : [I Coached an AWS Engineer From Mid-Level to Senior (Live), 26:34](https://www.youtube.com/watch?v=v3Pn71WQmOI&t=1594s)

### Alterner entre le goût de l'artisanat et la livraison rapide selon le besoin métier

*Demetri Spanos · opinion*

Il a un mode où le code de qualité l'intéresse pour lui-même, et un mode où il faut sortir un tableau de bord avant la présentation aux investisseurs de la semaine suivante. Pour ses clients, c'est surtout le second.

> some dashboard out for the client because they have a presentation with their investors next week.

Source : [How Engineers Become Invaluable (AI Can't Do This), 49:04](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2944s)

### Les priorités d'ingénierie viennent du parcours de chacun

*Demetri Spanos · anecdote*

Son ami Casey vient du jeu vidéo, plus proche du côté créatif ; lui a fait de l'IA dans des entreprises traditionnelles et des start-up à capital-risque, avec d'autres priorités. Il explique leurs désaccords par là plutôt que par une erreur de l'un.

Source : [How Engineers Become Invaluable (AI Can't Do This), 49:36](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2976s)

### Investir tôt dans l'infrastructure pour ne jamais éteindre des incendies

*Tuomas Artman · exemple*

Linear a passé six mois sur un moteur de synchronisation avant tout produit, et anticipe ses goulots un à deux ans à l'avance. Chez Uber, une infrastructure bâclée rattrapée par la croissance a coûté deux ans d'incendies, des équipes épuisées, puis quatre ans de reconstruction sous charge. Le pari tenait à un marché déjà prouvé depuis 25 ans.

> we know when things will going to will will we break so we have plenty of time to figure these things out

Source : [Why Promotions Can Quietly Kill Great Engineers, 24:56](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1496s)

### Les systèmes d'un même type sont conceptuellement identiques

*Steve Huynh · opinion*

Commandes, recherche, paiement, vidéo, microservices : les détails changent, les motifs sont stables (un catalogue ingère, nettoie, rapproche, fusionne ; un paiement valide, autorise, exécute, gère les échecs). En changeant d'équipe chez Amazon, il ne repartait pas de zéro : il apprenait les noms locaux.

> The details, the details are always different.

Source : [If You Want To Learn Faster Than 99% of People Just Copy Me (From A Principal At Amazon), 8:19](https://www.youtube.com/watch?v=eawHgYNFn3Q&t=499s)

### Le problème imaginaire : une échelle qu'on n'aura jamais

*Steve Huynh · exemple*

Une équipe voulait passer des mois sur des schémas infiniment extensibles et un basculement multirégion pour des milliers de requêtes par seconde alors qu'elle n'en avait pas une. Il fallait lancer une nouvelle région avec quelques fonctions. Au lieu de parler de bricolage, il a fait préciser quelle dimension devait réellement passer à l'échelle.

> a version of the wrong problem I saw constantly at Amazon is the imaginary problem.

Source : [5 Things World Class Software Engineers Do That You Don’t, 6:36](https://www.youtube.com/watch?v=i8xSpSwm-90&t=396s)

### Ne pas sur-ingénierer un outil interne

*Steve Huynh · exemple*

Exemple de ce qu'il ne faut pas faire : un outil d'administration pour redémarrer ses serveurs avec 17 couches de tests, une belle interface et un déploiement dans trois régions, alors qu'un script sur son poste aurait suffi en 10 minutes. Tout traiter au niveau mondial donne des rendements décroissants et gaspille de l'argent.

> it's just a waste of money like you're throwing it in the garbage

Source : [Why This Amazon Director Walked Away From Everything at 42 | Dave Anderson, 18:48](https://www.youtube.com/watch?v=AJq-bo9tSCs&t=1128s)

### Jawbone : miser toute l'entreprise sur une porte à sens unique

*Steve Huynh · anecdote*

Valorisée 4 milliards grâce aux casques et enceintes Bluetooth, Jawbone a tout misé sur les bracelets connectés : manque de tests, rappel à 100 millions, qualité et marges faibles, puis Apple Watch. Amazon fait plutôt beaucoup de petits paris, laisse mourir les échecs et double sur les succès.

> their big bet on wearables sunk the company they bet the farm on creating a new category

Source : [I Quit My $650k Job After Learning These 4 Things About Money, 7:43](https://www.youtube.com/watch?v=AIs9mQaerZE&t=463s)

### Étendre un framework sans dépendre de la source de données

*Aaron · exemple*

Aaron devait résoudre trois problèmes : un format de jeu de données indépendant du stockage et prenant le multimodal, une abstraction de l'inférence pour brancher d'autres endpoints et clients (dont un endpoint de production en streaming), et une refonte du flux de données. Les scientifiques voulaient évaluer plusieurs jeux de données et modèles.

> I had like three problems to solve. Had to generalize the data set format to be agnostic to where the data set's stored

Source : [I Coached an AWS Engineer From Mid-Level to Senior (Live), 17:42](https://www.youtube.com/watch?v=v3Pn71WQmOI&t=1062s)

### Choisir S3 file mode plutôt que FSx ou un découpage maison

*Aaron · exemple*

Pour charger des données volumineuses dans un job SageMaker, Aaron a comparé son propre algorithme de téléchargement par morceaux, FSx for Lustre (puissant mais cher) et S3 file mode. Il a retenu ce dernier : moins cher, performance suffisante, aucun code de découpage à maintenir. Il a ensuite rédigé un document et transmis la méthode.

> Ended up going with S3 file mode just cuz it was cheaper than FSx. We didn't need the performance there and we didn't have to write our own algorithm.

Source : [I Coached an AWS Engineer From Mid-Level to Senior (Live), 19:26](https://www.youtube.com/watch?v=v3Pn71WQmOI&t=1166s)

### EC2 est né de la religion des API : mettre une API devant l'infrastructure

*Chris Brown · anecdote*

EC2 est venu d'un petit groupe d'ingénieurs qui jouaient à « et si », au moment où Amazon venait d'adopter l'architecture orientée services. Mettre une API devant l'infrastructure permettait de résoudre deux problèmes à la fois. Les deux premières années ou plus ont été développées dans un petit bureau au Cap, avec peu de contact avec les dirigeants de Seattle.

> So it's kind of natural to say, "Well, what if we could put an API in front of infrastructure and solve two problems at once?"

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 13:12](https://www.youtube.com/watch?v=frqiUkjxAOE&t=792s)

## Mener un projet : ambiguïté, périmètre, délais, marge

### Distinguer travail difficile et travail complexe

*Steve Huynh · méthode*

Difficile : on sait quoi faire, c'est long, et travailler plus aide. Complexe : on ne sait pas par où commencer, et travailler plus aggrave les choses. Il faut alors d'abord lever l'ambiguïté pour obtenir une liste de choses qu'on sait faire.

> If your work is challenging, but you know exactly what to do to complete it, that's called difficult work.

Source : [Once You Understand This, You'll Stop Working Hard, 10:24](https://www.youtube.com/watch?v=Ocr0bdB1d9M&t=624s)

### Projet en retard : les trois leviers sont le périmètre, les moyens et la date

*Steve Huynh · méthode*

Face à une échéance en danger il n'y a que trois leviers : couper le périmètre, ajouter des personnes et des ressources, ou déplacer la date. C'est de la gestion de projet de base attendue d'un senior. Les ressources ajoutées ont un temps de montée en compétence ; si elles n'arrivent pas à temps et que la date est fixe, il ne reste que le périmètre : demander ce qui est vraiment indispensable et ce qui peut suivre juste après en « fast follow ». Un bon chef de projet est proactif, annonce franchement quels leviers il actionne et jusqu'où, et se sert du calendrier pour déterminer la date de lancement. Un mauvais n'en bouge aucun et utilise une date agressive pour faire travailler les gens, ce qui épuise et fait fuir.

> if you can't add resources in time and you can't move the date, the only thing is to cut scope

> you can only do a combination of three things you can cut scope you can add more people and resources to the project or you can move the date

> you can cut scope you can add more people and resources to the project or you can move the date

Sources : [I Coached an AWS Engineer Senior to Staff (Live), 39:25](https://www.youtube.com/watch?v=QbFgSk70Or0&t=2365s) ; [How To Deal With Toxic Coworkers, 6:37](https://www.youtube.com/watch?v=gd_q_evF6QI&t=397s) ; [What Makes A Great Product Manager?, 0:39](https://www.youtube.com/watch?v=sglsqMSHkeA&t=39s)

### Les estimations convergent en développement logiciel, pas en recherche.

*Steve Huynh · opinion*

En développement, avec la pratique, l'écart entre estimation et réel se resserre. En recherche, on ne sait jamais quand viendra la prochaine percée. Expliquer cette différence peut éclairer pourquoi l'estimation est difficile pour quelqu'un qui vient de la science.

> Software development like you do enough software and then you get a good like over time your estimate and the actual should converge.

Source : [I Coached an Amazon Engineer From Mid-Level to Senior (Live), 1:03:47](https://www.youtube.com/watch?v=2_HxguGi3Ek&t=3827s)

### Prévoir de la marge (slack) et planifier à rebours d'une date fixe

*David Markley · méthode*

Sans marge, chaque échec devient une crise : on coupe des fonctions ou la QA, ou on prend les soirs et week-ends. Pour une date fixe (les JO), planification à rebours : partir de la date, lister ce qu'il faut faire sur 6 à 12 mois et réserver 2 mois de durcissement à la fin. Cette réserve absorbe les nouvelles idées produit et les retards d'autres équipes ; il faut aussi savoir dire non. Ce n'est pas gonfler les estimations : trop de marge est du gaspillage.

> it's really important to have slack because otherwise any failure immediately becomes a crisis.

> we backwards plan from, you know, 6 months to a year beforehand

Sources : [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 53:53](https://www.youtube.com/watch?v=RhGbvprFzGw&t=3233s) ; [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 53:53](https://www.youtube.com/watch?v=RhGbvprFzGw&t=3233s)

### La marge sert surtout à grande échelle

*David Markley · opinion*

Amazon refuse le mot pour pousser à livrer, et David comprend. Mais plus l'effort est grand et les composants à coordonner nombreux, plus il faut de marge ; pour une seule two-pizza team elle a peu de sens.

> the larger the effort, the more you need slack.

Source : [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 1:01:32](https://www.youtube.com/watch?v=RhGbvprFzGw&t=3692s)

### L'inversion récursive pour démarrer quand on est bloqué

*Steve Huynh · méthode*

Au lieu de « comment faire ? », demandez « comment être sûr de ne pas le faire ? », puis inversez chaque réponse pour obtenir les premières étapes, et répétez. Exemple : pour perdre du poids, « comment grossir ? » (malbouffe, manger à toute heure, ne pas compter). Il l'a utilisé avec un client qui n'avait rien à présenter à une revue de direction, en partant de « qu'est-ce qui serait ennuyeux ? ».

> The quintessential example is I don't know how to lose weight, so you invert.

Source : [Things You Should Never Say at Work (Top 1% Career Advice), 3:49](https://www.youtube.com/watch?v=q5oD3hxNTn8&t=229s)

### Livrer vite en contrôlant le périmètre, sans sacrifier la qualité

*Kun Chen · méthode*

Commencer de façon très rudimentaire avec les briques existantes, ne pas réinventer la roue ni passer 2 semaines sur un détail intéressant mais peu utile. Livrer quelque chose d'utile rapidement et recueillir des retours.

> I typically start very scrappy, use whatever existing building blocks that already there

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 14:51](https://www.youtube.com/watch?v=q3ca41YIZjc&t=891s)

### Montrer une première version à quelques personnes et itérer

*Kun Chen · méthode*

Pour son outil, il a construit une première version, l'a montrée à quelques personnes, a recueilli ce qui était utile ou à changer, puis a fait plusieurs itérations. Parfois le retour est que ce n'est pas si utile qu'on l'espérait.

> I built the first version, I showed it to a few people and those people gave me some feedback

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 15:57](https://www.youtube.com/watch?v=q3ca41YIZjc&t=957s)

### Utiliser l'IA pour prototyper les projets juste sous la ligne

*Demetri Spanos · méthode*

Après s'être engagé sur les 10 priorités, prototyper les projets 11, 12 et 13 pour voir si cela change la décision. L'IA fait monter d'un cran chaque stade : une discussion de café devient une ébauche cliquable, l'ébauche un prototype, le prototype un pilier avec des fonctions annexes. Cela repousse jusqu'où l'on capte de la valeur dans la liste avec les mêmes personnes.

> we're going to build prototypes of 11, 12, and 13 just to see whether that changes our minds

Source : [What Senior Engineers Are Actually Doing About AI, 1:08:55](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=4135s)

### Le research spike : du code jetable pour comprendre

*Steve Huynh · méthode*

Pour une facturation récurrente avec un fournisseur mal documenté, il n'a écrit aucun code de production pendant deux semaines, seulement un prototype jetable pour faire passer un paiement test en sandbox. Il l'a supprimé puis a écrit l'intégration avec tests en 4 heures. Le critère : si vous ne pouvez pas l'expliquer à un junior, vous n'êtes pas prêt à écrire du code de production.

> The goal is to write trash code that proves that you understand how the system works.

Source : [Shipping Faster Without Working Harder (Here’s How), 7:43](https://www.youtube.com/watch?v=gZv6QSUZNQg&t=463s)

### Coder contre une API qui n'existe pas encore

*Steve Huynh · exemple*

Au lieu d'attendre le document de conception de l'autre équipe, il a écrit le client en définissant le contrat voulu et l'a exécuté. L'API livrée différait un peu, petits ajustements, mais son code a révélé des problèmes le jour même de la mise en ligne. Environ deux semaines gagnées.

> I wrote the client code assuming the API already existed. I defined the contract that I wanted and I tried to run it.

Source : [Shipping Faster Without Working Harder (Here’s How), 3:50](https://www.youtube.com/watch?v=gZv6QSUZNQg&t=230s)

### Le durcissement a évité à son équipe les nuits d'astreinte

*David Markley · anecdote*

Grâce au temps passé à renforcer le code, son équipe n'était pas celle debout à 2 h du matin et pouvait se consacrer à plus de fonctionnalités.

> we were not the team that had to be up at 2:00 a.m. all the time.

Source : [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 1:02:06](https://www.youtube.com/watch?v=RhGbvprFzGw&t=3726s)

### Junior, il a empiré un traitement par lots en y mettant plus d'heures

*Steve Huynh · anecdote*

Il devait gérer les échecs : lot entier mauvais, un élément qui échoue, réessayer tout ou un seul avec suivi de l'état partiel. Chaque cas traité en révélait deux, et le résultat livré se contentait d'arrêter et d'alerter un humain. Il a fallu une approche entièrement différente.

> When a batch had trouble, it just stopped and alerted a human.

Source : [Once You Understand This, You'll Stop Working Hard, 11:33](https://www.youtube.com/watch?v=Ocr0bdB1d9M&t=693s)

### Sur un projet de deux ans, il a tenu plusieurs rôles à la fois

*Ahmed · anecdote*

Ahmed y a été ingénieur senior, tech lead et chef de projet en appui, en lien avec un product manager technique pour aligner les autres équipes dont il dépendait. Ce cumul de rôles est ce qui lui fait choisir ce projet comme sa plus belle histoire.

> I had to play multiple roles.

Source : [I Coached an AWS Engineer Senior to Staff (Live), 42:41](https://www.youtube.com/watch?v=QbFgSk70Or0&t=2561s)

## Conception, revues et responsabilités d'ingénieur

### Produire un excellent document de conception en deux à trois semaines

*Steve Huynh · exemple*

Pour progresser en system design, prendre la tête d'un document de conception important et le faire relire par des seniors et des principals. Avec 2 à 4 heures par jour : étudier les systèmes et concepts voisins, trouver des exemples de documents bien écrits par d'autres, faire relire des brouillons par son équipe et intégrer les retours. Cela donne un excellent document en deux à trois semaines, à condition de ne pas réencombrer son agenda.

> if you spend two to four hours a day on it by doing research on related systems and concepts finding examples of well-written documents by others

Source : [How I Have Time For Everything (From A Principal At Amazon), 6:07](https://www.youtube.com/watch?v=c3pzcV9yi24&t=367s)

### Les équipes échouent rarement à cause d'un code mal écrit

*Dave Anderson · opinion*

Quand il y a un problème de code, il vient le plus souvent d'une mauvaise conception ou de mauvaises exigences. Le manager doit comprendre le plan et les designs, pas écrire le code. En 12 ans, il n'a regardé qu'une seule revue de code de ses équipes, hors stagiaires, et pour plaisanter.

> I think teams almost never fail anywhere because their code was written poorly.

Source : [Why This Amazon Director Walked Away From Everything at 42 | Dave Anderson, 21:34](https://www.youtube.com/watch?v=AJq-bo9tSCs&t=1294s)

### Faire revoir le design en phase de conception, au pire avant le lancement

*David Markley · conseil*

La revue devrait avoir lieu avant le travail ; en pratique David en a vu souvent deux semaines avant la livraison. On peut faire les deux : une revue au début, puis une avant le lancement, assez tôt pour évaluer ce qui peut casser.

> really should be doing that in the design phase

Source : [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 14:43](https://www.youtube.com/watch?v=RhGbvprFzGw&t=883s)

### Apprendre le style de la maison : votre changement doit se fondre dans les autres

*Steve Huynh · conseil*

Comme un cabinet d'avocats a sa façon de rédiger, une équipe a ses étapes, sa façon de tester et de déployer. Un code qui passe les tests mais saute ces étapes est renvoyé, et l'équipe vous impute l'incompréhension. L'IA s'adapte mal à ces habitudes.

> you want your change to be indistinguishable from all of the other changes that are there.

Source : [If You're Worried About Layoffs in 2027, Watch This, 10:00](https://www.youtube.com/watch?v=7jKH8ROESz0&t=600s)

### Approuver une PR, c'est y mettre son nom

*Steve Huynh · opinion*

La revue de code répartit la responsabilité ; un tampon automatique signe du code non lu. Seul un humain peut juger si le changement convient au système et résout le vrai problème du client. Les agents accélèrent l'écriture mais la revue ne suit pas.

> So a rubber stamp just puts your name on code that you didn't read.

Source : [5 Things World Class Software Engineers Do That You Don’t, 10:27](https://www.youtube.com/watch?v=i8xSpSwm-90&t=627s)

### Ignorer les conseils d'un principal, puis invoquer son approbation

*David Markley · anecdote*

David a vu des équipes revenir seulement quand ça tourne mal, en disant « tu avais validé », alors qu'elles n'avaient pas fermé la boucle ni appliqué les suggestions. Le principal doit alors se défendre.

> usually it ends up being, I gave you the feedback, you didn't close the loop.

Source : [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 15:15](https://www.youtube.com/watch?v=RhGbvprFzGw&t=915s)

### Sécuriser son système ne suffit pas : vérifier aussi les équipes dépendantes

*David Markley · anecdote*

Après la question sur la montée en charge, l'équipe a protégé ses propres systèmes mais n'a pas travaillé avec les autres équipes pour éviter que les leurs tombent. David le reconnaît comme un raté.

> What we didn't do bluntly was work with the other teams to make sure that their systems didn't fail.

Source : [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 29:06](https://www.youtube.com/watch?v=RhGbvprFzGw&t=1746s)

### Dans les grandes entreprises, la spécialisation dilue l'impact individuel

*Steve Huynh · opinion*

On ne travaille plus sur l'application mais, par exemple, sur son démarrage pour gagner 100 ms, au prix d'un travail énorme. Il devient difficile de montrer son impact propre.

> it's a tiny piece of a much broader thing that you're giving out to folks.

Source : [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 24:30](https://www.youtube.com/watch?v=LLUldqkvS6g&t=1470s)

### Le logiciel n'a pas de titre d'ingénieur avec responsabilité légale

*Chris Brown · opinion*

En ingénierie physique, « principal engineer » est un titre sous licence : il faut de l'expérience, des examens, et on signe les plans en engageant sa responsabilité. Le logiciel n'a jamais eu cela ; chez Amazon, on plaisantait sur le tampon « approuvé par un principal ».

> our side of the industry has never really had that.

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 26:19](https://www.youtube.com/watch?v=frqiUkjxAOE&t=1579s)

## Fondamentaux, qualité du code et performance

### Comprendre au moins un niveau sous celui où l'on travaille

*Demetri Spanos · méthode, conseil*

L'intuition sur le comportement d'un système vient d'une compréhension située au moins un niveau sous celui où l'on travaille. En Python, cela veut dire connaître le comportement de l'interpréteur, les structures de données natives, la consommation mémoire d'un dict face à une liste. Cette intuition sert surtout là où l'effet d'un choix (réécrire en Go ou Rust) est impossible à mesurer strictement.

> that's coming from you having an understanding that's at least one level below wherever you're working.

> that's coming from you having an understanding that's at least one level below wherever you're working.

Sources : [What Senior Engineers Are Actually Doing About AI, 9:54](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=594s) ; [Do Engineers Actually Need to Understand AI Code?, 2:12](https://www.youtube.com/watch?v=UqXg5l-8VZY&t=132s)

### Un bon programmeur se reconnaît à ce qu'il refuse de laisser passer ce qu'il ne comprend pas

*Casey Muratori · critère*

Muratori regarde si la personne remarque les détails, bute sur une explication insatisfaisante et ne se contente pas de la case cochée pour passer la revue de code : elle veut savoir si le code est vraiment bon et comment il marche. Même pas encore forte, une telle personne a de bonnes chances de le devenir, car ne jamais rien laisser glisser crée une boucle de progrès. La plupart veulent juste finir ou impressionner.

> they're gonna have that feedback loop of never letting it slide. And when you never let it slide, you just get better and better and better

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 18:51](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1131s)

### Savoir comment son code s'exécute sur le CPU, au minimum

*Casey Muratori · conseil*

Pour aborder un problème de programmation, il faut au minimum savoir comment le code écrit sera exécuté par le processeur. Aujourd'hui quelques mauvaises décisions ou habitudes suffisent à rendre un logiciel horriblement lent : il existe des falaises de performance dans lesquelles il est facile de tomber.

> at a minimum you have to be aware of how what you are writing will be executed on the CPU

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 23:52](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1432s)

### De petits changements de raisonnement évitent les pertes de performance sans travail en plus

*Casey Muratori · conseil*

Une fonction catastrophique en dispatch dynamique, surtout dans une boucle, devient correcte en dispatch statique. Les programmeurs n'ont pas forcément à travailler beaucoup plus : il leur suffit de connaître la différence.

> they don't necessarily have to do a tremendous amount more work. They just have to know the difference between those.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 26:37](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1597s)

### Les règles « clean code » (petites fonctions, polymorphisme) peuvent empêcher le compilateur d'optimiser

*Casey Muratori · opinion*

Le coût d'une fonction virtuelle seule est faible si le CPU prédit le branchement. Le problème vient de l'accumulation : petites méthodes, getters et setters virtuels et liaison tardive atomisent le code, et le compilateur ne peut plus réduire toute la pile à une opération simple. Passer au dispatch statique, où le type est connu, rend le même code rapide, surtout dans une boucle, sans beaucoup plus de travail. Muratori précise qu'il ne défend pas le code bâclé ni le refus des couches.

> they atomize the code up so that the compiler can't look at that whole thing

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 25:33](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1533s)

### Le but est un bon logiciel, pas une étiquette « clean code »

*Casey Muratori · opinion*

Il accepte les couches et ne conteste pas ce que chacun appelle code propre, qui peut coïncider avec ce qu'il trouve bon. Sa critique vise certaines règles canonisées sous le nom de « clean code », dont il juge une partie mal fondée.

> I mean, the easiest way to say it is I want good software to the extent that we can figure out how to do it.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 22:46](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1366s)

### À grande échelle, gagner 2 à 3 % de performance représente de l'argent réel

*Steve Huynh · opinion*

Faute de temps, on préférait souvent augmenter la dépense AWS et passer à l'échelle horizontalement. Pourtant le profilage révèle des gains (dépendances à retirer, nombre de threads, écriture des logs) qui, sur de grandes flottes, valent cher. Chez les équipes publicité d'Amazon, une requête non traitée dans le budget de latence est un revenu perdu.

> save like a marginal 2 to 3% on performance

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 48:01](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2881s)

### Faire profiler par l'agent et garder la décision

*Arjay McCandless · conseil*

Beaucoup de développeurs hésitaient à faire du profilage poussé. L'agent peut installer les outils d'observabilité, trouver ce qui consomme du CPU et donner les résultats de haut niveau ; le développeur décide quoi faire.

> it'll just give you the high-level results and you as a developer can make the decisions around that

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 47:27](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2847s)

### Juniors : être très bon dans son métier en construisant beaucoup

*Kun Chen · conseil*

Les conseils diffèrent entre junior, intermédiaire et senior. Pour un junior, la base de tout est d'être bon : construire beaucoup de choses qui intéressent et amusent.

> be really good at what you do. It's very important. That's the foundation of everything else.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 51:02](https://www.youtube.com/watch?v=q3ca41YIZjc&t=3062s)

### Viser une exécution au 90e percentile au lieu de cocher la tâche

*Steve Huynh · conseil*

Dans une grande entreprise on travaille sur une toute petite surface (gagner 10 ms au chargement d'Instagram Android) qui exige de comprendre à fond. Steve suggère d'en faire un jeu, de savoir à quoi ressemble une implémentation au 90e percentile (54:19) et de la viser.

> Instead of thinking of like a task as this sort of checkbox that you get done.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 54:19](https://www.youtube.com/watch?v=q3ca41YIZjc&t=3259s)

### Une corvée signale quelque chose à comprendre ou à supprimer

*Casey Muratori · méthode*

Pour lui, 99 % des peines du développement logiciel sont auto-infligées, comme 17 gestionnaires de paquets qui cassent tous les cinq jours. Plutôt que de les faire automatiser par une IA, s'en débarrasser ; et si le langage C gêne, se demander pourquoi et concevoir mieux.

> like 99% of it's self-inflicted.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:22:37](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4957s)

### La performance est à nouveau un sujet dont on parle

*Casey Muratori · opinion*

Cinq ans plus tôt, il l'aurait désignée comme le sujet le plus sous-estimé ; il juge que cette bataille est en train d'être gagnée parce que beaucoup de gens en parlent désormais.

> 5 years ago, I would have said performance, but I think we've actually been sort of winning that war.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 47:03](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2823s)

### Programmer était devenu pénible avant l'IA

*Steve Yegge · opinion*

On accomplit beaucoup plus qu'avant, mais obtenir une chose basique demande bien plus de travail : monter une application web implique une foule de frameworks et de dépendances concurrentes.

> the amount of work that you have to do to get something basic done today is much higher

Source : [Vibe Coding Is The Only Future - Steve Yegge, 46:17](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2777s)

### Compresser un index de 9 Go à 400 Mo en regardant les données

*Kun Chen · exemple*

La mémoire des machines était limitée et l'agrandir coûtait cher. En analysant les données, il a vu par exemple beaucoup de bits utilisés pour des nombres jamais supérieurs à 256, et a compressé massivement.

> The way I solved it was by like looking at the data that is being loaded and identifying patterns

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 21:01](https://www.youtube.com/watch?v=q3ca41YIZjc&t=1261s)

### Sièges isolés invendables : un problème de fragmentation comme en allocation mémoire

*Steve Huynh · exemple*

Des ventes laissent des sièges seuls que personne ne veut, alors que les clients demandent des places contiguës. Après recherche, Steve l'a rapproché de malloc : la fragmentation n'est pas un problème résolu, elle dépend de la fréquence et de la taille des demandes. Amener soi-même un tel problème montre la profondeur en entretien.

> it's very similar to Maloc.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 39:49](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2389s)

### L'agent rate encore certaines bonnes pratiques récentes : il faut garder un œil de haut niveau

*Arjay McCandless · exemple*

Deux cas vécus : trop de workers par rapport aux cœurs, avec des performances FastAPI mauvaises (l'agent l'a ensuite profilé et trouvé), et une API Java sans virtual threads, pourtant très importants avec Spring Boot moderne. Il suppose que l'entraînement sur du code ancien fait manquer des pratiques vieilles de deux à trois ans.

> there's still some stuff like that, especially with newer features of older frameworks

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 16:43](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=1003s)

### Rust ne remplacera pas C et C++, et pas de retour massif à la performance

*Casey Muratori · opinion*

Jeu de pronostics : C et C++ resteront (COBOL tourne encore), les éléments de jeux vidéo générés par IA augmenteront sans forcément plaire, et le retour en masse de la programmation axée performance n'aura pas lieu, même s'il le souhaiterait.

> I think it's pretty hard to replace C and C++

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:18:44](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4724s)

## Déboguer et diagnostiquer

### Un problème bien défini est résolu à 80 %.

*Steve Huynh · opinion*

Une fois passé d'inconnues inconnues à des inconnues connues (ici un comportement non documenté quand un ensemble vide est renvoyé), on peut demander à la communauté d'experts de l'entreprise comment le résoudre. Dans une histoire d'entretien, c'est un parcours valable : trouver la cause sans savoir la corriger, puis mobiliser les bonnes personnes.

> I think the reality is that like a problem defined is 80% solved.

Source : [I Coached an Amazon Engineer From Mid-Level to Senior (Live), 43:19](https://www.youtube.com/watch?v=2_HxguGi3Ek&t=2599s)

### Le débogage est très sous-estimé

*Steve Yegge · opinion*

Les nouvelles générations utilisent des print plutôt que des débogueurs, qui marchent parfois mieux.

> the newer generation, they don't use debuggers. They use print statements.

Source : [Vibe Coding Is The Only Future - Steve Yegge, 49:00](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2940s)

### En se détachant du code, il faudra mieux trianguler pour trouver les bugs

*Steve Yegge · conseil*

Certains sont des détectives capables de simuler l'exécution dans leur tête. Plus on s'éloigne du code, plus cette compétence de localisation des bugs devra s'améliorer.

> as you become more and more detached from the code, you're going to have to get better and better and better triangulation skills

Source : [Vibe Coding Is The Only Future - Steve Yegge, 50:04](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=3004s)

### Changer cinq choses à la fois : la panne disparaît et personne ne sait pourquoi

*Steve Huynh · anecdote*

En astreinte chez Amazon, les juniors essayaient cinq choses d'un coup, et la personne alertée ensuite recommençait. Même travers aujourd'hui quand on colle des erreurs dans une IA et accepte un lot de modifications.

> Keep doing that over and over and the error clears, but no one knows what cleared it or if something else broke the process.

Source : [If You're Worried About Layoffs in 2027, Watch This, 5:37](https://www.youtube.com/watch?v=7jKH8ROESz0&t=337s)

### Résultat de l'enquête de Drew : des paramètres par défaut mal réglés, corrigés, ont donné un gain de 20x et une publication.

*Drew · exemple*

Une requête sans données dans un nouveau pays recevait des résultats génériques mal reclassés par une étape de super ranking. Il a lu un article sur la divergence KL pour transférer un signal d'une distribution existante, puis a réglé les paramètres par défaut : environ 20 fois plus de problèmes résolus, y compris non signalés, méthode réutilisée dans d'autres pays.

> we had like a 20x improvement of like the problems that we ended up solving

Source : [I Coached an Amazon Engineer From Mid-Level to Senior (Live), 32:59](https://www.youtube.com/watch?v=2_HxguGi3Ek&t=1979s)

## Qualité produit et zéro bug

### Sur un marché occupé, la seule stratégie est la qualité

*Tuomas Artman · opinion*

Face à des centaines de concurrents et au coût de migration (intégrations à refaire), il faut un produit non pas un peu meilleur mais dix fois meilleur, au point que les clients aient peur de rater quelque chose. La qualité couvre le produit, le design et l'interaction.

> The only way for us to win is quality. Build a product that is just simply better.

Source : [Why Promotions Can Quietly Kill Great Engineers, 26:02](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1562s)

### La culture de la qualité ne s'ajoute pas après coup

*Tuomas Artman · opinion*

Quand le produit entre sur un marché existant, le produit minimum doit déjà être assez bon pour qu'on migre. Une entreprise ne peut pas devenir soucieuse de qualité facilement avec des centaines d'ingénieurs qui ne le sont pas : il faut recruter pour cela dès le départ.

> It's hard to do after the fact. You have to hire for that.

Source : [Why Promotions Can Quietly Kill Great Engineers, 28:15](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1695s)

### Politique zéro bug : solder la dette une fois puis corriger immédiatement

*Tuomas Artman · méthode*

Les bugs apparaissent à rythme constant : les corriger aussi vite qu'ils arrivent avec un gros stock coûte autant que les corriger sans stock. Linear a passé trois à quatre semaines à ne faire que des bugs, puis tient zéro. Chaque bug entrant devient priorité absolue, ce qui pousse à mieux tester.

> isn't it better to pay a bit up front and the cost isn't really that high to just decrease that bug count to zero

Source : [Why Promotions Can Quietly Kill Great Engineers, 29:53](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1793s)

### Ce qui est dur n'est pas le suivi de tickets mais la gestion de projet

*Tuomas Artman · opinion*

Un suivi de tickets se « vibe code ». La difficulté est la masse de fonctionnalités, la circulation des données et les nombreuses intégrations (Salesforce, Intercom, suivi de bugs) qui transforment les retours clients en projets et en tickets exploitables.

> You certainly can vibe code an issue tracker that you can do. Um but linear is not an issue tracker anymore.

Source : [Why Promotions Can Quietly Kill Great Engineers, 31:00](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1860s)

### Un bug corrigé en 12 heures émerveille le client

*Tuomas Artman · chiffre*

Quand un client signale un bug et reçoit 12 heures plus tard un courriel disant de rafraîchir, il est enchanté, et cela fait partie de la qualité du produit.

> when they report a bug and you know 12 hours later that bug is fixed

Source : [Why Promotions Can Quietly Kill Great Engineers, 30:26](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=1826s)

## Dette technique, migrations, réécritures et déploiement continu

### Une API mal conçue avec 150 clients : le coût réel est la migration

*Arjay McCandless · anecdote*

Une V2 incompatible n'apporte ses gains que lorsqu'on peut retirer l'ancienne version, donc quand tous les clients ont migré. C'est ce blocage qui figeait la dette, pas l'écriture de la nouvelle API.

> it was a poorly designed API.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 38:41](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2321s)

### Migrer une base avec des utilisateurs actifs en plusieurs phases, sans coupure

*Arjay McCandless · méthode*

La réponse dépend du nombre d'utilisateurs actifs, mais une minute d'indisponibilité reste très grave. Il ferait deux ou trois phases : les deux bases en parallèle, vérification que les données sont synchronisées, puis bascule.

> A minute of downtime is terrible, right?

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 36:59](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2219s)

### Conserver l'ancienne base après une migration et ne la supprimer qu'à la main

*Arjay McCandless · conseil*

L'agent a gardé la table DynamoDB et l'a réglée pour ne pas être supprimée. La suppression se fait ensuite volontairement dans la console, en tapant le nom de la table. Steve juge la pratique saine.

> It mentioned it kept the DynamoDB table and it's set to not delete.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 45:15](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2715s)

### Reconstruire un système critique cache des pièges

*Aneesh Chopra · opinion*

Écosystèmes tiers, services professionnels, comportements d'exécution dont dépend l'entreprise et que seul un ingénieur isolé connaît depuis 20 ans : un agent de code les devine très mal. Pourquoi s'y risquer ?

> Very hard to kind of infer all of those things with a coding agent, and why would you do it?

Source : [The New Career Map for Software Engineers, 29:45](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1785s)

### Sans CI/CD, une organisation est condamnée à l'ère des agents

*Arjay McCandless · opinion*

Avec la vitesse de développement actuelle, ne pas déployer en continu empile les fonctionnalités : après deux jours, on livre 100 changements d'un coup en cascade, ce qui n'est pas tenable. La CI/CD est aussi un prérequis pour les migrations automatisées à grande échelle.

> CICD is a must have. If you don't have it in your org, you're cooked.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 40:22](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2422s)

### La dette technique restera-t-elle un sujet quand le produit se plaint de la lenteur ?

*Steve Huynh · question*

Steve objecte que « nous avons accumulé de la dette » n'est pas une bonne réponse à un product manager qui demande pourquoi on n'avance pas plus vite, et demande si on pourrait faire planifier et rembourser cette dette par l'IA pendant qu'on dort. Arjay le pense.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 37:34](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2254s)

### La sortie d'Oracle chez Amazon a été très douloureuse

*Steve Huynh · anecdote*

Amazon, client emblématique d'Oracle, a mené un programme de plusieurs années pour s'en libérer, avec de très nombreuses bases à migrer sans perte de données ni casse en production. C'est selon eux un excellent cas d'usage pour les agents de code.

> we at Amazon there was a multi-year very painful

Source : [The New Career Map for Software Engineers, 31:26](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1886s)

### Vendre la CD à des VP avec le seul argument de l'hygiène était difficile

*Steve Huynh · anecdote*

Steve portait le déploiement continu sur des milliers de pipelines chez Prime Video. Les VP demandaient ce que l'investissement rapportait face à de nouvelles fonctionnalités, et il n'avait guère mieux que « c'est hygiénique et ça permettra de passer à l'échelle ». Il constate que l'agentique pousse maintenant tout le monde vers la CI/CD.

> I didn't really have a good answer other than like it's the hygienic thing to do.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 39:46](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2386s)

## Fiabilité, exploitation et incidents

### Les gros incidents viennent de plusieurs failles alignées ; la vraie faute est de ne pas apprendre

*Steve Huynh · opinion*

Ils ont rarement une seule personne ou erreur pour cause : c'est le modèle des trous du gruyère. Dans un système complexe les erreurs sont inévitables, et chaque incident est une occasion de rendre systèmes, processus et équipes plus robustes, ce que permet la culture sans blâme d'Amazon.

> they're usually the result of multiple small gaps in the system lining up perfectly

Source : [Two Pieces of Code That Nearly Got Me Fired From Amazon (Principal Engineer), 12:50](https://www.youtube.com/watch?v=IwFYaDuiqsk&t=770s)

### Les systèmes distribués restent difficiles : les pannes de GitHub viennent d'une charge multipliée

*Invité (nom inconnu) ; Arjay McCandless · opinion*

La disponibilité et les systèmes distribués ne sont pas résolus comme le code : quantités de données à transférer, réseau, machines qui doivent se comporter de la même façon. C'est pourquoi les rares ingénieurs en systèmes distribués sont très bien payés. Les volumes de dépôts, commits et pushes ont explosé : chez Amazon, un commit par jour plaçait Arjay dans le top 5 % de son organisation, il en fait aujourd'hui 30 à 40 par jour. GitHub n'a pas été conçu pour ça, et il ne croit pas que ses développeurs livrent du slop. Face à un changement d'un ordre de grandeur, les équipes travaillent à multiplier par 10 leur capacité avec des ressources de calcul parfois limitées. L'invité pense que GitHub survivra, mais que des concurrents émergeront.

> there's a reason why people with the title distributed systems engineer, which is few, but are very well compensated. (Invité (nom inconnu))

> I think they're working very very hard to 10x their scalability (Invité (nom inconnu))

> availability is and distributed systems on the whole are still a very complex beast. (Arjay McCandless)

Sources : [Why hasn't AI availability been solved yet?, 0:00](https://www.youtube.com/watch?v=4mq9Atkh_h8&t=0s) ; [Why hasn't AI availability been solved yet?, 1:06](https://www.youtube.com/watch?v=4mq9Atkh_h8&t=66s) ; [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:30:37](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=5437s)

### Les pannes viennent d'abord de la conception des systèmes

*Kun Chen · opinion*

Les organisations purement humaines (Facebook, AWS) tombaient aussi. L'IA amplifie peut-être les faiblesses mais n'en est pas la cause ; limiter le rayon d'impact, feature flags et tests A/B avant un déploiement à grande échelle (1:27:18).

> I think it's really uh about how we establish our systems in a way where these outages and blast radius can be minimized.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:26:46](https://www.youtube.com/watch?v=q3ca41YIZjc&t=5206s)

### Une commande empoisonnée aurait pu être arrêtée à cinq endroits

*Steve Huynh · méthode*

Validation des entrées (front et back) et limites de quantité ; file de lettres mortes pour les messages qui échouent trop ; limites mémoire et circuit breakers avec redémarrage automatique ; véritable environnement de test ; isolation du service (partitionner la flotte pour que la moitié des commandes passe, ce qui permet aussi de retrouver la fautive par dichotomie). Chaque équipe a pris sa part sans accuser.

> we identified at least five different places where this could have been prevented

Source : [Two Pieces of Code That Nearly Got Me Fired From Amazon (Principal Engineer), 11:12](https://www.youtube.com/watch?v=IwFYaDuiqsk&t=672s)

### Le plus dur du monitoring est d'avoir des alarmes fiables

*Steve Huynh · opinion*

La lutte constante : une alarme bruyante, ou qui aurait dû se déclencher et ne l'a pas fait. Il faudrait pouvoir demander à l'agent de vérifier qu'une alarme se déclenche bien quand le CPU monte et que les données arrivent réellement parmi 200 métriques.

> constant struggle is like a noisy monitor

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 53:00](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3180s)

### Le niveau de log est un arbitrage que chaque équipe apprend à ses dépens

*Steve Huynh · anecdote*

Chez Prime Video, les logs applicatifs étaient très bruyants ; les réduire à erreurs et fatales faisait perdre l'observabilité lors d'incidents, les garder coûtait en IO, et un niveau par défaut finit par remplir le disque. Steve imagine un classifieur local qui ne garderait que les messages probablement utiles.

> At some point, everybody has run into this thing where it's like you deploy with like the default log level and then your disk fills up

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 49:41](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2981s)

### Un agent saurait-il réutiliser les constructions CDK de tableaux de bord d'une grande base de code ?

*Arjay McCandless · question*

Arjay se demande s'il irait chercher le construct maison qui donne déjà P50, P95, P99 et l'utilisation. Cette capacité à interpréter un grand code d'entreprise reste une question ouverte, impossible à démontrer en dehors.

> open questions around how well it interprets a large-scale code base

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 52:27](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3147s)

### Tester la charge depuis une petite instance EC2 avec un script léger

*Arjay McCandless · méthode*

Arjay fait créer une instance bon marché et une petite application Go qui bombarde l'endpoint, pour voir l'effet sur le tableau de bord. Sans précision, l'agent peut choisir une autre technologie, parfois coûteuse.

> I'll typically just have it spin up an EC2 instance and write a just lightweight go application

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 57:25](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3445s)

### Un site public doit se protéger du trafic automatisé des agents

*Steve Huynh · exemple*

Un membre de sa communauté, Cloud with Raj, a découvert que la majorité de son trafic venait de sources automatisées, surtout des agents, et a dû installer une protection lourde en façade pour rester en ligne.

> most of his traffic was coming from automated sources, like specifically agentic sources.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 55:13](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3313s)

### Accorder le moindre privilège pour les permissions

*Steve Huynh · conseil*

Lors d'une intégration d'authentification et d'API, la tentation est de tout cocher pour aller vite ; Devin a restreint correctement les permissions, ce que Steve salue.

> the principle of least privilege.

Source : [Can Devin Actually Do Senior-Engineer-Level Work?, 4:59](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=299s)

### Le web n'a jamais eu la culture d'attendre une solution robuste

*Casey Muratori · opinion*

La devise « move fast and break things » était prise au sérieux. Il n'est donc pas surpris que l'IA soit déployée dans ces entreprises avant d'être fiable, et qu'on impose ensuite des relectures par des seniors.

> it was never an industry that asked, "What is the like robust performance solution and we will only deploy when we have that."

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 45:05](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2705s)

### Gel de code chez Prime Video : tout changement est un risque

*Steve Huynh · anecdote*

Principal dans l'équipe des événements en direct, lors du lancement de grands droits sportifs, il a connu un gel du quatrième trimestre : aucun code ne devait entrer, les droits valant des milliards et la confiance étant en jeu. Des dizaines d'équipes, en architecture orientée services, demandaient quand même à passer.

> no code is allowed into the system at all. Anytime there's a change, it's it's a risk.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 53:25](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=3205s)

### Des échecs de Prime Day révèlent des couplages cachés

*Steve Huynh · exemple*

Quand le site marchand est tombé vers 2018-2019, Prime Video est tombé aussi, révélant un couplage inattendu. Environ 30 COE ont lancé de gros chantiers de réarchitecture qui n'auraient jamais vu le jour, faute d'urgence.

> we discovered all of this coupling.

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 28:02](https://www.youtube.com/watch?v=frqiUkjxAOE&t=1682s)

### Panne d'Amazon d'octobre 2025 : un comportement fragile de Route 53

*Casey Muratori · exemple*

Selon sa lecture (article, présentation et test d'un auditeur), mettre à jour un alias vers un nom inexistant échoue net : créer l'entrée puis l'alias marche, l'ordre inverse non, sauf si on réessaie. Un DNS mal mis à jour a rendu une API injoignable pendant de nombreuses heures. Échouer fort n'est pas toujours bon pour la tolérance aux pannes.

> small mistakes can lead to very big problems

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 51:44](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=3104s)

### Test de charge sacrifié avant le Black Friday 2011 : 8 heures de panne, puis un outil utilisé partout

*Carlos Arguelles · anecdote, exemple*

Jeune testeur chez Amazon, Carlos a priorisé sa liste et le test de charge d'un composant est tombé juste sous la ligne, le risque étant jugé faible car les composants passaient à l'échelle. Ils ont ajouté des milliers d'hôtes, ce qui a déplacé le problème sur une base Oracle sous-dimensionnée qui stockait des métadonnées : elle est tombée, puis toute la flotte avec elle, environ 8 heures de panne. Leçon : ajouter des machines peut déplacer le goulot d'étranglement, il faut vérifier les dépendances en aval avant de scaler horizontalement. Son directeur a demandé comment empêcher que cela se reproduise ; il a bâti TPS Generator, un outil générique de test de charge utilisé par presque tous les pipelines d'Amazon et AWS. Il est aujourd'hui senior principal.

> of course, load testing was the thing that fell just just below the line.

> the Oracle database went down, and then the thousands of hosts that we had added to the fleet went down

> How are you going to prevent this from ever happening again?

Sources : [Why The Best Reinvent Themselves Every 2 Years | Carlos Arguelles, 6:05](https://www.youtube.com/watch?v=_ToZs0OVAUs&t=365s) ; [Why The Best Reinvent Themselves Every 2 Years | Carlos Arguelles, 7:45](https://www.youtube.com/watch?v=_ToZs0OVAUs&t=465s) ; [5 Things World Class Software Engineers Do That You Don’t, 7:43](https://www.youtube.com/watch?v=i8xSpSwm-90&t=463s)

### Chris s'est coupé l'accès au seul routeur d'EC2 en modifiant le pare-feu à la main

*Chris Brown · anecdote*

Depuis Le Cap, il a lancé un script modifiant d'un coup de nombreuses règles de pare-feu sur l'unique routeur de bordure d'EC2, situé en Virginie, avec très peu de formation réseau. Il a bloqué tout le monde, lui compris, et quelqu'un a dû brancher physiquement le routeur pour réparer. On apprend de ce genre d'erreur et on ne refait pas exactement la même.

> and locked myself out and everyone else out.

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 30:46](https://www.youtube.com/watch?v=frqiUkjxAOE&t=1846s)

### La base de production supprimée par erreur chez Opscode

*Chris Brown · anecdote*

Peu après le lancement de Chef hébergé, un membre de l'équipe qui déboguait a pointé son terminal sur la mauvaise machine et supprimé la base de production. Tous ceux qui ont fait tourner de gros services ont des histoires de panne de ce genre.

> pointed their, you know, terminal at the the wrong machine and deleted the production database.

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 33:32](https://www.youtube.com/watch?v=frqiUkjxAOE&t=2012s)

### Steve a écrasé une table en production à cause de l'auto-commit

*Steve Huynh · anecdote*

Il avait activé l'auto-commit parce que c'était plus pratique que de taper le commit, sans filet de retour arrière automatique. Un update a tout écrasé et il a fallu reconstruire la base Oracle depuis un instantané vieux de 7 jours, sur bandes. Tant qu'on n'a pas la cicatrice, la bonne pratique reste abstraite et on tolère le risque.

> we had to sort of like reconstruct everything from a 7-day old snapshot of the Oracle database that I dropped.

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 34:04](https://www.youtube.com/watch?v=frqiUkjxAOE&t=2044s)

### Une mauvaise manipulation chez Amazon a modifié 70 millions de lignes en production

*Steve Huynh · anecdote*

À ses débuts, une petite interface permettait d'exécuter du SQL arbitraire sur la base Oracle de production, avec un contrôle d'accès rudimentaire. Quelqu'un a cliqué à côté, la requête a été validée automatiquement et a écrasé l'état d'environ 70 millions de lignes ; il a fallu l'avouer au métier et restaurer depuis les bandes.

> It auto committed everything, of course.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 43:36](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2616s)

### Une boucle mal écrite contre SQS lui a valu un appel du développeur en pleine nuit

*Steve Huynh · anecdote*

Testant les services AWS en bêta pour bâtir un proto de CloudWatch, il vérifiait la taille de la file dans la boucle interne. Le responsable de SQS l'a appelé à cause du trafic et lui a fait sortir cette vérification de la boucle, puis est retourné dormir.

> I got a call from the the lead SQS developer

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:15:17](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=4517s)

### Pendant la Grande Récession, Steve a misé sur la qualité et les opérations

*Steve Huynh · anecdote*

Il a écrit du code propre et testé, fait baisser les tickets de son équipe, rejoint les incidents graves même hors astreinte et trouvé les causes racines des problèmes récurrents. Son plaisir : livrer du code qui empêche les tickets d'apparaître.

> my favorite thing to do as an engineer is to check in code that stops tickets from getting cut in the first place

Source : [LAYOFFS Are Here - Are You Next?, 9:50](https://www.youtube.com/watch?v=67SDQQipZJc&t=590s)

## Coder avec l'IA : comprendre, vérifier, rester responsable

### L'IA a multiplié l'écriture du code, pas sa vérification ni son exploitation

*Steve Huynh · opinion*

Chez Meta les changements de code ont augmenté de 220 % en un an et les incidents majeurs de 40 %. Quand on livrait un changement toutes les une ou deux semaines, on pouvait tout vérifier ; désormais chaque changement doit être confirmé comme faisant ce qu'on voulait sans casser autre chose.

> AI scaled the code writing. Checking it and running it are not scaling with AI right now.

Source : [If You're Worried About Layoffs in 2027, Watch This, 1:40](https://www.youtube.com/watch?v=7jKH8ROESz0&t=100s)

### On est responsable du résultat : on ne peut jamais blâmer l'IA

*Steve Yegge · conseil*

L'IA est un collaborateur, à traiter comme un binôme en pair programming, mais reste un outil. La blâmer revient à blâmer un marteau.

> it's a tool and you're responsible for the outcomes and you can't ever blame the AI for anything

Source : [Vibe Coding Is The Only Future - Steve Yegge, 30:27](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1827s)

### Garder un modèle mental du projet avec ses « boutons » de contrôle

*Demetri Spanos · méthode*

Le mauvais cas : l'IA a généré 100 000 lignes et vous ignorez les sous-systèmes, le schéma de base ou l'existence de microservices et de services. Le bon cas : vous savez dire de quels composants (par exemple trois) vient la latence, comment agir dessus, où placer un changement et dans quel module factoriser pour différencier deux styles. Se demander quels boutons et curseurs on a dans son modèle mental ; comme responsable, quels leviers on a pour améliorer, contrôler et adapter le système. Cela rejoint le test du tableau blanc de Mitchell Hashimoto, cité par Steve.

> what's your mental model of the project and what are the control surfaces

> What knobs do you have?

Sources : [What Senior Engineers Are Actually Doing About AI, 14:20](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=860s) ; [Do Engineers Actually Need to Understand AI Code?, 6:37](https://www.youtube.com/watch?v=UqXg5l-8VZY&t=397s)

### La preuve qu'on comprend un système : savoir viser ses changements

*Demetri Spanos · critère*

Si l'on met un système au tableau blanc, c'est pour l'expliquer à quelqu'un qui veut le changer. L'essentiel est une compréhension assez détaillée pour diriger les modifications, plutôt que de supplier le LLM. Il pense que savoir où les décisions internes ont été prises restera précieux.

> having some kind of sufficiently detailed understanding of what's happening so that you can aim your changes in a reasonable way.

Source : [What Senior Engineers Are Actually Doing About AI, 14:52](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=892s)

### Lire ou non le code de l'IA dépend de la personnalité et du type de travail

*Demetri Spanos · opinion*

Lui lit le code : en calcul mathématique et dans les internes de l'IA, un signe moins faux ou un entier au lieu d'un flottant ne se voient pas dans les sorties. Chez ses clients, certains génèrent 10 000 lignes et lisent tout, un peu plus lentement mais bien plus vite qu'en écrivant, tandis que des amis très bons se contentent de tester. Selon lui, c'est plus une affaire de personnalité et de nature du travail que de politique managériale.

> it really really matters if you get like a minus sign wrong or if you're multiplying by one as an integer

Source : [What Senior Engineers Are Actually Doing About AI, 12:07](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=727s)

### L'IA ne propose pas la bonne architecture à qui ne sait pas la demander

*Tuomas Artman · conseil*

Elle implémente ce qu'on demande mais déraille vite sans direction : elle construira un simple client HTML avec API REST sans suggérer un moteur de synchronisation. Il faut connaître les autres options (websockets, synchronisation) et les demander, comme pour la performance et l'UX. Designers et ingénieurs restent nécessaires.

> it won't be suggesting a synchronization engine um to you like it will build a a simple HTML application

Source : [Why Promotions Can Quietly Kill Great Engineers, 40:53](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2453s)

### Une infrastructure critique ne se « vibe code » pas sans relecture

*Steve Huynh · opinion*

Les non-techniciens peuvent produire des applications, comme YouTube a ouvert la vidéo à tous, mais les studios n'ont pas disparu. Pour le cœur d'un service comme S3 ou Azure, qui fait tourner internet, coder à l'instinct sans relire n'aurait pas de sens.

> Do you really want to vibe code and not review like, the core infrastructure that runs the internet?

Source : [The Career Bet Every Engineer Must Make, 22:48](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1368s)

### Les bots de revue de code trouvent désormais ce que les humains ratent

*Philip Su · opinion*

Il y a environ deux ans et demi chez OpenAI, les bots de revue étaient bruyants et pleins de faux positifs. Aujourd'hui un ou deux bots sur GitHub signalent beaucoup de choses auxquelles un relecteur humain n'avait pas pensé. Une fois ce seuil de qualité franchi, la norme bascule.

> you will find that a lot of the things it brings up are things that you as a human reviewer genuinely did not think about.

Source : [The Career Bet Every Engineer Must Make, 23:20](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1400s)

### Réduire le rayon d'impact des pannes face au code généré

*Steve Huynh · conseil*

Steve ne prétend pas avoir de réponse définitive : revoir le code et l'architecture pour limiter le rayon d'impact, et joindre à la revue le prompt utilisé, qui inclut comment s'assurer d'éviter des problèmes de production (1:22:50).

> there should be some refactoring of the code, refactoring of the architecture to reduce blast radiuses.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:22:15](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4935s)

### Un agent autorisé à pousser seul en production engage ceux qui lui ont donné les clés

*Steve Huynh · opinion*

Il doute qu'une IA ait supprimé des environnements via une revue normale : aucun relecteur, junior ou principal, ne validerait cela. Si un agent avait le droit de livrer seul, quelqu'un a approuvé ce droit, et la responsabilité est humaine.

> that's on you. Because you gave him the keys to the kingdom.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 47:52](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2872s)

### Les changements à grande échelle par IA peuvent créer plus de bugs qu'ils n'en corrigent

*Casey Muratori · opinion*

Il entend des plaintes sur des bases de code peu maintenables : corriger un bug en en créant dix est un problème. Il ne sait pas quand les modèles cesseront de le faire.

> it doesn't necessarily create manageable codebases

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:17:37](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4657s)

### Ne pas utiliser d'assistant IA pour un vrai travail de code

*Casey Muratori · opinion*

L'invité aime trouver de nouvelles façons de faire et pense devoir coder lui-même pour y parvenir. Si l'IA en devient capable, elle pourra le faire sans lui. À la question de savoir s'il utilise un assistant de code IA pour un travail réel, la réponse est non.

> The thing that I like about programming is me figuring out a new way to do something.

Source : [Bullish or Bearish on AI Coding Assistants? "No.", 0:00](https://www.youtube.com/watch?v=eZCpM8qTnkw&t=0s)

### La frappe et l'écriture du code n'ont jamais été le goulot d'étranglement

*Steve Yegge · opinion*

Le débat sur le code comme goulot détourne la conversation ; c'est comme discuter de la vitesse à laquelle des robots footballeurs enfilent leur short au lieu du match.

> people need to stop talking about code being the bottleneck and typing typing was never the bottleneck

Source : [Vibe Coding Is The Only Future - Steve Yegge, 48:28](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2908s)

### On construit des expériences, pas du code

*Steve Yegge · opinion*

Dans le jeu vidéo en 1991 on se souciait des polygones, alors que ce qui compte sont les expressions, le combat, les quêtes. L'ingénieur doit penser à l'expérience qu'il crée avec l'IA ; cela rend aussi beaucoup plus ambitieux (il relance son jeu Wyvern).

> We're not building code.

Source : [Vibe Coding Is The Only Future - Steve Yegge, 45:45](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2745s)

### Le logiciel sert un produit : l'unité est-elle le groupe ou le batteur ?

*Steve Huynh · opinion*

Réplique à l'analogie de la boîte à rythmes : le batteur doit surtout tenir le tempo pour le groupe. De même, le logiciel sert un produit, une équipe, une organisation ; il y aura toujours des développeurs meilleurs et moins bons, mais que se passe-t-il si plus personne ne veut de batteur ?

> is the unit the band or is the unit the drummer

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 9:55](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=595s)

### Du code généré qu'on ne comprend pas coûte en débogage

*Steve Huynh · chiffre*

Il cite une étude d'Uplevel selon laquelle le code écrit avec Copilot augmente les bugs de 41 %. Faire écrire des systèmes entiers qu'on ne comprend pas est risqué : quand ça casse, c'est un humain compétent qui devra réparer.

> actually increases bugs by 41% according to a study by uplevel

Source : [Is AI Going To Take Your Dev Job?, 1:37](https://www.youtube.com/watch?v=oAdDPtj0svc&t=97s)

### Le piège du vibe coding : un projet devenu irréparable à l'IA seule

*Steve Huynh · anecdote*

En ajoutant des fonctionnalités à son outil de scripts YouTube, Steve cassait le reste, demandait à l'IA de se corriger et ne regardait pas le code. Il lui a fallu revenir à de vraies pratiques d'ingénierie.

> because I didn't understand the code, I wasn't looking at it. I created a hot mess that I couldn't vibe code my way out of.

Source : [Can Devin Actually Do Senior-Engineer-Level Work?, 0:00](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=0s)

### Passer par des pull requests reste la bonne pratique, même seul

*Steve Huynh · anecdote*

Les dizaines de pull requests de l'agent ont fait de Steve un goulot. Il voulait s'en agacer mais reconnaît que c'est la bonne façon de faire et que c'est lui qui a la mauvaise habitude de pousser tout changement à l'aveugle.

> I'm the one with the bad habit of yellowing every change.

Source : [Can Devin Actually Do Senior-Engineer-Level Work?, 5:31](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=331s)

### L'IA permettra-t-elle un système complexe sans aucune dette technique ?

*Steve Huynh · question*

Steve cite Steve Yegge, qui travaille sur un jeu depuis 20 ans et voit désormais, grâce aux agents, comment vider un backlog qu'il triait selon ce qu'il ferait avant de mourir. Il demande à Demetri si le zéro défaut et zéro dette devient possible ; Demetri répond qu'il est sceptique.

> is there a world, and I'd love to get your take on this, where with AI we can have a concept of a a piece of code, a defect-free system

Source : [What Senior Engineers Are Actually Doing About AI, 1:02:56](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=3776s)

## Travailler avec les agents et les LLM : architecture, outils, organisation

### La modularité conditionne l'usage des agents

*Steve Yegge · conseil*

Les agents ont un contexte limité : dans un gros monolithe, l'information nécessaire remplit la fenêtre et ne laisse plus de place pour réfléchir. Il prédit, de façon volontairement provocante, la disparition des entreprises qui n'ont jamais découpé leurs monolithes.

> modularity sits at the heart of it

Source : [Vibe Coding Is The Only Future - Steve Yegge, 31:00](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1860s)

### Isoler l'IA dans le pipeline et garder le reste en code déterministe

*Demetri Spanos · méthode*

Enchaîner de petits calculs LLM isolés, puis les traiter avec du code ordinaire (approche que Jev pousse plus loin avec des données structurées). On localise ainsi où des bizarreries peuvent survenir et où le contrôle qualité est nécessaire ; le reste est de l'ingénierie logicielle classique.

> you have isolated injection of AI into your pipeline and then deterministic ordinary code processing thing the rest of the way.

Source : [What Senior Engineers Are Actually Doing About AI, 1:17:54](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=4674s)

### Brancher un LLM sans structure sur des clients est une erreur

*Demetri Spanos · opinion*

Traiter des messages libres de clients avec un LLM généraliste invite aux problèmes, même si c'est très facile à brancher. Steve et lui citent les garde-fous nécessaires, l'injection de prompt, les failles de sécurité, les clients qui font coder le bot de service après-vente et une mauvaise expérience utilisateur.

> A fool's errand is using like unstructured LLM's to handle unstructured human input in a like in a business chat

Source : [What Senior Engineers Are Actually Doing About AI, 1:20:06](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=4806s)

### Ne pas brûler un gros modèle pour une tâche que du calcul simple ou un classifieur fait

*Steve Huynh · opinion*

Chaque prompt consomme une quantité non négligeable d'électricité, peut-être de source polluante : demander 2 + 2 à un LLM est la mauvaise façon. Steve aime l'idée d'un classifieur aux décisions prédéterminées qui renvoie une distribution et ne fait pas exploser le périmètre.

> The terrible way to do it is to load it up into these transformers

Source : [What Senior Engineers Are Actually Doing About AI, 1:19:00](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=4740s)

### Si tout est livré, il faut un système d'expérimentation

*Aneesh Chopra · conseil*

Quand chaque fonctionnalité peut être construite, il faut savoir la tester, décider ce qui passe en production, l'exposer aux bons utilisateurs, la généraliser ou la supprimer. Selon Aneesh, le management intermédiaire consacrera son effort à bâtir ces systèmes.

> So, having a system for sort of running, testing, scaling, or culling experiments more important than it's ever been before.

Source : [The New Career Map for Software Engineers, 23:45](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1425s)

### Essayer tout plutôt que débattre de tout

*Aneesh Chopra · opinion*

Toutes les expériences ne seront pas déployées à 100 %, mais davantage verront le jour ; on atteindra un meilleur produit parce qu'on aura tout essayé, pas parce que des PM se seront disputés. La conception de ces systèmes devient plus difficile.

> that's cuz you tried everything not because a bunch of PMs got in a room and argue about everything.

Source : [The New Career Map for Software Engineers, 27:03](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1623s)

### Ne pas s'enfermer dans un outil ou un modèle quand tout change vite

*Steve Yegge · conseil*

S'attacher à un IDE ou à un modèle précis peut devenir un boulet quand tout se renverse en six mois. Rester débrouillard et suivre les changements a bien réussi à Sourcegraph.

> if you choose to be inside of an IDE, you may have tied yourself to an IDE that's an anchor, a boat anchor.

Source : [Vibe Coding Is The Only Future - Steve Yegge, 47:22](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2842s)

### Travailler à deux ou trois vaut mieux que le one-man-show en vibe coding

*Philip Su · opinion*

Avoir un collègue permet de débattre une idée et de gérer un hotfix urgent à plusieurs. Il prédit qu'après quelques mois seul, on se rend compte de la valeur d'être au moins deux ou trois.

> there's a real value in at least having two people, maybe three people, right?

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 34:16](https://www.youtube.com/watch?v=BgE6yfblex0&t=2056s)

### Construire avec un agent par couches plutôt qu'en un seul prompt

*Steve Huynh · méthode*

Commencer par une base minimale (ex. diagramme à données codées en dur), ajouter les fonctions progressivement, puis tester, déboguer et ajuster, enfin publier. Exemple : extension Chrome de diagrammes de Sankey, sans expérience préalable, soumise au Chrome Web Store en une journée.

> My strategy is to build something basic and slowly work my way up to a polished product instead of trying to oneshot it.

Source : [My Team Of Agents Shipped in Hours - *INSANE* (Warp), 2:13](https://www.youtube.com/watch?v=xbvE_aoZ508&t=133s)

## L'open source face aux contributions générées par IA

### L'open source traditionnel est submergé par les pull requests générées par IA

*Steve Huynh · opinion*

Les mainteneurs de gros paquets reçoivent une avalanche de PR de mauvaise qualité, impossible à examiner à la main. Demetri ajoute que beaucoup refusent tout en bloc, sinon il faut une IA pour trier et ne garder que quelques PR dignes d'examen.

> traditional open source is kind of dead right now.

Source : [How Engineers Become Invaluable (AI Can't Do This), 30:24](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1824s)

### Face à l'afflux de PR, se servir de l'IA pour trier si l'on ne refuse pas tout

*Demetri Spanos · méthode*

L'IA présélectionne par exemple 3 PR sur 50 ou 500, explique comment elles s'intégreraient et rédige une suite de tests pour les vérifier.

Source : [How Engineers Become Invaluable (AI Can't Do This), 31:31](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1891s)

### Un modèle open source qui ne fonctionne que si les contributeurs y prennent plaisir ne tiendra pas si on abîme cette envie

*Demetri Spanos · opinion*

L'idée de publier un squelette à 80 % que chacun complète avec son IA se heurte à la motivation : l'open source reposait sur l'envie et non sur la rationalité économique. Si les gens ne mènent plus le projet à terme, beaucoup arrêteront, à moins qu'une nouvelle génération aime ce modèle.

> if you ruin the vibes and make people unhappy doing it, then they're just going to stop doing it

Source : [How Engineers Become Invaluable (AI Can't Do This), 33:43](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2023s)

### Ce qui reste du travail sans fin : menace qui évolue et spécification qui évolue

*Demetri Spanos · exemple*

curl est au contact direct du réseau, donc exposé à des menaces nouvelles, et doit suivre les évolutions du protocole HTTP. Les projets soumis à l'une de ces deux pressions demandent un entretien permanent ; il doute qu'ils soient si nombreux.

> an ongoing threat environment and then an ongoing protocol or spec environment.

Source : [How Engineers Become Invaluable (AI Can't Do This), 33:12](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1992s)

