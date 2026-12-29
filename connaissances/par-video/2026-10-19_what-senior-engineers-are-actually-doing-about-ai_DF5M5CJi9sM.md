# What Senior Engineers Are Actually Doing About AI

[Voir la vidéo](https://www.youtube.com/watch?v=DF5M5CJi9sM) · 58 takeaways

## Les jeunes ingénieurs s'inquiètent de l'IA bien plus que leurs aînés ne l'ont connu

*1:06 · Demetri Spanos · anecdote · IA*

Demetri anime un réseau informel de mentorat d'ingénieurs au début de la vingtaine, qui lui parlent beaucoup de leurs craintes sur l'IA pour leur carrière. Ce sont des inquiétudes que lui et Steve n'ont jamais eues au même âge.

> I hear from them a lot about uh concerns that that they have about AI in their careers that certainly uh you and I never had.

## L'IA bouscule juniors et profils confirmés, mais avec des problèmes différents

*2:14 · Demetri Spanos · opinion · IA*

Demetri Spanos, qui a des décennies d'IA et de ML, décrit une diffusion progressive : réservée à quelques spécialistes chez Google ou Facebook il y a 20 ans, puis à des équipes ML de 4 ou 5 personnes vers 2015, elle touche maintenant presque tous les métiers de la tech. Les juniors et les profils en milieu ou fin de carrière sont tous deux perturbés, surtout sur le code, mais font face à des incitations et des problèmes très différents. Il faut donc les conseiller séparément.

> Those two groups face very different incentives and very different problems that they have to solve.

## Même les sceptiques admettent que l'IA fera une grosse part du code d'ici quelques années

*2:47 · Demetri Spanos · opinion · IA*

Selon lui, même la plupart des sceptiques jugent que l'IA progresse assez vite pour représenter d'ici 3 ou 4 ans une part importante au moins du code à faible enjeu. Pour les enthousiastes, on y est déjà : hors problèmes les plus durs, les modèles frontière suffisent avec des tests. Des gens qui disaient il y a six mois ne jamais vouloir l'utiliser jugent désormais cela inévitable, d'où l'anxiété des jeunes diplômés sur la valeur de leurs compétences dans 5 ans.

> from the boosters case, we're basically already there.

## Garder la capacité d'écrire du code de qualité à la main, tout en utilisant l'IA

*5:31 · Demetri Spanos · exemple · Apprentissage*

Il suit environ sept ingénieurs au début de la vingtaine qui tiennent à savoir écrire du bon code à la main, ce qu'il présente comme une préférence personnelle et non une obligation. Au travail, ils font pourtant déjà environ 70 à 80 % avec l'IA et 20 à 30 % de relecture et retouches humaines, part d'IA qui ne fera sans doute que monter. Il y a dix ans il pouvait dire avec assurance d'investir dans Go ou Rust ; aujourd'hui, la seule certitude est qu'on ne peut pas ignorer l'IA.

> it seems clear that you can't can't ignore it.

## Ignorer les fondamentaux peut passer 2 ou 3 ans, mais coûtera ensuite

*8:14 · Demetri Spanos · conseil · Apprentissage*

Un junior pourrait sans doute négliger structures de données, algorithmes et matériel à court terme, car les modèles sont bons et les employeurs veulent des profils à l'aise avec les agents. Le risque est de ne pas savoir évaluer les réponses de l'IA dans trois ans, quand les tâches dépasseront le niveau junior. Une tâche junior est cadrée (une fonctionnalité, des bugs) avec un succès clair, alors que les choix d'un senior ont des conséquences longues et difficiles à mesurer.

> eventually you are not going to know how to evaluate the answers that an AI gives you

## Le senior se distingue par des décisions aux conséquences longues et dures à mesurer

*8:47 · Demetri Spanos · critère · Promotion et niveaux*

Le travail junior est resserré : une fonctionnalité ou un groupe de bugs, avec un succès et un échec clairs, et une fois livré on n'y pense plus. En montant, les systèmes qu'on construit et surtout ceux qu'on choisit d'intégrer ou d'adopter ont des effets à long terme, plus difficiles à évaluer.

> the systems that you choose to to integrate or adopt, those systems have long-term consequences that are harder harder to measure.

## Comprendre au moins un niveau sous celui où l'on travaille

*9:54 · Demetri Spanos · méthode · Technique et métier*

L'intuition sur le comportement d'un système vient d'une compréhension située au moins un niveau sous celui où l'on travaille. En Python, cela veut dire connaître le comportement de l'interpréteur, les structures de données natives, la consommation mémoire d'un dict face à une liste. Cette intuition sert surtout là où l'effet d'un choix (réécrire en Go ou Rust) est impossible à mesurer strictement.

> that's coming from you having an understanding that's at least one level below wherever you're working.

## Les LLM progressent aussi en raisonnement informel d'ingénieur, sans métrique pour le prouver

*10:28 · Demetri Spanos · opinion · IA*

On parle surtout des progrès en code et en tickets fermés, qui sont quantifiables. Demetri juge subjectivement que le raisonnement large s'améliore aussi nettement, même s'il ne peut pas le chiffrer. C'est ce qui décidera jusqu'à quand on peut se passer des fondamentaux.

> We don't have good metrics for the the broader reasoning powers yet, but just my own subjective opinion is that they're getting substantially better there as well.

## Lire ou non le code de l'IA dépend de la personnalité et du type de travail

*12:07 · Demetri Spanos · opinion · Technique et métier*

Lui lit le code : en calcul mathématique et dans les internes de l'IA, un signe moins faux ou un entier au lieu d'un flottant ne se voient pas dans les sorties. Chez ses clients, certains génèrent 10 000 lignes et lisent tout, un peu plus lentement mais bien plus vite qu'en écrivant, tandis que des amis très bons se contentent de tester. Selon lui, c'est plus une affaire de personnalité et de nature du travail que de politique managériale.

> it really really matters if you get like a minus sign wrong or if you're multiplying by one as an integer

## Garder un modèle mental du projet avec ses « boutons » de contrôle

*14:20 · Demetri Spanos · méthode · Technique et métier*

Le mauvais cas : l'IA a généré 100 000 lignes et vous ignorez les sous-systèmes, le schéma de base ou l'existence de microservices. Le bon cas : vous savez dire de quels composants vient la latence, comment agir dessus, et dans quel module factoriser pour différencier deux styles. Comme responsable, demandez-vous quels leviers vous avez pour améliorer, contrôler et adapter le système ; cela rejoint le test du tableau blanc de Mitchell Hashimoto, cité par Steve.

> what's your mental model of the project and what are the control surfaces

## La preuve qu'on comprend un système : savoir viser ses changements

*14:52 · Demetri Spanos · critère · Technique et métier*

Si l'on met un système au tableau blanc, c'est pour l'expliquer à quelqu'un qui veut le changer. L'essentiel est une compréhension assez détaillée pour diriger les modifications, plutôt que de supplier le LLM. Il pense que savoir où les décisions internes ont été prises restera précieux.

> having some kind of sufficiently detailed understanding of what's happening so that you can aim your changes in a reasonable way.

## Avec l'IA, la distinction entre managers de proximité et ingénieurs seniors s'estompe

*15:58 · Steve Huynh · opinion · Leadership*

Steve voit une compression entre managers de première et deuxième ligne et ingénieurs seniors ou staff. Il rapporte les propos de Kun Chen, ingénieur L8 : les directeurs ne savent pas à quoi ressemble le code, ne pourraient pas dessiner les systèmes, donnent des ordres et ne regardent que les résultats.

> Directors don't know what the code looks like. Directors can't really go in and whiteboard how the systems are going to go.

## Faites en sorte que le directeur préfère passer par vous plutôt que par l'IA

*17:37 · Demetri Spanos · conseil · IA*

Un directeur pourrait demander directement à l'IA d'améliorer la latence P95 ; votre valeur est d'avoir l'expertise pour le faire mieux que lui, afin qu'il continue à vous confier le travail. Il prévient qu'on peut le faire de façon pathologique, comme l'ingénieur dont le système obscur garantit l'emploi : ne le faites pas, faites-le de façon vertueuse. Il raisonne sur un horizon d'environ 5 ans pour les juniors qu'il mentore.

> whatever it is you do with AI, make sure that someone at the director level still prefers to route that through you

## Garder l'avantage sur le LLM en connaissant l'architecture interne

*18:43 · Demetri Spanos · méthode · IA*

Quand le directeur vous sollicite, pouvoir répondre que vous avez lu le code, que vous comprenez l'architecture et que vous saurez orienter le LLM à tel et tel endroit, ce qu'il ne saurait pas faire. Cet avantage vaut pour l'instant : le jugement d'ingénierie informel des IA s'améliore et il est difficile à quantifier.

> I can direct the LLM to work here and here and here and the director wouldn't know to do that.

## Un senior veut des gens de confiance à qui déléguer un objectif business

*19:14 · Demetri Spanos · critère · Leadership*

La valeur d'un ingénieur plus junior : le manager dit qu'il faut améliorer le P95 parce que la concurrence fait mieux, et attend cinq options concrètes avec leurs compromis pour juger l'impact business (facture cloud, par exemple). Restez la personne à qui l'on veut déléguer, pour qu'on ne se demande pas pourquoi ne pas déléguer à l'IA.

> Give me the five things that you think we can do, and then I can evaluate the business trade-offs.

## On passe d'un pilotage prescriptif des LLM à un pilotage déclaratif

*20:17 · Steve Huynh · opinion · IA*

Steve insiste pour toujours savoir quels leviers permettent d'obtenir les résultats voulus, ce qui est difficile sans comprendre l'intérieur. Il voit une tension : l'usage des LLM glisse de « voici comment faire » à « voici ce que je veux, peu importe comment ».

> You should always have a really good sense of that.

## L'horizon de planification d'une carrière est tombé de 10 ans à 2 ou 3

*21:22 · Demetri Spanos · opinion · Choix de carrière*

Demetri dit qu'il pouvait, il y a dix ans, projeter la carrière d'un mentoré sur dix ans ; aujourd'hui seulement sur deux ou trois. Il a du mal à garantir qu'un conseil ne fera pas manquer une occasion importante à long terme.

> my ability to model people's careers, maybe it extends out two or three years.

## Les projets modestes se génèrent presque seuls, pas ceux proches de l'état de l'art

*21:55 · Demetri Spanos · opinion · IA*

Pour des projets de quelques dizaines de milliers de lignes, avec des buts et une qualité attendue modérés, il juge qu'on peut désormais payer et obtenir un résultat correct. Près de l'état de l'art (ray tracing, mécanismes d'attention, valorisation d'options), savoir quoi faire reste le difficile et les résultats sont incertains. Ses budgets clients les plus élevés (50 000 à 100 000 dollars) ne changent rien : des experts avec 15 ans d'expérience produisent une bien meilleure architecture, tout en profitant de l'accélération des LLM.

> It is still iffy anywhere that you're trying to do something close to the state of the art.

## Un tiers des ingénieurs confirmés de son entourage s'inquiète et s'accroche

*24:41 · Demetri Spanos · chiffre · Choix de carrière*

Sur une vingtaine de pairs d'expérience comparable (quadragénaires), qu'il connaît bien, environ un tiers est chez Google, Amazon ou Meta, bien payé, inquiet et attend sans savoir ce que deviendra le poste dans 10 ans. Il rappelle qu'à 45 ans, il faut avoir un récit pour sa vie à 55 ou 65 ans. Il prévient que cet échantillon est petit.

> you still need to have a story about what's going to happen in your life when you're 55 or 65

## Stratégie « solo unicorn » : un expert entouré d'IA qui construit un produit

*25:45 · Demetri Spanos · exemple · Entreprendre et créer du contenu*

Un deuxième tiers de ses pairs essaie de bâtir seul un produit, en remplaçant une cinquantaine de bons ingénieurs par des IA. L'ingénieur apporte en haut l'expertise métier, le management d'ingénierie, le découpage des projets et le sens de la valeur marché, pour vendre le produit ou le faire racheter. Ces essais n'ont commencé qu'au deuxième trimestre et les résultats ne sont pas encore connus.

> maybe I can just provide all that at the top and try to build a product that I sell myself or maybe gets acquired

## Un poste en big tech peut ne pas durer 10 ans, même avec une longue expérience

*26:17 · Demetri Spanos · opinion · Choix de carrière*

La direction pourrait décider qu'elle n'a plus besoin d'autant de développeurs d'un langage donné, même avec 25 ans d'expérience : certains, pas tous. C'est cette inquiétude qui pousse certains de ses pairs à préparer une sortie.

> We might need some of these people, we definitely don't need all of these people.

## Alternative : un atelier de développement solo propulsé par l'IA

*27:23 · Demetri Spanos · exemple · Entreprendre et créer du contenu*

Le dernier tiers, sans idée de produit, prévoit de quitter la big tech pour construire des applis ou présences marketing pour des petites entreprises en pilotant des agents IA. Il connaît des agences qui ne font que des sites de restaurants et tournent très bien. Il ne voit pas de stratégie manifestement meilleure que ces trois voies : tenir, solo unicorn ou atelier solo.

> what I can do is I can use my expertise uh and my ability to drive a network of AIs, and I can go and work with small businesses

## Si le code se crée 10 à 100 fois plus vite, où sont les nouveaux logiciels ?

*29:01 · Steve Huynh · question · IA*

Steve demande pourquoi il utilise les mêmes applications qu'il y a cinq ans, sans explosion de qualité ni de fonctionnalités. Il note même une disponibilité dégradée, citant GitHub. La question teste l'écart entre les promesses de l'IA et ce qu'un utilisateur constate.

> I'm still using the same apps that I was using 5 years ago.

## Deux tests sceptiques pour juger les promesses de l'IA

*30:05 · Demetri Spanos · critère · IA*

Premier test : existe-t-il une application excellente en elle-même qui n'aurait pas pu exister sans IA ? Second test : une très bonne application construite pour 10 % du coût, du temps ou du risque ? Il dit n'avoir vu ni l'un ni l'autre et demande qu'on lui montre des contre-exemples.

> It's amazing just standing on its own. We don't care how we got it.

## Gain de productivité réel d'une équipe avec l'IA : environ 20 %

*31:10 · Demetri Spanos · chiffre · IA*

Il mesure la valeur économique produite par une équipe en 6 mois avec l'IA par rapport à ce qu'elle aurait produit sans, et non le nombre de PR générées. Pour des équipes matures, il estime le gain autour de 20 %, pas 10 fois. Limite : il voit trois à cinq entreprises par an, loin d'un large échantillon.

> that economic value estimate uh improvement is in the ballpark of 20%.

## Une appli d'entraînement à l'appel du wapiti, construite par un non-développeur avec l'IA

*32:17 · Steve Huynh · exemple · Entreprendre et créer du contenu*

Un ami de Steve, à l'aise avec la technique mais pas développeur, a créé en vibe coding une application web mobile qui analyse l'imitation du cri pour la chasse au wapiti, et prépare une version iOS. Steve en tire un contre-argument : de l'extérieur, on ne saurait pas qu'elle a été entièrement générée.

> he was able to vibe code this app.

## Les applis générées par IA pourraient rester invisibles, comme les sites GeoCities ou Wix

*34:25 · Demetri Spanos · opinion · IA*

Une hypothèse explique pourquoi on ne voit pas d'explosion d'applications : des outils permettent de fabriquer de petits logiciels pour un besoin personnel ou un petit commerce, comme GeoCities puis Squarespace ou Wix. Des millions existent peut-être sans que personne n'en entende parler. Il la présente comme une hypothèse à vérifier sur un ou deux ans.

> It lets you bring your your personal small context and put it into a technological artifact.

## Contre-argument : des outils simples portent de vrais succès, mais le vibe code n'atteint pas encore le haut du panier

*37:08 · Steve Huynh · opinion · IA*

Les moteurs de recherche et de recommandation ne font remonter que le meilleur, et le vibe coding atteint difficilement ce niveau, ce qui expliquerait en partie son invisibilité. Steve objecte pourtant que beaucoup d'entreprises réussissent avec de simples sites WordPress, la voie la plus rapide vers un site.

> And the business can be definitely successful by using in some of these things.

## Meta aurait cherché à réembaucher des managers après des coupes massives

*37:41 · Steve Huynh · anecdote · Culture d'entreprise*

Steve rapporte des informations selon lesquelles certains groupes de Meta seraient réduits de 75 à 80 % malgré des profits records, puis l'entreprise aurait tenté de reprendre des managers qui connaissaient tous les secrets des systèmes et de ramener au management des gens passés IC. Ce sont des on-dit qu'il présente comme tels.

> trying to hire back a bunch of managers that knew where all

## Les licenciements actuels peuvent tenir au pari des dirigeants et à l'euphorie, pas seulement à l'IA

*40:28 · Demetri Spanos · opinion · Choix de carrière*

Certains dirigeants croient à un changement radical, conforté par Twitter/X qui a survécu à environ 80 % de licenciements, et se demandent s'ils pourraient en faire autant. Il y voit aussi une ressemblance d'environ 50 % avec 2007-2008, où des courbes montantes encourageaient les paris risqués avant des licenciements massifs. Il précise que c'est une spéculation, sans expertise économique.

> it feels like maybe 50% in that direction, that things are blowing up

## Steve croyait que Twitter s'effondrerait après les licenciements, et s'est trompé

*42:06 · Steve Huynh · anecdote · Culture d'entreprise*

Il jugeait que Musk ne comprenait pas la technique (notamment GraphQL) et que renvoyer presque tout le monde ferait tomber le service. Ce n'est pas arrivé, et il estime que X est peut-être plus pertinent que jamais. Il reconnaît franchement son erreur.

> I was totally one of those people that thought that Twitter was going to keel over and die. It did not.

## Les licenciements servent aussi à faire monter le cours et à écarter les faibles performeurs

*43:45 · Steve Huynh · opinion · Culture d'entreprise*

Steve soupçonne une manœuvre financière : le cours monte quand on licencie. L'occasion sert aussi de couverture pour sortir des employés peu performants ou difficiles à licencier par d'autres voies. Pour Meta, avec des profits records, il juge la coupe auto-infligée.

> using it as cover to get rid of low performers that are difficult to to fire

## Les entreprises gardent ceux qui adoptent vraiment l'IA

*44:51 · Steve Huynh · critère · IA*

Les gros contributeurs qui maîtrisent l'IA et les agents sont plus récompensés que jamais, alors qu'on imaginait six mois plus tôt remplacer les équipes par des PM avec un abonnement Claude Code. D'après ce qu'il voit, ceux qui appliquent l'IA à leur travail sont retenus, ceux qui ne contribuent pas clairement et ne s'y mettent pas risquent davantage de partir.

> people that are really leaning into AI and applying it to their current workforce, those are the people that are being retained.

## Des experts très performants démissionnent plutôt que travailler « IA d'abord »

*45:56 · Demetri Spanos · anecdote · Choix de carrière*

Être bien vu passe désormais par la performance avec l'IA. Or il connaît des spécialistes, excellents avant l'IA, qui estiment ne pas pouvoir faire leur travail avec la rigueur requise de la façon imposée et ont annoncé leur départ. Il illustre par un cas hypothétique en sécurité informatique pour ne pas identifier les personnes.

> I can't do uh my job at the level of diligence that the job demands of me using AI in the way you want me to use AI.

## Une partie de l'usage « IA » est de la mise en scène pour satisfaire une métrique

*47:01 · Demetri Spanos · anecdote · Manager et politique interne*

Des ingénieurs à qui l'on impose de fermer au moins 20 % de leurs tickets avec l'IA déclarent simplement 20 % comme faits par l'IA. Une part des récompenses liées à l'IA est donc mal dirigée : c'est une dynamique d'entreprise ordinaire.

> I have to be using AI to close at least 20% of my tickets, so I just pick 20% and call it AI

## Se juger sur les résultats : utiliser l'IA pour livrer plus et plus vite

*48:38 · Steve Huynh · conseil · Visibilité*

Les lignes de code et les tokens brûlés sont de mauvaises mesures parce que ce sont des intrants, faciles à gonfler. Ce qui compte est ce qui a été produit. Comme assurance, il conseille d'utiliser l'IA pour livrer davantage, plus rapidement.

> I think a a good way to have an insurance policy is to use AI to to ship more things at higher speed.

## Préférez-vous quatre ingénieurs sans IA, ou trois plus le salaire du quatrième en crédits IA ?

*50:51 · Demetri Spanos · question · IA*

Il pose cette question à ses clients pour cadrer l'adoption de l'IA, avec des ingénieurs juniors de niveau big tech. Elle force à comparer coût et valeur, et se repose autrement selon la taille (9 contre 10 ingénieurs). Selon lui, vers trois ou quatre, on préfère souvent quatre ingénieurs avec IA à cinq sans, pour une facture comparable, ce qui concorde avec son gain d'environ 20 %.

> would you rather have those four people without AI, or would you rather have those three of them, and then the salary of the fourth in frontier model AI credits?

## Le « data center de génies » coûtera-t-il aussi cher que les génies ?

*52:33 · Steve Huynh · question · IA*

L'IA peut travailler à toute heure, contre environ 8 heures par jour pour un humain, mais les labos publient leurs revenus et non leurs marges. Steve soupçonne qu'entre centres de données, calcul, pré-entraînement et inférence, le coût réel de remplacement d'un développeur pourrait approcher son salaire.

> I think the big thing is like is that data center of geniuses going to cost like 100 geniuses?

## L'économie du remplacement par l'IA varie selon les pays

*53:41 · Demetri Spanos · opinion · IA*

Comparer l'IA au salaire d'un jeune de 24 ans chez Google à San Francisco ne dit rien du Japon, de Shanghai, de Mumbai ou de Riyad. Les marchés du travail locaux peuvent donner des calculs très différents.

> The economics of AI uh may end up looking very different in different parts of the

## Les « interruptions de jugement » limitent les agents qui tournent 24 h sur 24

*54:47 · Demetri Spanos · opinion · IA*

Un travail utile s'arrête régulièrement jusqu'à ce qu'un arbitre dise si le résultat est vraiment bon, pas seulement bon sur le papier. L'IA peut faire tout ce qu'on a demandé, par exemple passer les styles en rouge, et l'on découvre ensuite que la demande était mauvaise. On ignore encore jusqu'où un LLM juge peut remplacer ce jugement humain.

> how frequently are there uh what I call judgment interrupts where the process has to stop

## En externalisation, confier à l'équipe distante un périmètre de bout en bout

*58:36 · Steve Huynh · conseil · Leadership*

Chez Amazon, il a vu trois ou quatre fois le même cycle : externaliser pour réduire les coûts, dérive sur ce qu'il faut construire, communication cassée, délais ratés, visites sur place, puis retour au pays. La division « nous avons les idées, vous implémentez » ne marche pas ; il faut que l'équipe distante soit propriétaire d'un sujet de haut en bas.

> The best way to do outsourcing is to actually have the team own something from top to bottom.

## Débloquer les agents quelques heures plus tôt ne change peut-être pas grand-chose

*59:41 · Demetri Spanos · opinion · Productivité*

Des décideurs répartis sur tous les fuseaux permettraient de trancher à toute heure. Demetri doute que gagner 4 heures sur une décision compte beaucoup quand la génération de l'artefact est déjà si rapide, même si certains pensent le contraire.

> I do wonder if it makes much of a difference getting that decision 4 hours earlier than you would otherwise.

## Faire tourner des agents en permanence ne fait pas livrer plus de choses qui comptent

*1:01:17 · Demetri Spanos · opinion · Productivité*

Beaucoup d'ingénieurs ressentent de l'anxiété dès que leurs abonnements IA sont inactifs, et certains se lèvent à 3 h pour débloquer leurs agents. Il compare cela à l'état d'esprit du jeu Factorio : maximiser la chaîne de production. Selon son avis subjectif, ces gens ne livrent visiblement rien de meilleur que les autres.

> I don't see those people obviously shipping more stuff than matters than people who don't do that.

## L'IA permettra-t-elle un système complexe sans aucune dette technique ?

*1:02:56 · Steve Huynh · question · Technique et métier*

Steve cite Steve Yegge, qui travaille sur un jeu depuis 20 ans et voit désormais, grâce aux agents, comment vider un backlog qu'il triait selon ce qu'il ferait avant de mourir. Il demande à Demetri si le zéro défaut et zéro dette devient possible ; Demetri répond qu'il est sceptique.

> is there a world, and I'd love to get your take on this, where with AI we can have a concept of a a piece of code, a defect-free system

## Si une tâche n'a jamais été faite, c'est en soi une information sur sa valeur

*1:04:01 · Demetri Spanos · opinion · Productivité*

Vider avec l'IA un backlog de milliers de tickets Jira : ils y sont parce qu'il y avait toujours plus important. Les ambitieux sous-estiment ce signal ; l'IA change le calcul du coût, mais la question devient quelle valeur business on tire de ces tickets. Le principal gain est peut-être la tranquillité d'esprit d'une base propre.

> we underestimate the informative the information carried by the fact that you haven't done it yet.

## Amazon planifie chaque année (OP1/OP2) et trace une ligne sous les projets finançables

*1:06:12 · Steve Huynh · anecdote · Culture d'entreprise*

On propose tous les projets possibles de l'année suivante et on les chiffre ; les effectifs ne permettent souvent d'en faire qu'environ 10 sur 35 identifiés. Beaucoup de temps se passe sur la frontière, où chacun plaide pour son projet. Recruter des développeurs qui passent la barre est coûteux et long, d'où la limite.

> we propose all of these different projects that we could do for the upcoming year.

## Utiliser l'IA pour prototyper les projets juste sous la ligne

*1:08:55 · Demetri Spanos · méthode · Technique et métier*

Après s'être engagé sur les 10 priorités, prototyper les projets 11, 12 et 13 pour voir si cela change la décision. L'IA fait monter d'un cran chaque stade : une discussion de café devient une ébauche cliquable, l'ébauche un prototype, le prototype un pilier avec des fonctions annexes. Cela repousse jusqu'où l'on capte de la valeur dans la liste avec les mêmes personnes.

> we're going to build prototypes of 11, 12, and 13 just to see whether that changes our minds

## Planifier au-delà de 6 mois a peu de sens

*1:10:38 · Steve Huynh · opinion · Productivité*

La liste annuelle de projets est idéalisée : on cadre dans l'ambiguïté, puis les projets 1, 3 et 5 explosent en périmètre et les 7, 8, 9 ne se font jamais, ce qui rend les marchandages inutiles. Avec la vitesse actuelle de l'IA, le monde d'il y a six mois est déjà différent.

> if you're doing planning past 6 months, like what are you doing anyways?

## Ne pariez pas l'avenir de l'équipe sur un workflow IA présumé stable

*1:11:44 · Demetri Spanos · conseil · IA*

Les orchestrateurs sont passés en six mois à des versions avec boucles puis essaims, et une autre rupture est probable dans six mois. Investissez des ressources à court terme pour explorer ces outils, mais ne croyez pas avoir trouvé la méthode définitive.

> I would not bet my team's future on that even though I would invest my team's resources in the short term to explore that.

## Des startups qui ont pivoté vers un outil à la mode ont vu leur base s'évaporer

*1:12:52 · Steve Huynh · anecdote · Entreprendre et créer du contenu*

Steve cite des fondateurs passés par YC qui, six mois plus tôt, avaient pivoté pour installer OpenClaw chez les clients ; ce créneau s'est en bonne partie éteint. Il en tire la question de comment bâtir une entreprise sur des sables aussi mouvants.

> how can you build a business on such shifting sands?

## Viser une niche que les modèles n'absorberont pas, où marque et distribution comptent

*1:14:34 · Demetri Spanos · conseil · Entreprendre et créer du contenu*

Un outil IA générique risque d'être intégré par les labos frontière en quelques mois. Ses connaissances visent des niches, comme réserver des voyages exotiques à 50 000 dollars très complexes à coordonner, jusque-là trop petites pour justifier une appli. L'appli est facile ; la difficulté est la marque, l'accès, le marketing et la distribution.

> And then it's just uh brand and access and marketing and distribution, right?

## Traiter le LLM comme une « calculatrice de texte » avec des questions étroites

*1:16:50 · Demetri Spanos · méthode · IA*

Plutôt que de donner toutes les données à l'IA, lui poser sur chaque enregistrement des questions très précises : quel est le nom, demande-t-on un remboursement, est-on dans la garantie, y a-t-il un numéro de rappel. Exiger un JSON avec score de confiance ou « indéterminé », puis croiser avec un document de politique et traiter le reste en code déterministe. Utile dans les secteurs traditionnels (mines, bois, textile), où cette idée est encore peu connue.

> have the LLM just ask it a one very narrow question.

## Isoler l'IA dans le pipeline et garder le reste en code déterministe

*1:17:54 · Demetri Spanos · méthode · Technique et métier*

Enchaîner de petits calculs LLM isolés, puis les traiter avec du code ordinaire (approche que Jev pousse plus loin avec des données structurées). On localise ainsi où des bizarreries peuvent survenir et où le contrôle qualité est nécessaire ; le reste est de l'ingénierie logicielle classique.

> you have isolated injection of AI into your pipeline and then deterministic ordinary code processing thing the rest of the way.

## Ne pas brûler un gros modèle pour une tâche que du calcul simple ou un classifieur fait

*1:19:00 · Steve Huynh · opinion · Technique et métier*

Chaque prompt consomme une quantité non négligeable d'électricité, peut-être de source polluante : demander 2 + 2 à un LLM est la mauvaise façon. Steve aime l'idée d'un classifieur aux décisions prédéterminées qui renvoie une distribution et ne fait pas exploser le périmètre.

> The terrible way to do it is to load it up into these transformers

## Les nouveaux modèles élargissent le périmètre : on demande un sandwich, ils refont la cuisine

*1:19:33 · Steve Huynh · exemple · IA*

Steve rapporte la formule d'un ami sur les modèles qui en font beaucoup trop. Il cite aussi les robots de service client qu'on détourne pour écrire du code et profiter de tokens gratuits ; des primitives bornées empêcheraient cela.

> these new models, when you go and ask it to do the equivalent of make you a sandwich, it like blows up scope so much that it starts to remodel your kitchen.

## Brancher un LLM sans structure sur des clients est une erreur

*1:20:06 · Demetri Spanos · opinion · Technique et métier*

Traiter des messages libres de clients avec un LLM généraliste invite aux problèmes, même si c'est très facile à brancher. Steve et lui citent les garde-fous nécessaires, l'injection de prompt, les failles de sécurité, les clients qui font coder le bot de service après-vente et une mauvaise expérience utilisateur.

> A fool's errand is using like unstructured LLM's to handle unstructured human input in a like in a business chat

## Question à se poser sur un produit d'IA : quel est son fossé défensif ?

*1:21:47 · Steve Huynh · opinion · Entreprendre et créer du contenu*

Steve est très optimiste sur Jev mais juge que les labos frontière vont vite l'acheter ou développer l'équivalent. Il se demande aussi si un prix aussi bas est tenable pour l'entreprise.

> I wonder what sort of moat did they have around this type of work.

## Se tenir à jour en suivant directement des chercheurs

*1:23:26 · Demetri Spanos · méthode · Apprentissage*

Pour les derniers jours, il passe par X et en partie Bluesky, et suit des chercheurs comme Andrej Karpathy et Jeremy Howard. En partant d'eux et en suivant les recommandations, on tombe sur tout un groupe dont on observe les discussions au quotidien. Il ajoute des voix du métier sur l'aspect business, dont Steve.

> just following a cluster of people and seeing what they're talking about on a on a day-to-day basis.

