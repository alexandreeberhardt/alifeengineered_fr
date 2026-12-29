# Why The Best Reinvent Themselves Every 2 Years | Carlos Arguelles

[Voir la vidéo](https://www.youtube.com/watch?v=_ToZs0OVAUs) · 36 takeaways

## Se méfier du pilotage automatique dans un poste maîtrisé

*2:12 · Carlos Arguelles · conseil · Choix de carrière*

Après 12 ans chez Microsoft, l'inertie l'avait installé : il savait comment le système marchait et comment être efficace à son niveau, mais n'évoluait plus. Sans secousse ou décision de changer, on continue sur la même trajectoire.

> You figure out how the system works. You figure out how to be effective at your level.

## Son licenciement de Microsoft a été une bénédiction

*2:45 · Carlos Arguelles · anecdote · Choix de carrière*

En 2009, licencié avec 5 000 autres ingénieurs, femme enceinte et jeune enfant, il a eu très peur. Ce choc l'a forcé à changer ses habitudes et l'a mené chez Amazon, qui l'a formé comme leader.

> a blessing in disguise to be pushed out because it really was the thing that I needed to kind of shake me up

## Après un licenciement, respirer, penser long terme et apprendre

*3:52 · Carlos Arguelles · conseil · Choix de carrière*

À court terme c'est dur (emprunt, famille, incertitude), mais à long terme ça ira. Utiliser la période pour repenser ses habitudes, apprendre et se pousser d'une façon nouvelle.

> The first thing I would say is breathe. Have some patience. Think about the long term.

## Changer d'environnement facilite le changement d'habitudes

*4:58 · Carlos Arguelles · conseil · Mental et équilibre*

On a beau vouloir changer, c'est très difficile dans le même cadre ; dans un environnement neuf, le cerveau permet des changements bien plus faciles. C'était vrai à son arrivée aux États-Unis à 15 ans comme à son changement d'entreprise.

> sometimes if you're in the same environment, it's really really difficult to change, but if you kind of put yourself in an entirely different environment

## La panne du Black Friday 2011 venait d'un test de charge sacrifié

*6:05 · Carlos Arguelles · anecdote · Technique et métier*

Testeur, il a priorisé sa liste et le test de charge est tombé juste sous la ligne, le risque jugé faible car les composants passaient à l'échelle. Ils ont ajouté des hôtes, ce qui a déplacé le problème sur une base Oracle sous-dimensionnée : environ 8 heures de panne.

> of course, load testing was the thing that fell just just below the line.

## Ajouter des machines peut déplacer le goulot d'étranglement

*7:45 · Carlos Arguelles · exemple · Technique et métier*

Les milliers d'hôtes ajoutés ont saturé la base Oracle qui stockait des métadonnées ; elle est tombée, puis toute la flotte avec elle. Il faut vérifier les dépendances en aval avant de scaler horizontalement.

> the Oracle database went down, and then the thousands of hosts that we had added to the fleet went down

## Après la panne, son directeur a demandé comment l'éviter à l'avenir

*8:18 · Carlos Arguelles · anecdote · Culture d'entreprise*

Simple SDE2, Carlos pensait être viré. Le directeur l'a interrogé 20 minutes pour comprendre, puis a demandé comment empêcher que ça se reproduise (8:51). C'est la culture Amazon d'apprendre des erreurs.

> he stops and he says, Well, that's enough of that.

## Généraliser sa solution à un problème que d'autres ont aussi

*9:25 · Carlos Arguelles · méthode · Leadership*

Après avoir évité une panne, il a constaté que son outil était assez générique et que beaucoup d'équipes ne testaient pas la charge faute de temps et de moyens : un effet de levier à exploiter.

> I think the infrastructure that I wrote is generic enough that others could use it.

## Une histoire « panne, correction, panne évitée » fait adopter un outil

*9:57 · Carlos Arguelles · méthode · Visibilité*

Après la panne, il a construit un test de charge, qui a évité une autre panne. Ce récit concret lui a permis de le diffuser : une équipe, puis 2, 5, 10, puis partout ; contributions ouvertes ; c'est devenu l'outil de test de charge d'Amazon.

> I think a lot of career growth and socializing things really, like are dependent on the story that you tell.

## Profiter d'une crise pour faire financer ce qu'on défendait

*13:50 · Carlos Arguelles · méthode · Leadership*

Une panne change le calcul du retour sur investissement : le risque théorique devient un coût réel de plusieurs millions, à comparer à 2 mois de travail. Après la panne du Prime Day (vers 2018), il a pu pousser le chaos engineering qu'il réclamait en vain.

> disasters also kind of re-shift the ROI a little bit.

## Venir aux États-Unis et changer d'entreprise, deux remises à zéro

*14:25 · Carlos Arguelles · anecdote · Choix de carrière*

À 15 ans en arrivant d'Argentine, personne ne le connaissait et il pouvait être n'importe qui. Il voit dans un nouvel emploi la même occasion de se réinventer (développé à 4:58).

## Pour convaincre chez Amazon, chiffrer le problème avec des données

*15:29 · Carlos Arguelles · conseil · Communication*

On peut être d'accord ou non sur un problème tant qu'on n'en connaît pas l'ampleur. Pour agir en amont, chercher les données qui rendent le cas crédible et concret.

> Your arguments with with Amazon leadership have to always be data driven

## Monorepo Google contre micro-dépôts Amazon : deux cultures de test

*17:06 · Carlos Arguelles · opinion · Culture d'entreprise*

Google a 120 000 ingénieurs sur un dépôt unique sans branches, ce qui impose d'excellents tests avant fusion. Amazon utilise des version sets, avec un rayon d'impact limité à l'équipe, d'où une certaine complaisance. Carlos veut rapprocher les tests de la boucle de développement, en restant efficace car c'est coûteux.

> when you commit to this idea that everybody's going to be on the same monorepo and no branches, your testing has to be pretty outstanding.

## Les avantages de Google ne lui ont pas apporté de satisfaction

*21:30 · Carlos Arguelles · anecdote · Choix de carrière*

Repas gratuits, massages, classe affaires : après l'attrait initial, il a quitté Google malgré l'incompréhension. Sa motivation est de livrer de la valeur aux clients avec des gens aux mêmes valeurs : motivation intrinsèque contre extrinsèque.

> those things actually didn't give me a lot of satisfaction.

## Interviewer largement pour partir pour les bonnes raisons

*22:35 · Carlos Arguelles · méthode · Choix de carrière*

Voulant quitter Google, il a passé des entretiens partout et obtenu plusieurs offres de grandes entreprises, pour ne pas changer d'emploi tous les deux ans.

> to change jobs every two years. I want to make sure that where I go, I go for the right reasons.

## Sa femme a vu avant lui où il était heureux

*23:09 · Carlos Arguelles · anecdote · Choix de carrière*

Il n'avait pas postulé chez Amazon en 2024 par peur de gâcher un bon souvenir ; sa femme lui a fait remarquer que c'était là qu'il avait été le plus heureux et à son meilleur, et il est revenu. Écouter ceux qui vous connaissent bien.

> that's the place where you were the happiest and that's the place where I've seen you be your best.

## L'IA générative a ravivé la culture « Day One » d'Amazon

*23:42 · Carlos Arguelles · opinion · IA*

Il jugeait certaines poches de l'entreprise proches du « Day Two » ; l'IA générative a redonné de l'énergie et permis des choses impossibles avant.

> GenAI has really kind of re-energized a lot of organizations

## S'arrêter à intervalle régulier pour tout repenser

*24:49 · Carlos Arguelles · conseil · Mental et équilibre*

Sinon on met un pied devant l'autre sans voir qu'on est malheureux. Carlos prend du recul selon une cadence régulière.

> it's really important to stop once in a while and and kind of look up and rethink pretty much everything.

## Apprendre à apprendre, car le savoir technique se périme

*27:03 · Carlos Arguelles · conseil · Apprentissage*

Il a appris Pascal, Cobol, Lisp et les mainframes : tout cela est obsolète. Ce qui reste, c'est la curiosité et la capacité à changer vite. Il s'inquiète pour ceux qui refusent l'IA générative ou de nouveaux langages.

> the kinds of people that I think will be successful are the people that are very willing to change very quickly.

## Avoir un avis et défendre sa vision pour être remarqué

*29:16 · Carlos Arguelles · conseil · Visibilité*

Les uns attendent qu'on leur dise quoi faire ; les autres ont une opinion sur leur carrière et leur produit et cherchent à influencer. Les introvertis le peuvent aussi par mails, messages Slack ou documents ; certains des plus influents qu'il connaît sont très timides.

> I think that's a really good way to get noticed is have an opinion.

## Le volant d'inertie : livrer, gagner la confiance, voir grand, agir

*30:21 · Carlos Arguelles · méthode · Promotion et niveaux*

Avec les Leadership Principles : d'abord livrer ce qu'on attend, à la date prévue, ce qui gagne la confiance, un capital social à dépenser avec prudence. Ensuite penser grand, puis agir vite (bias for action), ce qui produit plus de résultats. Si on se trompe, être autocritique à voix haute, ce qui regagne la confiance. Sa carrière tient en environ six tours.

> the very first thing you have to do is deliver results. Do what people expect of you by when people expect to see that thing of you.

## Sans confiance accumulée, une grande idée ne passe pas

*30:52 · Carlos Arguelles · critère · Promotion et niveaux*

Il voit des gens aux bonnes idées qui n'ont pas encore le capital pour les faire accepter, et d'autres qui ne passent jamais à l'action.

> I've seen people that often have great ideas, but they haven't built capital yet to cash that in.

## De bonnes idées sans passage à l'action bloquent

*31:25 · Carlos Arguelles · critère · Promotion et niveaux*

Il voit des gens coincés parce qu'ils ont de grandes idées mais ne font pas le travail pour les réaliser.

> they have great ideas, but you also have to have to bias for action to like actually go do that work.

## Pour influencer, penser différemment des autres

*33:04 · Steve Huynh · conseil · Leadership*

Steve définit l'influence comme la présence dans une pièce quand on n'y est pas : si vos idées ressemblent à celles de tous, on ne vous les attribue pas. Il faut attaquer le cadre de réflexion des autres.

> I do think it's important to be not just opinionated, but opinionated in a different way

## La plus forte croissance vient des risques qui terrifient

*33:37 · Carlos Arguelles · conseil · Choix de carrière*

Certains de ces paris ont été d'horribles échecs, mais beaucoup ont payé ; il est devenu à l'aise avec des risques plus grands et avec l'échec, qu'il redoutait en début de carrière.

> the places in my life where I've grown the fastest was when I took a risk that absolutely terrified me.

## Viser 70 % de réussite : 100 % montre qu'on n'a pas visé assez haut

*34:45 · Carlos Arguelles · critère · Promotion et niveaux*

Chez Amazon on attend environ 30 % d'objectifs manqués. Si une équipe livre tout, on demande si elle a visé assez haut. Il ne s'agit pas de chercher l'échec mais d'accepter qu'il arrive.

> I've been using the 70/30 rule where if I succeed at 100% of what I do, then I simply didn't push myself enough.

## Revenir de manager à contributeur après un échec a été libérateur

*36:24 · Carlos Arguelles · anecdote · Choix de carrière*

Chez Microsoft, il s'est obstiné dans un rôle de manager sans y être, jusqu'au burnout ; il n'a échappé au licenciement que parce qu'un autre était moins bon. Admettre et redevenir IC l'a mortifié, mais il a appris et a ensuite été promu.

> choose to take a step back, going back to being an IC instead of a manager. That really taught me a lot, but it was also very liberating

## Douze ans au niveau SDE2 puis de senior à principal en 2 ans et demi

*38:02 · Carlos Arguelles · anecdote · Promotion et niveaux*

Il n'a pas voulu rester SDE2 : il faisait des choses qui ne l'aidaient pas. Il a aussi raté sa première candidature principal avant de l'obtenir. Les carrières ne sont pas linéaires, même si LinkedIn le laisse croire.

> I was an SD2 for 12 years.

## Question d'échec : ce qui compte est la suite

*38:36 · Carlos Arguelles · question · Entretien comportemental*

Interviewer chez Amazon, il aime interroger sur l'échec pour évaluer la confiance gagnée, l'autocritique et l'apprentissage. Il évite le brutal « votre plus gros échec » et creuse (39:08) : qu'avez-vous appris, quelles mesures avez-vous prises après, avez-vous aidé d'autres à éviter la même erreur ?

> as an Amazon interviewer, I love asking people about failure because it tells me a lot about them.

## Faire profiter les autres de ses leçons l'a mené à principal

*39:41 · Carlos Arguelles · anecdote · Promotion et niveaux*

Ce qui a changé son niveau d'action : passer de corriger son propre service à aider les autres équipes à ne pas refaire la même erreur.

> how do I take my own lessons and how do I get other people to do those things?

## Le test est le goulot d'étranglement à l'ère des LLM

*41:19 · Carlos Arguelles · opinion · IA*

La vitesse de génération de code a augmenté, pas celle des tests, surtout dans un graphe de milliers de services. Les LLM doivent pouvoir itérer dans la boucle interne, pas après déploiement sur des environnements de test.

> LLMs need to iterate on it quickly in their inner loop, not the outer loop.

## Ne travailler que sa technique l'a bloqué au niveau L5

*42:25 · Carlos Arguelles · anecdote · Promotion et niveaux*

Il croyait qu'écrire un meilleur code suffisait. Passer de L5 à L6 a demandé d'apprendre à influencer sans autorité ; ensuite, influencer des périmètres toujours plus grands en articulant des idées et en convainquant.

> one of the reasons why my career was stalled at L5 for a long time, which is I only focus on my technical growth.

## Le logiciel est un sport d'équipe

*43:34 · Carlos Arguelles · opinion · Leadership*

Un très bon joueur ne suffit pas s'il n'est pas un leader : l'équipe ne gagne pas. Plus tôt on le comprend, mieux c'est.

> sooner you learn that the better. And just like any team sport

## L'obsession client a suffi à Steve pour passer senior

*44:38 · Steve Huynh · anecdote · Promotion et niveaux*

Steve a d'abord cru que l'ingénierie était une affaire de connaissances. Il est passé de mid à senior surtout en insistant sur le client et en amenant ses coéquipiers à le servir.

> I was able to go from like mid to senior by just over-focusing on the customer.

## Microsoft des années 90 visait les concurrents, Amazon part du client

*46:17 · Carlos Arguelles · anecdote · Culture d'entreprise*

Ballmer criait qu'il fallait détruire Sun et Netscape ; chez Amazon en 2009, un voisin l'a regardé comme un fou quand il a demandé qui détruire. Travailler pour le client l'a libéré et motivé ; selon lui Google part plutôt de la technologie.

> we work backwards from customers, not competitors.

## Construire sans vérifier qui utilise : six mois pour deux utilisateurs

*47:21 · Carlos Arguelles · exemple · Technique et métier*

Un principal de son équipe chez Google avait bâti une infrastructure supportant des millions de TPS sans savoir qui s'en servait ; après télémétrie, deux personnes. Partir du besoin client, pas de la technologie qu'on veut construire.

> Dude, you spent 6 months of your life working on something, don't you? Wouldn't know if somebody's getting any use out of it?

