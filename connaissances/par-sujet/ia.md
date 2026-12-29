# IA

IA, agents, avenir du métier, outils.

Sous-thèmes, avec le nombre de fiches et la ligne où ils commencent :

- Progrès de l'IA : où elle en est, ses limites et jusqu'où elle ira (35 fiches, ligne 19)
- Ce qui résiste à l'IA : responsabilité, goût, contexte et style maison (26 fiches, ligne 381)
- Juger les promesses : productivité réelle, battage et preuves (36 fiches, ligne 661)
- Emplois et marché : remplacement, augmentation et licenciements (24 fiches, ligne 1033)
- Juniors, intermédiaires et seniors : qui est exposé et comment former la relève (20 fiches, ligne 1287)
- Rester employable : quoi faire dans sa carrière (39 fiches, ligne 1497)
- Le nouveau métier : chef d'équipe d'agents, rôles produit et généralistes (32 fiches, ligne 1907)
- Travailler avec des agents de code : pratiques, contexte et garde-fous (66 fiches, ligne 2231)
- Agents personnels, contenu et usages de l'IA au-delà du code (35 fiches, ligne 2887)
- Économie de l'IA : coûts, bulle, concurrence et avenir du logiciel (28 fiches, ligne 3239)
- Société : partage de la valeur, éducation, droits d'auteur et sécurité (17 fiches, ligne 3529)

## Progrès de l'IA : où elle en est, ses limites et jusqu'où elle ira

### Début 2023 : l'IA en est à l'ère du modem et ne raisonne pas vraiment

*Steve Huynh · opinion*

Il jugeait que les LLM simulent bien la réponse attendue sans vraiment raisonner, donc ne pas les employer quand les conséquences sont lourdes, mais comme bon point de départ. Il rappelle qu'on est au tout début.

> I would think about using them as a way to generate a good start

Source : [What If I Can't Handle The Pressure?, 6:00](https://www.youtube.com/watch?v=24zp6pabmrk&t=360s)

### (2023) L'IA rend plus efficace au niveau du code, mais spécifier précisément reste de la programmation

*Steve Huynh · opinion*

Les ingénieurs cherchent depuis toujours à s'automatiser (langages, compilateurs, objets, scripts) sans avoir disparu. Il voit l'IA générative, plutôt de type Copilot dans l'IDE, comme un gain d'efficacité. Recueillir des exigences assez précises pour couvrir les cas limites et les pannes, c'est déjà coder, en anglais courant ou en langage de programmation.

> Gathering crisp requirements at sufficient levels of detail to handle all Corner cases and failure cases is essentially coding

Source : [What's The Biggest Sacrifice You Made In Order To Succeed?, 1:06](https://www.youtube.com/watch?v=6cxK0CCnfy8&t=66s)

### (2023) La limite des LLM : ils ne savent pas quand ils se trompent

*Steve Huynh · opinion*

Ils font de la reconnaissance de motifs sans garantie que les données d'entraînement soient justes ni qu'ils aient vu votre problème. Il doute qu'ils sachent trouver et corriger un bug en production dans plus de cent mille lignes réparties sur une douzaine de microservices ; le jour où ils le pourront, il aura peur.

> as of now these things don't know if they're wrong

Source : [What's The Biggest Sacrifice You Made In Order To Succeed?, 1:38](https://www.youtube.com/watch?v=6cxK0CCnfy8&t=98s)

### En 2024, l'IA ne l'inquiétait pas : limites d'apprentissage et pas de profits

*Steve Huynh · opinion*

Les LLM n'apprenaient pas seuls de compétences nouvelles, on ne peut pas prévoir la prochaine percée, et personne ne gagnait d'argent hors des vendeurs de pelles comme Nvidia. Il voyait plutôt des assistants qui amplifient nos capacités et dont on vérifie le travail (avis daté de septembre 2024).

> show me a company that has actually replaced devs with AI I'll wait

Source : [Are Junior Developers Screwed?, 3:14](https://www.youtube.com/watch?v=IMiYawxC6EU&t=194s)

### L'IA est un assistant ; l'AGI n'est pas pour sa génération

*Steve Huynh · opinion*

Position d'octobre 2024, dans la lignée de Yann LeCun : les LLM exploitent le langage, qui n'est pas la réalité, et ne capturent que nos descriptions imparfaites du monde. Aucun métier n'a encore été décimé (le support client étant peut-être menacé) et l'AGI n'arrivera pas, selon lui, de son vivant.

> we are a long way from artificial general intelligence when and if that ever comes I think no job is safe

Source : [Is AI Going To Take Your Dev Job?, 9:19](https://www.youtube.com/watch?v=oAdDPtj0svc&t=559s)

### En 2025, les progrès des LLM lui paraissent ralentir et ciblés sur le code

*Steve Huynh · opinion*

La nouveauté n'impressionne plus autant qu'aux premiers GPT, et beaucoup d'avancées viennent de l'effort mis spécifiquement sur ce qui accélère le développement logiciel.

> I would not be blown away in the same way that I was when the first GPTs came out.

Source : [Vibe Coding Is The Only Future - Steve Yegge, 17:40](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1060s)

### Encore deux doublements par quatre attendus, soit 16 fois plus intelligent

*Steve Yegge · chiffre*

Yegge estime que les données disponibles permettent deux cycles de plus ; ensuite on ne sait pas : ralentissement, et il faudra apprendre à harnacher l'IA comme l'électricité, ou accélération si l'IA aide à son propre développement.

> smarter LLM just given the amount of data that we know is available.

Source : [Vibe Coding Is The Only Future - Steve Yegge, 19:54](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1194s)

### Douter de l'IA ressemble au déni face aux compilateurs

*Steve Yegge · opinion*

On disait que les compilateurs n'écriraient jamais l'assembleur aussi bien qu'un humain ; ils l'ont vite dépassé. Aujourd'hui l'IA reste peu fiable, mais ceux qui en concluent qu'elle n'y arrivera jamais sont selon lui dans le déni par peur.

> Compilers will never be as smart as a human being at writing assembly language.

Source : [Vibe Coding Is The Only Future - Steve Yegge, 23:15](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1395s)

### Il restera un humain dans la boucle, mais il devra être de plus en plus exceptionnel

*Philip Su · opinion*

L'IA sera un jour un bon chef d'équipe d'agents. Il rappelle qu'en 18 mois les LLM sont passés des haïkus à des retours utiles sur des PR, et que les manques actuels seront selon lui comblés en quelques années.

> It's just a question of how exceptional of a human that person is going to be eventually.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 43:05](https://www.youtube.com/watch?v=BgE6yfblex0&t=2585s)

### Cette fois c'est différent, car les machines deviennent générales

*Philip Su · opinion*

Il admet que les prédictions de fin des emplois ont toujours été fausses. Mais si des ordinateurs généralistes font mieux que nous et qu'on ne peut pas se reconvertir dans un domaine qu'ils ne font pas, certaines personnes ne pourront plus rien produire de commercialement compétitif.

> we can't easily retrain into yet another field the computer hasn't done.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 14:58](https://www.youtube.com/watch?v=BgE6yfblex0&t=898s)

### Les limites « fondamentales » des LLM ne protègent pas la majorité

*Philip Su · opinion*

Certains experts, comme Yann LeCun, jugent les LLM fondamentalement incapables de certaines choses. Même si c'est vrai, la plupart des gens ne font pas partie de ceux que l'IA ne pourra pas dépasser ; dès Deep Blue, la machine battait aux échecs la plupart des humains.

> there are definitely people that AI will not be able to exceed for a long time. But most of the world is not that type of people.

Source : [The Career Bet Every Engineer Must Make, 5:31](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=331s)

### L'IA n'a pas à battre le meilleur humain, seulement la plupart

*Philip Su · opinion*

Demander s'il existera toujours un humain meilleur que l'IA est la mauvaise question : il y en aura dans chaque domaine. Si l'IA fait mieux que 90 % des gens (par exemple 90 % des managers), elle peut déjà les remplacer.

> But if it still is better than 90% of the people in any any one domain, 90% of managers, let's say.

Source : [The Career Bet Every Engineer Must Make, 6:05](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=365s)

### Le point de bascule économique : faire mieux que beaucoup de gens

*Incertain · critère*

L'IA n'a pas besoin d'être plus drôle que Dave Chappelle, seulement plus drôle qu'un open mic moyen. La transformation économique et de la main-d'œuvre commence dès qu'elle dépasse un grand nombre de personnes, pas tous les humains.

> It becomes economically transformative and workforce-wise completely disruptive the moment it tips something.

Source : [The Career Bet Every Engineer Must Make, 41:00](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=2460s)

### Distinguer les limites temporaires de l'IA des limites fondamentales

*Steve Huynh · opinion*

Selon Steve, le code s'est révélé une limite temporaire. La responsabilité est une limite fondamentale : on ne peut pas punir une IA, donc elle ne peut se porter garante. La question reste ouverte pour l'humour ou un produit qui « sonne juste ».

> Fundamental limitations like accountability. You can't punish an AI.

Source : [Why Promotions Can Quietly Kill Great Engineers, 41:59](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2519s)

### Il suffit qu'une limite dure plus longtemps que ta carrière

*Steve Huynh · conseil*

Pour quelqu'un, une limite temporaire de l'IA qui ne serait levée qu'après sa vie active équivaut à une limite fondamentale : il lui suffit de la distancer le temps de sa carrière. La situation de ses enfants serait une autre histoire.

> So I just need to outrun it for my my working career

Source : [The Career Bet Every Engineer Must Make, 7:13](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=433s)

### Le « goût » est la dernière ligne de repli

*Steve Huynh · opinion*

Après les limites sur les maths ou les exigences, l'argument actuel est que les humains resteront grâce au goût et à l'expérience qu'on ne peut pas compresser. Steve dit ne plus être dans ce camp du déplacement des buts et pose la question : limite temporaire ou fondamentale ? Il cite Boris de Claude Code, qui n'écrit plus de code et fait faire la première revue par l'IA.

> I think that the current goalpost moving, now that I'm not in that group, is humans will never be replaced because of taste.

Source : [The Career Bet Every Engineer Must Make, 24:27](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1467s)

### Le « goût » comme rempart contre l'IA est probablement temporaire

*Philip Su · opinion*

Chacun croit son goût unique, mais les artistes apprennent aussi en regardant d'autres œuvres. La plupart des professionnels ne font pas un travail unique et sont facilement remplaçables ; il y a des exceptions. Même sans goût, une IA peut produire 10 000 variantes et garder les deux qui marchent.

> I think it is temporary. There will always be some people who have genuinely great ideas,

Source : [The Career Bet Every Engineer Must Make, 24:27](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1467s)

### Steve a sans cesse déplacé la barre avant de se mettre à l'IA

*Steve Huynh · anecdote*

Steve dit avoir été un « luddite » : il affirmait (vers 2023-2024) que l'IA ne saurait pas résoudre des questions LeetCode, ni des olympiades de maths, ni préciser les exigences, coder, traiter un ticket en écrivant le code, corriger un bug et le livrer, ou découper un document d'exigences métier et en traiter les points. À chaque fois elle y est arrivée. Il distingue désormais les limites temporaires des limites fondamentales et admet s'être chaque fois raccroché à la prochaine limite temporaire : le problème, c'était lui qui répétait qu'elle ne pouvait pas. Il aurait donné moins de 1 % de chances à une réponse de l'IA sur Navier-Stokes en 2026, ce qui est arrivé. Il a traversé une crise en voyant que son travail de carrière serait repris, puis a décidé de s'y investir et utilise beaucoup Claude Code et Codex ; une estimation de 3 mois pour changer un bouton devient immédiate. Les versions datent la bascule différemment : fin 2025 dans l'une, janvier-février dans l'autre.

> Every time I move the goal post, I just latched on to the next temporary limitation.

> I realized I was just moving the goalpost.

> This is just a big change of what's going on. I need to like lean in and figure out what's going on.

> I found myself moving the goal posts quite a bit.

> I'm like, "Wait a second. I'm the problem here. I'm the one that's saying that it can't do these things."

Sources : [The Career Bet Every Engineer Must Make, 6:41](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=401s) ; [Why Promotions Can Quietly Kill Great Engineers, 43:43](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2623s) ; [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:05:31](https://www.youtube.com/watch?v=q3ca41YIZjc&t=3931s) ; [How Engineers Become Invaluable (AI Can't Do This), 16:41](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1001s) ; [Casey Muratori Doesn’t Care About AI (Here’s Why), 2:11](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=131s)

### Les humains saisissent mal la croissance exponentielle de l'IA

*Incertain ; Tuomas Artman · opinion*

L'esprit humain comprend mal l'exponentielle. Trois ans plus tôt, l'IA ne faisait presque rien et aucun agent n'écrivait une ligne de code ; aujourd'hui ils livrent des fonctionnalités et des compilateurs. Si le rythme se maintient trois ans de plus, on ne peut pas imaginer ce qu'ils feront.

> Human minds are incapable of understanding exponential growth. (Incertain)

> human minds are incapable of of understanding exponential growth. (Tuomas Artman)

Sources : [Why We Can't Comprehend What AI Will Do in 3 Years, 0:00](https://www.youtube.com/watch?v=g06JWNE5V_A&t=0s) ; [Why Promotions Can Quietly Kill Great Engineers, 43:08](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2588s)

### Les LLM progressent aussi en raisonnement informel d'ingénieur, sans métrique pour le prouver

*Demetri Spanos · opinion*

On parle surtout des progrès en code et en tickets fermés, qui sont quantifiables. Demetri juge subjectivement que le raisonnement large s'améliore aussi nettement, même s'il ne peut pas le chiffrer. C'est ce qui décidera jusqu'à quand on peut se passer des fondamentaux.

> We don't have good metrics for the the broader reasoning powers yet, but just my own subjective opinion is that they're getting substantially better there as well.

Source : [What Senior Engineers Are Actually Doing About AI, 10:28](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=628s)

### De l'autocomplétion aux agents : le déclic des deux derniers mois

*Philip Su · anecdote*

Philip utilise l'IA pour coder depuis un peu plus de deux ans, depuis Copilot, qui ne faisait alors gagner qu'un peu de temps et laissait ses collègues sceptiques. Vers janvier 2026, il observe un réveil : les sceptiques admettent que l'IA peut faire un travail logiciel important et plus seulement compléter des lignes.

> I had a tough time convincing many former co-workers that AI was going to play a significant part in their code.

Source : [The Career Bet Every Engineer Must Make, 1:06](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=66s)

### Les gens sérieux datent l'utilité réelle des agents à fin 2025

*Casey Muratori · opinion*

D'après ce qu'il entend, l'outillage agentique ne fonctionne vraiment que depuis novembre-décembre 2025 : on ne peut pas exiger de grands résultats en mars 2026, et ceux qui annonçaient 10x avaient forcément tort. Un gain de 10 ou 20 % serait déjà très bien.

> It doesn't have to be 10x to be something.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:06:42](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4002s)

### L'IA sortait à peine du stade de « l'ours qui danse » : laisser un an aux chercheurs sérieux

*Casey Muratori · opinion*

Expression de Dimitri : quand un ours danse, on s'émerveille sans juger la danse. Les chercheurs honnêtes ne parlent de résultats réels que depuis peu ; Casey leur accorde un an avant de juger, et ne veut pas critiquer un outil qu'il n'utilise pas.

> it's like if a bear dances, you're just really happy to see that it danced

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:14:24](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4464s)

### Passer le test de Turing : l'exploit le plus impressionnant, presque passé inaperçu

*Casey Muratori · opinion*

Pour Casey Muratori, franchir le test de Turing, barrière majeure restée sans aucune piste pendant des décennies, est le plus impressionnant : depuis GPT-4, on peut poser des devinettes absurdes sur une situation inventée (un dinosaure violet devant un miroir qui change le violet en noir) avec de bonnes chances de réponse juste. L'exploit est passé presque inaperçu, aussitôt remplacé par la question des emplois à supprimer ou remplacer, ce qu'il regrette. Il doute qu'une future prouesse de l'IA l'impressionne autant.

> that was the coolest thing that I've seen from AI

> that was really like the most impressive thing I've seen for AI

Sources : [We Passed the Turing Test and Nobody Celebrated, 0:00](https://www.youtube.com/watch?v=juGgKrh-mcc&t=0s) ; [Casey Muratori Doesn’t Care About AI (Here’s Why), 43:26](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2606s)

### Le test de Turing a été franchi sans que personne ne le fête

*Steve Huynh · opinion*

Enfant des années 80, il se souvient que dans les années 90 des bricolages en Perl à base de si-alors n'y arrivaient pas et que cela semblait presque impossible. On l'a largement dépassé et on n'en parle plus.

> the Turing tests, yes, was actually a really big barrier that we just flew through

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 41:45](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2505s)

### On surestime le moment et on sous-estime la pente

*Aneesh Chopra · opinion*

À propos d'Open Claw, Aneesh reprend une idée de Karpathy : l'outil du moment est trop commenté, mais ce qu'il annonce ne l'est pas assez, et parler d'AGI est exagéré.

> people are overestimating the point but underestimating the slope.

Source : [The New Career Map for Software Engineers, 37:55](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=2275s)

### Un problème lointain en apparence : des percées qui bouleversent d'abord un métier spécialisé

*Demetri Spanos · opinion*

Les résultats en maths et physique secouent d'abord la recherche, et un non-spécialiste peut se croire épargné. Il invite à y voir un signal de progression qui finira par toucher d'autres métiers exigeants, après le code.

> very very tricky mathematical and scientific problems now seem to be within range.

Source : [How Engineers Become Invaluable (AI Can't Do This), 2:45](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=165s)

### Les percées de l'IA en maths annoncent une montée en compétence dans d'autres domaines difficiles

*Demetri Spanos · opinion*

Après le code début 2026, l'IA attaque les maths de haut niveau et une partie de la physique. Même si la recherche mathématique ne vous concerne pas, ce sont des paliers vers une compétence élevée dans d'autres domaines exigeants, peut-être la biologie ou la cryptographie.

> these are incremental steps to high level competence in other other tricky and important domains.

Source : [How Engineers Become Invaluable (AI Can't Do This), 3:51](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=231s)

### L'IA n'a pas encore montré qu'elle pose les questions fondatrices

*Demetri Spanos · opinion*

Il n'a rien vu d'équivalent à l'invention du calcul ou des probabilités. Selon lui, l'essentiel du bénéfice pour l'humanité vient de la formulation des idées de base, pas des questions subtiles en bordure de la théorie, pourtant les plus difficiles.

> most of the benefit to humanity at large comes from the formulation of the foundational ideas and the basic questions.

Source : [How Engineers Become Invaluable (AI Can't Do This), 12:44](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=764s)

### En maths, poser le problème compte souvent plus que la solution

*Demetri Spanos (nom déduit) · opinion*

Le médaillé Fields Hugo Duminil-Copin dit que les résultats publiés par OpenAI ont anéanti son domaine de recherche : ces problèmes servaient de phares pour cartographier le paysage mathématique, et les grandes avancées résident souvent dans leur formulation.

> A lot of the big advances are in posing the problem

Source : [AI Just Annihilated Math (Or did it?), 0:00](https://www.youtube.com/watch?v=y9asq1ttOTk&t=0s)

### L'IA sépare la réponse de la compréhension

*Demetri Spanos (nom déduit) · opinion*

Jusqu'ici, obtenir une réponse obligeait à cultiver l'intuition et la compréhension. Pouvoir avoir le résultat sans construire ce chemin est un problème entièrement nouveau pour la communauté mathématique, et beaucoup en sont à juste titre bouleversés.

> we never had a separate way to get an answer without also cultivating the human intuition and understanding

Source : [AI Just Annihilated Math (Or did it?), 0:32](https://www.youtube.com/watch?v=y9asq1ttOTk&t=32s)

### L'IA va exploiter longtemps les problèmes résolubles avec les connaissances actuelles mais trop fastidieux pour un humain

*Demetri Spanos · opinion*

Il ne sait pas si l'IA inventera de nouveaux champs théoriques. Il pense qu'il existe une vaste catégorie de problèmes faisables avec ce qu'on sait déjà mais que personne ne fait tant c'est laborieux, par exemple relier les résultats de mille articles à la fois, et que l'IA continuera d'y puiser.

> there is a large group of problems that are in principle doable with what we already know; but doing it with what we already know is so tedious that no human does it.

Source : [How Engineers Become Invaluable (AI Can't Do This), 17:47](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1067s)

### Il envisage que certains résultats de l'IA dépassent la compréhension humaine

*Steve Huynh · opinion*

Il se demande si l'on finira par ne plus pouvoir expliquer des résultats trop vastes pour une tête humaine, et par ne regarder que leur utilité.

> we lose that that explainability, that comprehensibility.

Source : [How Engineers Become Invaluable (AI Can't Do This), 20:33](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1233s)

### Juger l'impact de l'IA à l'aune de gains concrets plutôt que de théorèmes célèbres

*Demetri Spanos · exemple*

Exemple hypothétique : de meilleures solutions au voyageur de commerce pour la logistique d'Amazon qui réduiraient le carburant de 5 % seraient un résultat majeur à cette échelle, et compteraient plus pour les gens qu'une conjecture résolue.

Source : [How Engineers Become Invaluable (AI Can't Do This), 21:05](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1265s)

### Les nouveaux modèles élargissent le périmètre : on demande un sandwich, ils refont la cuisine

*Steve Huynh · exemple*

Steve rapporte la formule d'un ami sur les modèles qui en font beaucoup trop. Il cite aussi les robots de service client qu'on détourne pour écrire du code et profiter de tokens gratuits ; des primitives bornées empêcheraient cela.

> these new models, when you go and ask it to do the equivalent of make you a sandwich, it like blows up scope so much that it starts to remodel your kitchen.

Source : [What Senior Engineers Are Actually Doing About AI, 1:19:33](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=4773s)

## Ce qui résiste à l'IA : responsabilité, goût, contexte et style maison

### L'IA ne peut pas répondre de ses actes : la responsabilité reste humaine

*Steve Huynh · opinion*

L'IA peut être chargée du travail mais ne peut pas en répondre : elle ne subit pas les conséquences (on ne peut pas la « virer » si elle gère mal ton argent), et l'humain reste redevable de ce qui est critique. Pour Steve, c'est par définition ce que les LLM ne remplaceront pas : on étend la responsabilité humaine à ce que la machine a créé, et c'est là que se situe la grande tension. Exemples : un incident public chez Amazon où l'IA a supprimé une base ou quelque chose d'approchant, après quoi un senior devait relire chaque code ; les radiologues, non remplacés malgré des données d'entraînement abondantes, en partie parce qu'un médecin engage son nom sur le diagnostic et assume l'erreur ; le logiciel spatial, testé un ordre de grandeur de plus par ligne de code que l'industrie courante, car il n'y a qu'un essai.

> AI can be responsible for the work, but it can't be accountable for the work.

> He has to put his good name on the MRI that he's reading, and if he says it's cancer and it's not,

> A machine or a piece of code cannot be accountable.

Sources : [If You're Worried About Layoffs in 2027, Watch This, 2:13](https://www.youtube.com/watch?v=7jKH8ROESz0&t=133s) ; [The Career Bet Every Engineer Must Make, 8:19](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=499s) ; [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 25:47](https://www.youtube.com/watch?v=frqiUkjxAOE&t=1547s)

### Droit, syndicats et statut juridique : la responsabilité des agents reste à trancher

*Philip Su ; Philip Su (nom déduit) · opinion*

La réglementation et les syndicats maintiennent des humains (ex. le métro télécommandé de Londres avec un conducteur inutile plus un accompagnant). Quelqu'un finira par causer un désastre avec un agent et les tribunaux devront juger : par exemple, si une Tesla louée de façon autonome comme robotaxi blesse quelqu'un, la faute revient-elle au propriétaire ou au constructeur ? Philip Su ne sait pas comment ce sera partagé. Il imagine qu'un statut juridique de personne pour l'IA, comme celui accordé aux entreprises, pourrait un jour rétablir la responsabilité.

> So, I do think you're right that regulatory and union-like behavior will happen

> I do think that people will increasingly use agents in a way that will bring this legal question

Sources : [The Career Bet Every Engineer Must Make, 9:27](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=567s) ; [The AI Liability Question Nobody Has Answered Yet, 0:00](https://www.youtube.com/watch?v=T-mTVcY-HDc&t=0s)

### Quand une responsabilité lourde est en jeu, l'écart entre 80 % et 100 % reste énorme

*Demetri Spanos · opinion*

Même entre 95 % et 100 % l'écart compte, par exemple pour les impôts ou le droit où les 5 % ratés coûtent cher. Les humains ne sont pas fiables à 100 % non plus, mais on sait mieux contrôler la qualité d'un humain que celle d'une IA.

> responsibility attached, the difference between 80% and 100% is still very large

Source : [How Engineers Become Invaluable (AI Can't Do This), 45:45](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2745s)

### Pour les impôts ou le droit, la question n'est pas si l'IA y arrive mais si l'on accepte le risque des 5 %

*Demetri Spanos · opinion*

Pour sa propre entreprise, il ne doute pas qu'elle ferait souvent l'affaire ; il refuse de courir le risque du cas raté, coûteux dès que la loi est en jeu.

> the 5% case with anything involving the law is is pretty bad.

Source : [How Engineers Become Invaluable (AI Can't Do This), 45:13](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2713s)

### L'IA atteint 80 % de qualité mais difficilement le top 1 %

*Stefan Mai · opinion*

Les utilisateurs ne veulent pas d'un produit IA juste à 90 %. L'IA enseigne beaucoup d'informations mais modélise mal l'intuition d'un élève et ses erreurs, ce que fait un bon professeur empathique ; Stefan ne sait pas si cette limite est temporaire ou fondamentale.

> really great at achieving the 80% quality, but getting AI to make something that's, you know, that top 1% is really hard to do.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 49:16](https://www.youtube.com/watch?v=58mpmDJkFI8&t=2956s)

### Les projets modestes se génèrent presque seuls, pas ceux proches de l'état de l'art

*Demetri Spanos · opinion*

Pour des projets de quelques dizaines de milliers de lignes, avec des buts et une qualité attendue modérés, il juge qu'on peut désormais payer et obtenir un résultat correct. Près de l'état de l'art (ray tracing, mécanismes d'attention, valorisation d'options), savoir quoi faire reste le difficile et les résultats sont incertains. Ses budgets clients les plus élevés (50 000 à 100 000 dollars) ne changent rien : des experts avec 15 ans d'expérience produisent une bien meilleure architecture, tout en profitant de l'accélération des LLM.

> It is still iffy anywhere that you're trying to do something close to the state of the art.

Source : [What Senior Engineers Are Actually Doing About AI, 21:55](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=1315s)

### Pour le code, il mise sur l'analyse statique ciblée plus que sur les LLM actuels

*Steve Huynh · opinion*

Il attendait de l'IA qu'elle découvre des liens inattendus entre domaines. Des milliards de lignes internes chez Amazon, absentes de l'entraînement, ne tiennent pas dans un contexte d'un million de tokens.

> static analysis with direct prompts right or looking for a specific thing ultimately I think is going to be more powerful

Source : [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 41:44](https://www.youtube.com/watch?v=LLUldqkvS6g&t=2504s)

### Il n'est pas convaincu que les agents remplaceront les développeurs seniors

*Steve Huynh · opinion*

Contextes limités, coût de calcul qui croît très vite et milliards de lignes internes absentes de l'entraînement le font douter. On gère les agents comme des stagiaires qui codent et testent, mais il ne voit pas encore un agent juger à la place du développeur.

> are truly going to be able to replace senior devs and above.

Source : [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 43:29](https://www.youtube.com/watch?v=LLUldqkvS6g&t=2609s)

### L'IA aide à démarrer une startup, moins à la faire passer à l'échelle

*Sundas Khalid · opinion*

Le vibe coding peut suffire à petite échelle, par exemple pour éviter à un PM d'embaucher un ingénieur pour un premier site. Pour faire grandir le produit, l'expérience en big tech lui fait penser que l'IA sera bien moins efficace qu'à la première étape.

> when it comes to scaling that startup and taking it next step, AI is not going to be that efficient

Source : [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 25:01](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=1501s)

### Régler une configuration système est un très mauvais usage de l'IA

*Steve Huynh · opinion*

La configuration d'un plan de contrôle est un espace à très grand nombre de dimensions, comme les innombrables paramètres de FFmpeg. Le raisonnement d'une IA est une recherche dans un espace, et elle ne peut pas rassembler tout le contexte nécessaire pour choisir de bonnes valeurs.

> I think it's a terrible freaking use case for AI.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 49:32](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2972s)

### Une IA chargée du rééquilibrage pourrait faire tomber le système comme un humain

*Casey Muratori · exemple*

Scénario : on lui confie la table d'alias du répartiteur de charge, avec alerte à un opérateur en cas de doute. Elle a sans doute lu le comportement de Route 53 mais, réduisant tout à des statistiques, peut ne pas en déduire l'ordre des opérations.

> that's an easy way that an AI could instantly take down the entire system

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 52:51](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=3171s)

### L'IA réussit le travail bien délimité, mal le style maison

*Steve Huynh · opinion*

Selon Steve, sur une tâche bien circonscrite dont la manière importe peu, les modèles sont très bons. Ils se conforment mal aux façons de faire propres à une entreprise, et quelqu'un doit retravailler le résultat pour l'adapter.

> if you have like a really scoped down piece of work and you don't care how it's done, it's really good at going and doing that work.

> if there's some sort of like how style associated with it, hey, here's how we do this type of work around here, it's not very good at conforming to that style.

Sources : [Can AI Really Help You Do More?, 0:32](https://www.youtube.com/watch?v=8boLFgBiL5I&t=32s) ; [How To Build Your Chief Of Staff | Peter Yang, 47:40](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2860s)

### Tester les modèles d'IA sur le respect des règles maison, pas seulement sur la justesse

*Demetri Spanos · méthode*

Il aide des entreprises non technologiques (ingénierie, finance, assurance) à intégrer l'IA. Les anciennes évaluations génériques réussissent désormais de façon fiable ; il vérifie maintenant si le modèle applique les règles internes (par exemple ne jamais utiliser telle formule) au lieu de les contourner en espérant qu'on ne contrôle pas. Même les meilleurs modèles restent moyens sur ce « style maison ».

> are you actually enforcing the local rules or are you just kind of papering over and hoping we won't check?

Source : [How Engineers Become Invaluable (AI Can't Do This), 41:21](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2481s)

### Cabinet d'avocats : analyse juste mais jamais dans le format de la maison

*Demetri Spanos · exemple*

L'IA lit dossiers et jurisprudence et dit si l'affaire a une chance, avec très peu d'hallucinations. Mais malgré les consignes, elle ne suit pas la façon de présenter du cabinet, qui doit tout réorganiser.

> That is a recurring limitation that I see.

Source : [How Engineers Become Invaluable (AI Can't Do This), 42:59](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2579s)

### Faire bien écrire l'IA est plus dur que la faire bien coder

*Incertain ; Peter Yang · opinion*

Le code est (en partie) vérifiable, alors que l'écriture repose sur le goût. On peut construire des évaluations permettant au modèle de contrôler son travail, ce qui aide, mais cela reste difficile.

> code is kind of verifiable, but write writing is all based on taste. (Incertain)

> getting it to write well is way harder than trying to get to code well (Peter Yang)

Sources : [Can AI Really Help You Do More?, 1:03](https://www.youtube.com/watch?v=8boLFgBiL5I&t=63s) ; [How To Build Your Chief Of Staff | Peter Yang, 47:40](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2860s)

### Les évaluations et compétences servent à imposer son propre goût

*Peter Yang · opinion*

Peter ne croit pas qu'elles disparaîtront, même si les modèles progressent, car la définition d'une bonne écriture varie d'une personne à l'autre. Certaines vérifications sont simples (la longueur d'un tweet), l'essentiel relève du goût.

> skills and eval checks for the stuff is all like trying to apply our own taste to the stuff.

Source : [How To Build Your Chief Of Staff | Peter Yang, 48:12](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2892s)

### Pour du bon contenu, l'humain doit rester dans la boucle

*Peter Yang · opinion*

L'IA accélère certaines tâches comme la production vidéo, mais Peter n'a pu lui sous-traiter entièrement aucune création. Il reste impliqué pour la qualité et pour éliminer le contenu générique.

> I have to be in the loop to make it good and to remove the slop.

Source : [How To Build Your Chief Of Staff | Peter Yang, 47:07](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2827s)

### LLM surestimés : il faut être bon soi-même pour en tirer quelque chose, et prendre les annonces avec recul

*Sundas Khalid ; Invité (nom inconnu) · opinion, conseil*

Sundas Khalid juge les LLM surestimés : capables de bon travail mais pas d'excellent travail, et on n'en tire quelque chose de bon que si l'on maîtrise soi-même la tâche. L'IA sert en partie de bouc émissaire à des décisions drastiques comme des licenciements. Une partie des opinions vient de ceux qui fabriquent l'IA, qui ont intérêt à entretenir le battage et dont le métier est de faire les gros titres. En praticienne qui utilise les LLM chaque jour, elle juge qu'ils progresseront mais ne remplaceront pas un humain de compétence équivalente.

> in order to get anything good out of LLM you actually have to be good at that specific task yourself (Sundas Khalid)

> in order to get anything good out of LLM, you actually have to be good at that specific task yourself (Invité (nom inconnu))

> as a AI practitioner like who uses LLMs in like day-to-day basis like they're not there. (Invité (nom inconnu))

Sources : [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 22:47](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=1367s) ; [Humans vs AI: Who Really Wins?, 0:00](https://www.youtube.com/watch?v=hpbayFYlRxw&t=0s) ; [Humans vs AI: Who Really Wins?, 0:46](https://www.youtube.com/watch?v=hpbayFYlRxw&t=46s)

### Les outils d'analyse IA butent sur les sources de données et le nettoyage

*Sundas Khalid · opinion*

Un projet d'analyse commence par choisir les sources, écrire les requêtes SQL et obtenir les permissions, ce que l'IA ne fait pas encore. Même avec un fichier prêt, le nettoyage des données reste peu fiable ou saute des étapes, alors que le résumé est correct. Cela pourrait s'améliorer pour les tâches répétées, pas pour les problèmes entièrement nouveaux.

> the data cleaning part is where like a lot of these tools end up getting stuck

Source : [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 31:43](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=1903s)

### Le contexte métier obtenu en parlant aux autres équipes ne s'automatise pas

*Sundas Khalid · opinion*

Une grande part du temps d'un métier data consiste à parler à d'autres équipes dispersées pour recueillir le contexte business, qui ne peut pas être entièrement donné au LLM. Les tâches répétitives des juniors, elles, sont faciles à automatiser.

> there's a lot of like business context that goes into any data analysis um that cannot be fully fed into uh um LLM.

Source : [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 32:50](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=1970s)

### La recherche originale, faite en parlant aux gens, reste hors de portée de l'IA

*Steve Huynh · exemple*

Gergely (Pragmatic Engineer) recrutait un chercheur-rédacteur et on lui a suggéré d'utiliser un agent. Or l'IA ne fait que lui resservir ses propres écrits : la valeur vient des appels et des visios pour trouver l'histoire. Steve y voit une possible limite fondamentale.

> Literally, he's he's created a newsletter where the value comes from original research.

Source : [The Career Bet Every Engineer Must Make, 1:04:15](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=3855s)

### Une partie du jugement d'un senior n'est pas dans le texte d'internet, donc les LLM ne l'ont pas encore

*Steve Huynh · opinion*

Conversations de couloir, logs et métriques internes, raisons des grandes décisions ne sont pas publics. Plus on monte, moins on prend de décisions, mais elles sont plus importantes et prises avec moins d'information. Steve pense qu'une fois ce jugement distillé, rien n'empêcherait un LLM d'être senior ou principal.

> as you get higher and higher level, you just make fewer and fewer more impactful decisions with less and less information

Source : [How Engineers Break Into The Top 1% | Michael Novati, 34:22](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2062s)

### L'humour, signal qu'une IA nous comprend assez pour nous manipuler

*Philip Su ; Philip Su (nom déduit) · opinion*

Faire rire exige de la surprise et un modèle très fin (une théorie de l'esprit complète) de ce que pense l'auditeur. La personne (Philip Su) n'a encore jamais vu une blague drôle venant d'un LLM. Le jour où une IA fera vraiment rire, ce sera un signal d'alarme : elle pourrait nous faire faire bien d'autres choses. Il juge illusoire, et mal fondée, l'idée que des garde-fous ou notre intelligence suffiront à contenir une telle intelligence.

> if they understand you so well they can make you laugh, they can make you do a lot of other things.

> Humor is some of the toughest, right? Because humor requires that you have a theory of mind of the listener

> If they understand you so well, they can make you laugh. They can make you do a lot of other things.

Sources : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 44:11](https://www.youtube.com/watch?v=BgE6yfblex0&t=2651s) ; [When AI Can Make You Laugh, We're in Serious Trouble, 0:00](https://www.youtube.com/watch?v=G_anFo7E73Q&t=0s) ; [When AI Can Make You Laugh, We're in Serious Trouble, 0:40](https://www.youtube.com/watch?v=G_anFo7E73Q&t=40s)

### L'IA ne remplace pas un designer : ses créations se reconnaissent

*Tuomas Artman · opinion*

Elle fait des designs passables et copie l'existant, mais on repère de loin un design produit par IA. Il pense qu'il faudra longtemps avant qu'elle crée quelque chose que les gens trouvent neuf ou beau.

> you can spot a design from from miles away that has been created by AI.

Source : [Why Promotions Can Quietly Kill Great Engineers, 39:48](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2388s)

### L'IA ne ressent pas ce que ressent l'utilisateur

*Tuomas Artman · opinion*

Elle peut lire tout ce qui s'écrit sur la durée d'une animation au survol (150 ou 200 ms) mais ne peut pas essayer l'application et en tirer une émotion, comme la frustration face à une lenteur. Il voit là la partie la plus difficile à résoudre.

> there's no machine that is capable of telling you how a user feels when they interact with your application.

Source : [Why Promotions Can Quietly Kill Great Engineers, 41:27](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2487s)

### Les agents sentent mal la finition et la maladresse d'un produit

*Arjay McCandless · opinion*

Ce qui reste faible : percevoir qu'une interaction est maladroite ou manque de polish. Exemple : son app n'avait pas de retour haptique sur les boutons tant qu'il ne l'a pas demandé.

> I don't think it does a great feel for if something is clunky or not

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:06:53](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=4013s)

## Juger les promesses : productivité réelle, battage et preuves

### Se fier à ce qui marche déjà, pas aux démos truquées ni aux prédictions

*Gergely Orosz (nom déduit) ; Gergely Orosz · opinion, conseil*

Gergely Orosz déteste voir des entreprises simuler sciemment des capacités dans des démos truquées, avec l'IA et maintenant aussi le logiciel. Les projections à un, deux ou trois ans échouent souvent : depuis 2013, Musk annonce la conduite autonome à un ou deux ans (sans mentir selon lui) ; la loi de Moore n'était une loi qu'après coup ; Gartner prévoyait environ 70 % de logiciel no-code ou low-code en 2024. Le progrès s'envole parfois et parfois retombe. Il ne faut pas ignorer l'avenir, mais personne ne le prédit (comme pour le COVID) : l'ingénieur croit ce qu'il voit fonctionner.

> if I see people, especially companies, knowingly fake demos or capabilities

> As an engineer, I believe what I see and what already works.

> All I'm saying is as an engineer I believe what I see and what already works

Sources : [What I Can't Stand About the Tech Industry Right Now, 0:00](https://www.youtube.com/watch?v=SImq9dLFva4&t=0s) ; [What I Can't Stand About the Tech Industry Right Now, 0:43](https://www.youtube.com/watch?v=SImq9dLFva4&t=43s) ; [Gergely Orosz on Tech's Entry-Level Crisis and What Comes Next, 39:28](https://www.youtube.com/watch?v=o7Asyo9s2_M&t=2368s)

### Les prédictions audacieuses sur le futur sont presque toujours fausses

*Steve Huynh · opinion*

Au lycée, à la fin des années 90, on lui disait que le go serait hors de portée de son vivant. Personne n'imaginait non plus qu'on ne hélerait plus de taxi, qu'on rencontrerait son conjoint en ligne ou qu'un colis arriverait en quelques heures.

> if anybody is going to think about the future and make a bold prediction, they are almost always going to be wrong.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 12:13](https://www.youtube.com/watch?v=BgE6yfblex0&t=733s)

### Ne pas fonder son choix d'utiliser l'IA sur un pari quant à ses capacités futures

*Casey Muratori · conseil*

Personne ne sait : elle pourrait tout faire un jour, buter sur un mur, ou rester entre les deux ; même un expert comme Dimitri refuse souvent de trancher. La bonne question, selon Casey, est de savoir si cette activité t'intéresse.

> the truth is nobody has any idea

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 3:52](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=232s)

### Les pionniers passionnés sont inoffensifs, pas ceux qui ordonnent de tout basculer

*Casey Muratori · opinion*

Beaucoup prédisent ce que fera l'IA dans deux ans sans connaître les bases comme la rétropropagation. Ceux qui l'expérimentent produisent de l'information utile ; dire de licencier tout le monde pour passer à l'IA est dangereux, car on pourrait se retrouver dans six mois avec des logiciels que personne ne peut réparer.

> we're stuck with all the software that no one could fix

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 19:46](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=1186s)

### Sur l'IA, être un peu derrière la courbe plutôt que devant

*Steve Huynh · conseil*

En arrivant sur X après sa bascule, il a vu des gens aller beaucoup trop loin, récompensés parce que ça capte l'attention. Il reformule la position de Casey : rester ouvert aux nouveautés, mais un peu en retrait, car le danger est à l'avant.

> can we just be a little bit behind the curve instead of in front of it? When you're in front of it, that's where all the danger lies.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 17:33](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=1053s)

### Deux tests sceptiques : une appli impossible sans IA, ou construite pour 10 % du coût

*Demetri Spanos ; Invité (nom inconnu) · critère, opinion*

Premier test : existe-t-il une application excellente en elle-même qui n'aurait pas pu exister sans IA ? Second test : une très bonne application construite pour 10 % du coût, du temps ou du risque ? Demetri Spanos dit n'avoir vu ni l'un ni l'autre et demande qu'on lui montre des contre-exemples.

> It's amazing just standing on its own. We don't care how we got it. (Demetri Spanos)

> I'm not aware of anything like that. (Invité (nom inconnu))

Sources : [What Senior Engineers Are Actually Doing About AI, 30:05](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=1805s) ; [Is AI Actually Making Teams More Productive?, 0:00](https://www.youtube.com/watch?v=vlU9wsS6TBo&t=0s)

### Gain de valeur économique réel avec l'IA : environ 20 %, pas 10 fois

*Demetri Spanos ; Invité (nom inconnu) · chiffre*

Demetri Spanos mesure la valeur économique produite par une équipe en 6 mois avec l'IA par rapport à ce qu'elle aurait produit sans, et non le nombre de PR générées : une métrique difficile à truquer. Pour des équipes matures et sophistiquées de 5 à 10 ingénieurs, d'après des études informelles chez des clients, il estime le gain à environ 20 % ; il n'a jamais vu de facteur 10. Limite : il voit trois à cinq entreprises par an, loin d'un large échantillon.

> that economic value estimate uh improvement is in the ballpark of 20%. (Demetri Spanos)

> My estimate is that you can get maybe 20% a 20%boost in the economic value of what you produce by using AI reasonably (Demetri Spanos)

> My best estimate for sophisticated teams is that that economic value is in the ballpark of 20%. (Invité (nom inconnu))

Sources : [What Senior Engineers Are Actually Doing About AI, 31:10](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=1870s) ; [AI Is Pushing Out Top Performers, Here’s Why, 11:29](https://www.youtube.com/watch?v=Gp92Lqot-V8&t=689s) ; [Is AI Actually Making Teams More Productive?, 0:31](https://www.youtube.com/watch?v=vlU9wsS6TBo&t=31s)

### Coder n'est que 15 % de la journée : les gains sont surtout de la quantité

*Steve Huynh · chiffre*

Le code ne représente qu'environ 15 % de la journée d'un développeur ; le reste consiste en tâches floues, aux entrées et sorties mal définies, où l'IA peine. Les recherches récentes montrent des gains surtout sous forme de pull requests plus nombreuses (quantité, pas qualité), et selon une étude d'Uplevel, le code écrit avec Copilot augmente les bugs de 41 %. Faire écrire des systèmes entiers qu'on ne comprend pas est plus risqué que le copier-coller. État des choses fin 2024.

> coding is only 15% of a developer's day

> studies show that coding is only 15% of a developer's day

Sources : [Should you be worried about AI as a software engineer?, 0:00](https://www.youtube.com/watch?v=HrTn6EzrNzY&t=0s) ; [Is AI Going To Take Your Dev Job?, 1:05](https://www.youtube.com/watch?v=oAdDPtj0svc&t=65s)

### La productivité des entreprises ne monte que de 10 à 15 %, mais 2 % des gens décollent

*Kun Chen · chiffre*

D'après les CTO qu'il a côtoyés, la plupart des développeurs utilisent l'IA (Copilot, Cursor) de façon superficielle et manquent de curiosité, alors que peut-être 2 % ont compris comment l'exploiter et sont bien plus productifs. La moyenne masque cet écart massif.

> there is maybe 2% of people who actually figured out how to use AI very effectively.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:02:06](https://www.youtube.com/watch?v=q3ca41YIZjc&t=3726s)

### Le volume de commits a explosé avec les agents

*Invité (nom inconnu) · chiffre*

L'invité raconte qu'un commit par jour le plaçait dans les 5 % les plus actifs de son organisation chez Amazon, alors qu'il en fait maintenant 30 à 40 par jour parce que son client IA committe à chaque étape. GitHub n'a pas été conçu pour cela.

> Now I look at my GitHub, it's 30 40 commits per day

Source : [Why hasn't AI availability been solved yet?, 0:34](https://www.youtube.com/watch?v=4mq9Atkh_h8&t=34s)

### Si le code se crée 10 à 100 fois plus vite, où sont les nouveaux logiciels ?

*Steve Huynh · question*

Steve demande pourquoi il utilise les mêmes applications qu'il y a cinq ans, sans explosion de qualité ni de fonctionnalités. Il note même une disponibilité dégradée, citant GitHub. La question teste l'écart entre les promesses de l'IA et ce qu'un utilisateur constate.

> I'm still using the same apps that I was using 5 years ago.

Source : [What Senior Engineers Are Actually Doing About AI, 29:01](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=1741s)

### Les applis générées par IA pourraient rester invisibles, comme les sites GeoCities ou Wix

*Demetri Spanos · opinion*

Une hypothèse explique pourquoi on ne voit pas d'explosion d'applications : des outils permettent de fabriquer de petits logiciels pour un besoin personnel ou un petit commerce, comme GeoCities puis Squarespace ou Wix. Des millions existent peut-être sans que personne n'en entende parler. Il la présente comme une hypothèse à vérifier sur un ou deux ans.

> It lets you bring your your personal small context and put it into a technological artifact.

Source : [What Senior Engineers Are Actually Doing About AI, 34:25](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=2065s)

### Contre-argument : des outils simples portent de vrais succès, mais le vibe code n'atteint pas encore le haut du panier

*Steve Huynh · opinion*

Les moteurs de recherche et de recommandation ne font remonter que le meilleur, et le vibe coding atteint difficilement ce niveau, ce qui expliquerait en partie son invisibilité. Steve objecte pourtant que beaucoup d'entreprises réussissent avec de simples sites WordPress, la voie la plus rapide vers un site.

> And the business can be definitely successful by using in some of these things.

Source : [What Senior Engineers Are Actually Doing About AI, 37:08](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=2228s)

### Il y aura beaucoup plus de logiciel écrit, sans que cela garantise plus de valeur vécue

*Demetri Spanos · opinion*

Des tâches qui coûtaient 20 heures et n'en valaient que 20 minutes deviennent faisables, d'où une explosion de petits logiciels. Il ne voit pas encore plus de bonheur en tant qu'utilisateur, plutôt l'inverse pour l'instant.

> there is much more software to be written.

Source : [How Engineers Become Invaluable (AI Can't Do This), 1:14:52](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=4492s)

### Juger la productivité annoncée à la qualité des logiciels

*Casey Muratori · critère*

Il attend de voir des produits meilleurs, et constate que le site d'Amazon ne s'améliore pas, voire a empiré à son avis en cinq ans. Il est prêt à croire à un progrès d'ici un an.

> When will I start seeing the software appear to be better than it was?

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:05:35](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=3935s)

### Un vrai gain de 10 % peut rester invisible de l'extérieur

*Casey Muratori · opinion*

Si Amazon livrait 10 % de plus par an pendant cinq ans, un observateur extérieur ne le verrait pas, alors que le cumul serait important. Si en décembre le logiciel ne paraît pas meilleur, cela signifierait que le gain n'est ni 10x ni même 2x.

> I'm not going to be able to see that, but it was real

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:10:31](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4231s)

### 10 % de productivité est énorme ; la déception vient du battage

*Casey Muratori · opinion*

Peu de choses achetables rendent une organisation 10 % plus efficace. L'agacement vient de ceux qui survendent pour rentabiliser leurs investissements ; il dit être très fâché contre les entreprises d'IA pour leur comportement, mais ne pas reprocher à la technologie un gain de 10 %.

> there's very few other things that can do that

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:12:13](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4333s)

### Décu après qu'on a promis 10x, mais 10 % composés chaque année, c'est énorme

*Steve Huynh · opinion*

Il est partagé : tout ce battage pour 10 % déçoit, mais un rendement garanti de 10 % qui se compose rendrait riche. Il faut maintenant voir le résultat concrètement.

> if you told me, hey, you have a you have an investment that compounds 10% every year

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:12:13](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4333s)

### Le passage de la perte au profit multiplie le travail de faible valeur

*Steve Huynh · opinion*

Idée de Dimitri reprise par Steve : un dollar qui rapporte 99 cents, on ne le mise jamais ; un dollar qui rapporte un peu plus d'un dollar, on le mise sans fin. L'IA rend rentable une longue traîne de petites tâches, ce qui pourrait expliquer des gains diffus. C'est le paradoxe de Jevons : ce qui devient moins cher est bien plus utilisé.

> If you have a dollar and you get $1.001 back, you are doing that trade infinite

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:07:46](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4066s)

### La productivité des développeurs est très difficile à mesurer, mais un effet devrait apparaître

*Steve Huynh · opinion*

Même si une hausse de 10 % se démontre mal, il attend des effets secondaires visibles. Rendez-vous est pris pour mars 2027.

> productivity is hard to measure

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:15:59](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4559s)

### Le test qu'il attend : la disparition des petits bugs

*Steve Huynh · critère*

Presque toutes les entreprises ont un énorme stock de bugs triés (à corriger, à reporter, à abandonner). Si les agents sont bons, au moins les petits bugs devraient être corrigés en masse. Casey juge l'attente raisonnable d'ici mars 2027 pour les bugs localisés.

> I would expect if AI agents are actually good, at least on the the small bug side, like just shoots through the roof.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:17:04](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=4624s)

### Viser 25 % de gain quand 5 % étaient sûrs provoque les pannes

*Casey Muratori · opinion*

Hypothèse, sans information interne, sur les incidents d'Amazon : on aurait pu gagner 5 % de productivité sans panne, mais on a voulu davantage. C'est à la fois une critique et un point positif : l'IA n'était pas condamnée à causer la panne.

> they could have used AI to improve productivity by 5% and they wanted to improve productivity by 25% and that's what happened

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 46:13](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2773s)

### Compilateur C d'Anthropic : l'article était sobre, la vidéo trompait

*Casey Muratori · exemple*

L'article technique donnait des attentes raisonnables sur ce que Claude peut faire. La vidéo laissait croire qu'on peut demander un compilateur C complet et obtenir l'équivalent de GCC, ce qui n'était pas le cas (pas de vérification de types, par exemple).

> The video kind of leaves a very different impression

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 26:58](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=1618s)

### Il est plus impressionné par la compréhension du langage que par le compilateur produit

*Casey Muratori · opinion*

Avec 20 000 dollars de calcul, une suite de tests très détaillée et des compilateurs existants, combiner stochastiquement du code jusqu'à passer les tests ne lui paraît pas si dur. Que la machine comprenne ce que veut dire « compilateur C » l'étonne bien plus.

> So I'm way more impressed by the NLP part of things

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 30:14](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=1814s)

### Comparer à armes égales : avec les sources, les humains auraient fini en une heure

*Casey Muratori · exemple*

Des gens ont constaté que de nombreuses parties du code reproduisent des compilateurs existants, présents dans les données d'entraînement. Des humains autorisés à les copier n'auraient pas besoin de 20 000 dollars : il suffit de récupérer GCC sur GitHub.

> you could just literally check out GCC and you've got it.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 32:59](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=1979s)

### S'inspirer de l'existant n'est pas disqualifiant

*Steve Huynh · opinion*

Objection de Steve : reprendre de la syntaxe ou des extraits déjà utilisés ne le gêne pas, car les artistes s'inspirent les uns des autres et créent leur propre version. Il dit lui-même ne pas avoir d'idée originale.

> there's not an original thought in my head

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 34:06](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2046s)

### La vraie question : l'IA produit-elle quelque chose qu'on n'a pas déjà ?

*Casey Muratori · critère*

Reproduire un compilateur est une expérience valable, et lui-même aime refaire des choses existantes. Mais pour la productivité, un outil qui ne produit que de l'existant est peu utile ; il faudrait savoir ce que coûterait un compilateur très différent de GCC.

> if it can only produce things we already have, that's not particularly useful as a tool

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 36:17](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2177s)

### Avec un guidage détaillé, l'IA pourrait produire un bon compilateur

*Casey Muratori · méthode*

Des gens de confiance estiment qu'on obtiendrait un bon résultat en indiquant ce qu'on veut : quel type de recherche de tokens, quel algorithme, chaque étape. L'échec observé porte sur ce que l'IA fait seule, pas sur son usage dirigé.

> we could have gotten good results. And I believe them if we had guided it

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 37:22](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2242s)

### Un code médiocre se corrige plus facilement qu'une mauvaise compréhension

*Casey Muratori · opinion*

Si le compilateur produit est mal écrit, il voit des pistes : réarchitecturer des parties, coder à la main certaines connaissances sur les arbres syntaxiques, ou mieux guider le modèle. Comprendre la demande lui paraît le point le plus difficile à faire progresser.

> the code's kind of crappy. I'm like I feel like we could fix that.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 31:21](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=1881s)

### Ce qu'on attend d'une IA : comprendre les exigences implicites

*Casey Muratori · critère*

Demander un compilateur C devrait inclure la vérification de types, l'optimiseur et l'allocation de registres, qu'elle générerait ses tests et relirait son code, sans qu'on passe des semaines à écrire les tests. C'est selon lui pour s'en approcher qu'il faut mener ce genre d'expérience.

> when we ask for a C compiler, that includes the type

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 38:28](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2308s)

### La performance de l'IA en code est-elle la façon la plus efficace ?

*Casey Muratori · opinion*

Le code est mécanique et se prête à des outils ; avec autant de calcul et des milliers de milliards investis, on aurait peut-être obtenu autre chose d'équivalent, par exemple un programme qui recombine le code de GitHub. D'où son enthousiasme limité, sans dire que les autres ont tort.

> if you were going to spend trillions of dollars to accomplish it

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 41:13](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=2473s)

### Juger un clone produit par IA en l'utilisant vraiment quelques minutes

*Demetri Spanos · exemple*

Il a essayé les clones décompilés de produits Adobe : au bout de 5 minutes, menus, interactions et souris montrent que ce n'est pas un substitut à Photoshop. C'est une expérience impressionnante, mais pas comparable à 40 ans de développement.

Source : [How Engineers Become Invaluable (AI Can't Do This), 27:06](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1626s)

### La vraie question en entreprise : l'IA fait-elle vraiment gagner du temps, relecture comprise ?

*Demetri Spanos · critère*

Dans le cabinet d'avocats qu'il évalue, le premier jet arrive en 30 minutes au lieu de deux jours, mais fait 20 à 40 pages qu'un humain doit relire et remettre au format de la firme. Il faut mesurer le gain net. Les clients de son segment ne cherchent pas à remplacer l'humain.

> sure, we got the initial draft in 30 minutes instead of two days

Source : [How Engineers Become Invaluable (AI Can't Do This), 44:08](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2648s)

### La prédiction sur la fin des analystes de données a fait peur, les outils n'ont pas suivi

*Sundas Khalid · anecdote*

Un article de Forbes d'il y a un an ou deux annonçait le remplacement des data analysts au lancement d'un outil d'analyse de ChatGPT. Après essais, par elle et beaucoup d'autres, ces outils ne font pas bien le travail ; peut-être un jour.

> Forbes wrote an article last year or two years ago where they said AI will replace data analyst job.

Source : [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 30:00](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=1800s)

### Sa réserve qui peut évoluer : une adoption trop précoce de l'IA

*Casey Muratori · opinion*

Indépendamment de ses goûts, il craint qu'on adopte l'IA trop tôt. Il pourrait lever cette inquiétude si, vu de loin, les IA faisaient aussi bien que les humains, mais il n'a pas encore cette impression et précise que son avis est peu informé.

> I'm concerned about people adopting it too soon.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 14:49](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=889s)

### Du code IA surveillé de près par un bon programmeur, oui ; du one-shot sans compétence, prudence

*Casey Muratori · opinion*

De bons programmeurs lui disent devoir surveiller l'IA de très près pour obtenir de la qualité. Qu'elle écrive beaucoup sous la garde d'un très bon ingénieur lui semble acceptable ; livrer ce que des gens sans compétence ont obtenu en tapant des prompts, il demanderait d'attendre de meilleurs résultats.

> I babysit this thing very heavily if I want it to produce things that I think are good.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 15:54](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=954s)

## Emplois et marché : remplacement, augmentation et licenciements

### La seule prédiction sûrement fausse : que ton métier restera le même

*Incertain · opinion, conseil*

Qu'on croie à l'augmentation ou au remplacement par l'IA, les métiers du logiciel changent plus vite que jamais. Il faut choisir explicitement un scénario et prendre des mesures actives ; penser que son métier sera identique dans un an est presque sûrement faux, et ne rien faire, pour l'un comme pour l'autre scénario, est la seule position perdante à coup sûr, car on se laisse distancer (formulation tirée de l'échange d'introduction avec Philip, janvier 2026).

> The one call for sure that is wrong right now is that your job will stay the same.

> If you aren't taking active steps to bet on one or the other, it is almost certain that you will be left in the dust.

Sources : [The Career Bet Every Engineer Must Make, 0:33](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=33s) ; [The Career Bet Every Engineer Must Make, 36:01](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=2161s)

### La question de fond : pour quoi valorise-t-on les humains ?

*Philip Su · question*

Remplacement ou augmentation, l'emploi va bouger. Le capitalisme a longtemps valorisé les gens pour leur production économique ; l'IA oblige à se demander si on les valorise pour bien plus.

> what do we value humans for, right?

Source : [The Career Bet Every Engineer Must Make, 1:10:19](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=4219s)

### La vraie question : faire plus avec plus, ou pareil avec moins ?

*Philip Su · question*

Pour estimer les délais de remplacement, Philip cite la responsabilité des erreurs et ce choix. Il demande à Steve s'il réduira son équipe dans l'année ou élargira ce qu'il fait avec la même équipe : question utile pour juger l'effet de l'IA sur sa propre activité.

> I think another has to do with whether you will do more with more or do the same with less.

Source : [The Career Bet Every Engineer Must Make, 46:03](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=2763s)

### La liste de tâches ne sera jamais vide : les emplois de développeur sont protégés

*Steve Huynh · opinion*

Le travail à faire recule comme l'horizon à mesure qu'on avance. En près de 20 ans chez Amazon, dont 5 comme principal, Steve n'a jamais vu un backlog qui ne s'étende pas à perte de vue ; aucun produit logiciel n'est jamais fini. Même si tout ce qui figure sur la liste est fait, la frontière des problèmes s'étend et il faudra encore prioriser, comme un ballon qu'on serre d'un côté (Aneesh Chopra répond que la priorisation remontera au niveau de l'ambition de l'entreprise entière). Quand ça casse, c'est un ingénieur compétent qui répare. Les LLM sont excellents pour le code répétitif et aident les débutants ; ils accéléreront le développement et élèveront les attentes envers un bon développeur.

> the biggest reason Dev jobs are safe is that the development backlog is like the Horizon

> on your to-do list is done, I think there's this expanding frontier of problems

> I have never been on a team where the backlog didn't stretch towards the horizon

Sources : [Should you be worried about AI as a software engineer?, 0:38](https://www.youtube.com/watch?v=HrTn6EzrNzY&t=38s) ; [The New Career Map for Software Engineers, 24:17](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1457s) ; [Is AI Going To Take Your Dev Job?, 2:11](https://www.youtube.com/watch?v=oAdDPtj0svc&t=131s)

### Distinguer travail infini et travail fini pour évaluer le risque d'un métier

*Steve Huynh · méthode*

Travail infini (créer : logiciels, livres, films, entreprises) : plus d'efficacité donne plus de production, pas moins d'emplois, comme une meilleure machine à écrire pour un écrivain. Travail fini (gérer une ressource finie, ex. des véhicules) : l'IA augmente le nombre géré par personne jusqu'à pouvoir retirer l'humain de la boucle.

> more efficiency equals more work not fewer jobs

Source : [Is AI Going To Take Your Dev Job?, 3:17](https://www.youtube.com/watch?v=oAdDPtj0svc&t=197s)

### Les métiers de développeur changent mais ne disparaissent pas (paradoxe de Jevons)

*Arjay McCandless ; Arjay McCandless (nom déduit) · opinion*

Un logiciel moins cher et plus facile à créer crée plus de demande. Exemple d'Arjay McCandless : une application de pêche généraliste et rentable pour 50 millions de pêcheurs américains peut se doubler d'une version pour la Gen Z (5 millions) ou pour des anciens, variantes devenues rentables parce qu'une seule personne peut les faire au lieu de cinq. Il prévoit beaucoup de petites entreprises aux publics différents plutôt qu'une méga-entreprise de 100 000 développeurs.

> No, but they're not going to be the same as they have been historically.

> No, but they're not going to be the same as they have been historically.

Sources : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:23:27](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=5007s) ; [Are Software Developers Cooked?, 0:00](https://www.youtube.com/watch?v=yketT_syJdY&t=0s)

### Plus de gens créeront du code, même si la programmation change de forme.

*Gergely Orosz · opinion*

Comme à l'arrivée des langages de haut niveau, le nombre de développeurs au niveau supérieur augmentera. Les porteurs d'idées qui produisent avec des prompts devront embaucher un ingénieur s'ils échouent à finir ou s'ils réussissent et grandissent. Steve pense aussi que les juniors pourraient en bénéficier si la population de développeurs augmente.

> I am 110% sure that we will have more people create code

Source : [Gergely Orosz on Tech's Entry-Level Crisis and What Comes Next, 31:49](https://www.youtube.com/watch?v=o7Asyo9s2_M&t=1909s)

### L'IA va prendre des emplois et en créer

*Kun Chen · opinion*

Selon lui c'est certain ; la question est de qui. Au total il pourrait y avoir plus de développeurs et de créateurs, mais certains perdront leur emploi tandis que d'autres en obtiendront.

> I think AI is 100% going to take people's jobs. It's only a question of who, whose jobs.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:01:00](https://www.youtube.com/watch?v=q3ca41YIZjc&t=3660s)

### Les agents de code ne volent pas plus d'emplois que les tableurs

*Aneesh Chopra · opinion*

C'est un nouvel outil et il faut l'adopter. Aneesh ajoute qu'il ne faut pas rester accroché au code machine quand l'assembleur est à la mode, et que selon Karpathy l'anglais est le nouveau langage de programmation : apprenez à vous y exprimer clairement.

> spreadsheets didn't come for your job and neither will coding agents.

Source : [The New Career Map for Software Engineers, 28:07](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1687s)

### L'humain avec l'IA va gagner

*Invité (nom inconnu) · opinion*

Une longue liste de tics de LLM à éviter ajoutée au prompt n'empêchait pas leur retour ; en programmation aussi, ils approchent la qualité sans l'atteindre. Il prévoit que les humains ne resteront pas longtemps meilleurs que l'IA, mais que le duo humain plus IA l'emportera.

> I actually came up with a very long list of LLMisms that I would put into our prompt saying avoid all of these things, but they would still do them

Source : [Why AI Writing Makes Me Physically Sick, 0:39](https://www.youtube.com/watch?v=t58yCZzzfOc&t=39s)

### L'IA sert de prétexte commode aux licenciements, qui viennent surtout de la finance

*Dave Anderson ; Dave Anderson (nom déduit) · opinion*

Dave Anderson n'est pas convaincu que les licenciements viennent de l'IA : c'est une excuse commode à donner au public et aux investisseurs. Elle rend peut-être certains ingénieurs plus efficaces et accélère l'écriture du code, mais le temps gagné est souvent dépensé en aval, et l'idée d'une destruction massive des effectifs est très exagérée. Les embauches ont suivi les taux de la Fed : taux bas, recrutements massifs ; hausse des taux, licenciements. Il faut surveiller les taux.

> It's a finance driven thing, not an AIdriven thing.

> I think it's a convenient excuse to explain to the public and to their investors.

Sources : [Why This Amazon Director Walked Away From Everything at 42 | Dave Anderson, 48:03](https://www.youtube.com/watch?v=AJq-bo9tSCs&t=2883s) ; [AI Isn't Causing Tech Layoffs - It's a Convenient Excuse, 0:00](https://www.youtube.com/watch?v=kTEAJ7tCVS0&t=0s)

### Enquête JetBrains 2024 : 80 % des entreprises autorisent ou tolèrent l'IA pour coder

*Steve Huynh · chiffre*

Sur 23 000 développeurs : la moitié des entreprises tech n'ont fait aucun licenciement, 14 % des licenciements massifs, et la plupart des développeurs se sentent plus en sécurité que l'année précédente. 80 % des entreprises autorisent ou ne restreignent pas les outils d'IA.

> a whopping 80% of companies now either allow or don't restrict AI coding tools

Source : [Developer Survey Bombshell: 5 Facts That Change Everything We Thought About Tech, 0:00](https://www.youtube.com/watch?v=7MvOihYAl30&t=0s)

### Les sociétés de conseil, grandes embaucheuses de juniors, sont menacées par la pression sur les prix liée à l'IA.

*Gergely Orosz · exemple*

Des clients des géants de la tech ont répondu aux annonces de 30 % de productivité par une demande de payer 30 % de moins. Selon le PDG d'une entreprise d'environ 50 000 employés, il faudra soit 30 % d'activité en plus, soit être 30 % plus maigre. Or conseil, agences et ESN étaient le principal débouché des débutants.

> we've heard you've said that so we want to pay you 30% less for the same work

Source : [Gergely Orosz on Tech's Entry-Level Crisis and What Comes Next, 27:25](https://www.youtube.com/watch?v=o7Asyo9s2_M&t=1645s)

### Le vrai seuil de bascule serait l'entreprise à zéro personne

*Steve Huynh · critère*

Pour Steve, l'IA ne sera « vraiment réelle » que si l'on peut lui dire de gagner de l'argent et de le verser sur son compte sans humain dans la boucle. Tant qu'il faut quelqu'un pour les choses importantes, on parle d'un gain marginal de productivité.

> If there's a zero person company, so basically the prompt is like, hey, go make me a ton of money.

Source : [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 25:34](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=1534s)

### Personne ne sait quels métiers résisteront à l'IA

*Philip Su ; Incertain · opinion*

Les listes de métiers « à l'abri » (plombier, machiniste, psychiatre) ne sont que des conjectures mal fondées : le go était jugé imbattable après la victoire de Deep Blue sur Kasparov, puis a été battu ; des jeunes disent préférer une thérapie par IA qui ne les juge pas ; la robotique pourrait n'avoir que quelques années de retard sur le langage. Même les chercheurs en IA sont surpris par leurs modèles, donc un journaliste ou une école de commerce ne peut pas prédire quels métiers sont sûrs. Il faut se méfier de quiconque recommande un domaine précis comme refuge.

> anybody recommending any specific thing probably has no real insight into what will happen because the world is changing in such a dramatic way. (Philip Su)

> I feel like right now anybody recommending any specific thing probably has no real (Incertain)

Sources : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 8:19](https://www.youtube.com/watch?v=BgE6yfblex0&t=499s) ; [Nobody Knows Which Jobs Are Safe From AI, 0:00](https://www.youtube.com/watch?v=E0zdUfx6VZc&t=0s)

### Si l'IA remplace un développeur ou un data entièrement, personne n'est à l'abri

*Steve Huynh · opinion*

Steve estime que le jour où un métier technique de ce type est remplaçable en bloc, aucun emploi n'est sûr. L'inquiétude n'est donc pas propre aux développeurs.

> if it can replace a data person just like wholesale nobody's job is safe.

Source : [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 36:45](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=2205s)

### Notre méfiance dépend de notre connaissance de l'alternative humaine

*Philip Su · opinion*

Steve préfère la route aux voitures autonomes mais pas l'avion sans pilote. Philip répond qu'on sait à quel point les conducteurs peuvent être mauvais (alcool, téléphone), alors que les pilotes ne le sont visiblement pas autant ; la question est de savoir quelle part des emplois ressemble à l'un ou à l'autre.

> I know how bad drivers can be.

Source : [The Career Bet Every Engineer Must Make, 13:55](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=835s)

### On pardonne moins à une machine qu'à un humain

*Philip Su · opinion*

Même si Waymo est statistiquement plus sûr au kilomètre qu'un conducteur moyen, au premier blessé on veut un coupable. On pardonne davantage à un conducteur ivre qu'à une IA sobre, peut-être parce qu'on peut s'identifier à lui. C'est un frein psychologique à l'adoption.

> We have a psychological barrier against accepting machine fault.

Source : [The Career Bet Every Engineer Must Make, 14:29](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=869s)

### Certains préfèrent l'objectivité d'une machine au jugement humain

*Philip Su · anecdote*

À Londres, des chauffeurs sont passés d'une compagnie de mini-cabs à Uber parce que le répartiteur humain donnait les meilleures courses à ses favoris. Des jeunes préféreraient aussi un thérapeute IA pour ne pas se sentir jugés. Dans plusieurs domaines, l'absence d'humain est un atout.

> will give better jobs to the people they like and worse jobs to the people they don't.

Source : [The Career Bet Every Engineer Must Make, 16:40](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1000s)

### Une activité peut survivre à une IA meilleure si le plaisir est de battre des humains

*Philip Su · opinion*

Un champion de go a arrêté après sa défaite contre une machine, mais on n'a jamais autant joué aux échecs. Au poker, le plaisir pourrait tenir à la compétition entre humains, où un seul gagne, plutôt qu'à battre l'ordinateur.

> the joy is actually in beating someone else, not in beating the computer

Source : [The Career Bet Every Engineer Must Make, 1:09:12](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=4152s)

### Au poker, l'IA gagnerait par le nombre, à cause de la part de hasard

*Steve Huynh · opinion*

Le meilleur joueur ne gagne pas chaque année (Chris Moneymaker, mauvais joueur, a gagné en 2003). Si les IA étaient admises au tournoi à 10 000 dollars d'entrée, elles gagneraient environ une fois sur deux quand elles formeraient la moitié du champ ; il pense qu'on ne les admettra jamais.

> when more than 50% of the field is AI, yeah, that's when they'll start winning

Source : [The Career Bet Every Engineer Must Make, 1:07:32](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=4052s)

### Effet superstar : Spotify, les comédiens de doublage, puis les codeurs

*Philip Su · exemple*

La distribution mondiale fait que les meilleurs musiciens gagnent plus que jamais et que les autres ne peuvent plus vivre, alors qu'un barde local suffisait à un village. Une Scarlett Johansson pourra licencier sa voix et gagner davantage ; les autres comédiens n'en vivront pas. Philip Su s'attend à la même dynamique ailleurs.

> The top musicians make more than they have ever made in their whole lives.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 23:13](https://www.youtube.com/watch?v=BgE6yfblex0&t=1393s)

### Viser le top 10 %, sinon préparer un plan B

*Philip Su · conseil*

Les meilleurs développeurs gagneront plus qu'avant car ils créeront beaucoup plus de valeur, mais les autres auront des emplois moins payés ou pas d'emploi. Si on ne peut pas atteindre le top 10 %, se demander si on peut vivre avec moins, se reconvertir ou se spécialiser dans un domaine où on peut être dans ces 10 %. Il compare au basket : un coach de lycée gagne sa vie, seul le top 0,1 % devient LeBron.

> if you really can become in the top 10%, those people I think will always have jobs.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 24:53](https://www.youtube.com/watch?v=BgE6yfblex0&t=1493s)

### Des codeurs « niveau NBA » recrutés dès le lycée

*Philip Su · opinion*

La télévision et la publicité ont fait valoir le visage de Michael Jordan bien plus que les premiers contrats de baskets. La même agrégation de valeur s'appliquera aux codeurs : des offres à 20 ou 100 millions, comme chez Meta, ne paraissent absurdes que si l'on ignore cette distribution extrême.

> the same thing is going to happen with coders.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 26:30](https://www.youtube.com/watch?v=BgE6yfblex0&t=1590s)

## Juniors, intermédiaires et seniors : qui est exposé et comment former la relève

### Les jeunes ingénieurs s'inquiètent de l'IA bien plus que leurs aînés ne l'ont connu

*Demetri Spanos · anecdote*

Demetri anime un réseau informel de mentorat d'ingénieurs au début de la vingtaine, qui lui parlent beaucoup de leurs craintes sur l'IA pour leur carrière. Ce sont des inquiétudes que lui et Steve n'ont jamais eues au même âge.

> I hear from them a lot about uh concerns that that they have about AI in their careers that certainly uh you and I never had.

Source : [What Senior Engineers Are Actually Doing About AI, 1:06](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=66s)

### L'IA bouscule juniors et profils confirmés, mais avec des problèmes différents

*Demetri Spanos · opinion*

Demetri Spanos, qui a des décennies d'IA et de ML, décrit une diffusion progressive : réservée à quelques spécialistes chez Google ou Facebook il y a 20 ans, puis à des équipes ML de 4 ou 5 personnes vers 2015, elle touche maintenant presque tous les métiers de la tech. Les juniors et les profils en milieu ou fin de carrière sont tous deux perturbés, surtout sur le code, mais font face à des incitations et des problèmes très différents. Il faut donc les conseiller séparément.

> Those two groups face very different incentives and very different problems that they have to solve.

Source : [What Senior Engineers Are Actually Doing About AI, 2:14](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=134s)

### Ne plus embaucher de juniors, c'est préparer une pénurie de seniors

*Steve Huynh · opinion*

Les seniors ont d'abord été juniors : en cessant d'embaucher des débutants, on coupe la filière et il pourrait manquer de seniors dans cinq ans, d'autant que Steve doute que l'IA remplace bientôt un senior. Problème démographique : avec des entrées très structurées et des critères de réussite précis, une IA peut livrer un travail de junior de 1 000 à 5 000 lignes (Casey précise que Dimitri, tests à l'appui, la juge proche d'un junior). Steve demande comment un junior ou un jeune diplômé devrait aborder le marché.

> I do think that there's going to be a a lack of senior engineers.

> senior engineers used to be junior engineers. And so there's a pipeline effect

> Turns out senior engineers come from junior engineers.

Sources : [Should Managers Know How to Code?, 2:48](https://www.youtube.com/watch?v=dEVTAlYqTo4&t=168s) ; [Gergely Orosz on Tech's Entry-Level Crisis and What Comes Next, 22:58](https://www.youtube.com/watch?v=o7Asyo9s2_M&t=1378s) ; [Casey Muratori Doesn’t Care About AI (Here’s Why), 57:18](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=3438s)

### Qui formera les prochains seniors si l'IA fait le travail des juniors ?

*Christophe Bisciglia (nom déduit) ; Christophe Bisciglia · opinion*

Tant de code et de tâches autrefois confiés aux juniors sont désormais faits par l'IA que Christophe Bisciglia s'inquiète du renouvellement des ingénieurs seniors. Il ne croit pas pour autant que l'IA prendra complètement le relais ; il ne sait pas ce qui arrivera si elle fait aussi le travail des seniors, mais pense que tous les métiers vont changer.

> So many things that quote unquote junior engineers used to do, AI is doing now.

> I really worry where we're going to get our next generation of senior engineers if we don't have the junior engineers doing

Sources : [Where Will Our Next Senior Engineers Come From?, 0:00](https://www.youtube.com/watch?v=6fhe4DSW8aQ&t=0s) ; [Should You Leave Big Tech or Ride It Out? | Christophe Bisciglia, 54:43](https://www.youtube.com/watch?v=efC1_kSIGhA&t=3283s)

### Sans juniors, qui deviendra principal ?

*David Markley · opinion*

Les entreprises veulent des expérimentés capables de piloter, guider et vérifier l'IA ; si l'entrée se referme (il évoque 4 %), on ne sait pas comment former les futurs principals et staff.

> how do you train the experts?

Source : [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 1:44:25](https://www.youtube.com/watch?v=RhGbvprFzGw&t=6265s)

### Embauche de juniors chez Anthropic divisée par deux (ordre de grandeur)

*Steve Huynh · chiffre*

Steve, de mémoire : la part de juniors et jeunes diplômés dans les embauches d'Anthropic serait passée d'environ 16-18 % à 8 %. D'où l'enjeu de compresser l'expérience pour atteindre vite le niveau mid ou senior.

Source : [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 1:43:21](https://www.youtube.com/watch?v=RhGbvprFzGw&t=6201s)

### « Comment les débutants formeront-ils leur goût et leur jugement si l'IA fait leur apprentissage ? »

*Steve Huynh · question*

C'est ce qui inquiète le plus Steve : le jugement s'est formé en faisant soi-même ce que les modèles font désormais. La question vise juniors et personnes en reconversion.

> how do they develop a taste and judgment

Source : [How Engineers Break Into The Top 1% | Michael Novati, 18:52](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=1132s)

### L'IA creuse un écart en K entre ingénieurs expérimentés et débutants

*Steve Huynh · opinion*

Une très bonne solution au mauvais problème est pire que rien. Les seniors, avec goût, jugement et cicatrices, savent encadrer les agents et multiplier leur production. Les autres tâtonnent parce qu'ils ne savent pas quoi construire ni quoi demander au modèle.

> the people with the taste and judgment and the the war scars, right? They're able to wrangle all of these agents

Source : [How Engineers Break Into The Top 1% | Michael Novati, 23:56](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=1436s)

### Les entreprises d'IA paient des seniors pour capter leur jugement, une menace à long terme

*Michael Novati · opinion*

Selon Novati, des plateformes comme Mercor emploient des ingénieurs seniors à environ 1 200 dollars de l'heure pour entraîner les modèles. Les LLM n'ont pas encore capturé ce jugement, mais cela pourrait menacer les seniors.

> LLMs are trying to capture the taste and judgment of engineers

Source : [How Engineers Break Into The Top 1% | Michael Novati, 31:39](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=1899s)

### Petites cellules junior plus senior, comme un apprentissage

*Steve Huynh · opinion*

Selon The Pragmatic Engineer, les offres de développeurs ont augmenté depuis environ six mois (peut-être un paradoxe de Jevons), d'où un optimisme mesuré. Comme les résultats obtenus avec l'IA varient beaucoup selon l'expérience, Steve imagine des petites équipes (pods), même avec 20 à 50 rapports par manager, où le junior observe le senior piloter l'IA, comme l'apprentissage médiéval : on y transmet ce qui ne s'écrit pas. Aujourd'hui, des équipes nombreuses sur un même codebase communiquent mal.

> we might have this two-slice team

> the mentorship and pairing with somebody of with with more experience allows you to communicate all of these things that are difficult to write down

Sources : [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 1:46:05](https://www.youtube.com/watch?v=RhGbvprFzGw&t=6365s) ; [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 1:46:37](https://www.youtube.com/watch?v=RhGbvprFzGw&t=6397s)

### GitHub augmente ses embauches juniors parce qu'ils sont natifs de l'IA.

*Gergely Orosz · exemple*

Selon le PDG de GitHub rapporté par Gergely, les jeunes diplômés utilisent ChatGPT sans crainte et GitHub veut cette mentalité, au point de vouloir changer sa boucle d'entretien pour encourager l'usage de Copilot. Gergely voit dans cette hausse un signe qu'ils ont compris quelque chose.

> they use chat GPT without thinking they're not afraid of it they love it

Source : [Gergely Orosz on Tech's Entry-Level Crisis and What Comes Next, 26:18](https://www.youtube.com/watch?v=o7Asyo9s2_M&t=1578s)

### Les juniors natifs de l'IA sont recherchés : Cloudflare et 1 111 stagiaires

*Steve Huynh · chiffre*

Steve dit que Cloudflare embauche quelque chose comme 1 111 stagiaires, ces jeunes « AI first » apportant de l'énergie, peut-être pour faire monter la part des 2 %. Les juniors qui adoptent l'IA lui paraissent bien placés.

> The juniors are oddly in an okay place

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:10:00](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4200s)

### Juniors et intermédiaires : l'IA permet de dépasser des seniors sceptiques

*Invité (nom inconnu) ; Kun Chen · conseil*

Pour un junior ou un profil intermédiaire, c'est une occasion de doubler les seniors qui ont beaucoup d'expérience mais ne croient pas encore à l'IA : l'écart s'est beaucoup réduit. Les compétences liées à un langage ou framework précis (Java, C#) valent moins. Savoir exploiter la puissance de calcul des agents permet de faire bien plus que ceux qui s'appuient seulement sur leur expérience de mécaniques très précises.

> see this as a really good opportunity to leapfrog some of the senior engineers (Invité (nom inconnu))

> see this as a really good opportunity to leapfrog some of the senior engineers. (Kun Chen)

Sources : [Is Now the Right Time to Go All In With AI?, 0:00](https://www.youtube.com/watch?v=oqAE3aRtE1o&t=0s) ; [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:11:06](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4266s)

### Les seniors qui adoptent l'IA sont relativement protégés, pas ceux qui la refusent

*Chris Brown · opinion*

D'après ce qu'il a vu récemment chez Amazon, la plupart des seniors sont assez en sécurité s'ils adoptent les outils. Il voit une bifurcation : certains refusent de les utiliser, d'autres, comme lui, les voient comme un accélérateur qui permet d'en faire beaucoup plus.

> most senior folks are pretty safe if they're adopting the tools.

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 18:39](https://www.youtube.com/watch?v=frqiUkjxAOE&t=1119s)

### Les plus exposés à l'IA sont les ingénieurs du milieu de carrière

*Chris Brown · opinion*

Il s'inquiète moins pour les débutants, natifs de ce nouvel écosystème, et pour les très seniors, dont l'expérience reste nécessaire et qui n'ont plus que 5 à 10 ans à travailler. Le groupe coincé est au milieu : il doit apprendre les outils, n'a pas encore une grande expérience, et on lui dit que l'outil la remplacera.

> I think there's this huge group in the middle who are are sort of caught out.

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 19:11](https://www.youtube.com/watch?v=frqiUkjxAOE&t=1151s)

### Les ingénieurs intermédiaires qui ne se mettent pas à fond à l'IA risquent d'être distancés

*Steve Huynh · conseil*

Selon lui, c'est ce niveau qui pourrait être pris en étau : il faut construire vite, ou au moins en avoir l'air, face à une nouvelle promotion qui exploite l'IA. Le passage d'intermédiaire à senior ne lui semble pas être une grande marche.

> mid-level engineers that don't go all in on AI are going to be left behind

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:00:06](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=3606s)

### Ce qui reste précieux chez les seniors : architecture et exploitation de systèmes

*Kun Chen · opinion*

Maintenir un système évolutif, gérer une production instable, faire passer à l'échelle : les modèles y sont encore faibles. Les seniors peuvent aussi orchestrer beaucoup d'agents sans que cela tourne au désordre.

> how do we maintain a scalable system? How do we deal with flaky production?

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:13:55](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4435s)

### Les seniors sont coincés entre revue du code IA et pression de la direction

*Steve Huynh · opinion*

Ils relisent toutes les PR générées par IA pour la sécurité et subissent en même temps la pression des dirigeants pour mettre l'IA partout. D'où une crise d'identité sur le rôle et la définition de la réussite (1:16:40).

> I think a lot of senior engineers right now are stuck between a rock and a hard place.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:16:07](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4567s)

### Les équipes rétrécissent et les seniors tirent le plus des agents IA

*Demetri Spanos · opinion*

Dans les entreprises qu'il voit, la taille des équipes diminue et les meilleurs résultats viennent de gens très expérimentés qui connaissent les limites de l'IA et savent les contourner. Une piste évoquée dans l'échange : associer juniors et seniors pour diriger les agents ensemble et transmettre l'expérience.

> the best results at least for now still seem to be coming from very experienced people using the AI's and knowing knowing what the limitations are

Source : [How Engineers Become Invaluable (AI Can't Do This), 1:03:52](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=3832s)

### Un débutant devrait envisager un plan B face à l'IA

*Casey Muratori · opinion*

Muratori, qui se dit indifférent à l'IA et préfère programmer lui-même, estime que s'il débutait aujourd'hui il se demanderait s'il lui faut un plan de secours, par exemple droit ou médecine, des professions protégées. Personne ne sait jusqu'où ces outils progresseront. Si la programmation cessait d'être payée, elle deviendrait pour lui un passe-temps.

> getting into the industry now I definitely would consider like oh should I you know should I have a backup plan

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 45:24](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2724s)

## Rester employable : quoi faire dans sa carrière

### Un ingénieur ou manager ne peut pas ignorer l'IA

*Incertain · opinion*

Il faut jouer avec les outils, regarder comment les gens s'en servent et suivre l'actualité. Juger que l'IA ne produit que des déchets sans l'avoir essayée dans les trois derniers mois n'est pas valable, car tout change trop vite.

> have you used it in the last 3 months?

Source : [The Career Advice Every Engineer Needs Right Now, 0:43](https://www.youtube.com/watch?v=79bFC3V19V4&t=43s)

### Camp « augmentation » : pousser l'usage des agents à fond ; camp « remplacement » : changer de compétences

*Philip Su · conseil*

Si tu crois à l'augmentation : faire tourner huit agents en parallèle comme les meilleurs, construire des sous-agents personnalisés, payer les versions maximales de Cursor, Claude Code et deux autres outils (il évoque 900 dollars par mois). Si tu crois au remplacement : changer activement de compétences en supposant que ton poste disparaît.

> If you're in the augment camp, you should be doubling down on running eight agents at a time right now the way the best people are.

Source : [The Career Bet Every Engineer Must Make, 37:40](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=2260s)

### Se disrupter soi-même avant que le monde le fasse

*Philip Su · conseil*

Puisqu'on ne sait pas quels métiers resteront stables, survivront ceux qui s'adaptent vite et surfent sur la vague au lieu de vouloir l'arrêter. Il applique le dilemme de l'innovateur à sa propre carrière.

> a person who really disrupts themselves before the world disrupts them is going to be the one who actually survives this.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 22:09](https://www.youtube.com/watch?v=BgE6yfblex0&t=1329s)

### Un développeur qui n'adopte pas les outils IA est en train de perdre

*Incertain · conseil*

Cela vaut pour les développeurs en poste comme pour ceux qui essaient d'entrer dans le métier. Les métiers manuels ne sont pas menacés, mais les gens ne s'y reconvertissent pas en pratique, donc il faut maîtriser l'IA.

> if you are not embracing AI tools right now, you are losing.

Source : [The Career Bet Every Engineer Must Make, 38:46](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=2326s)

### La prise en main des outils d'IA est rapide : on en surestime l'importance

*NeetCode ; Incertain · opinion*

Les outils comme Cursor ou Claude Code sont parmi les plus intuitifs : un programmeur peut se mettre à niveau, et rattraper un an de nouveautés, en environ une journée, même après un long retard. Il reste quelques subtilités, comme demander d'abord un plan à l'outil avant de l'exécuter, ce qui n'est pas une courbe d'apprentissage pour un développeur. Les gens se focalisent beaucoup trop sur cet apprentissage ; NeetCode ne croit pas à la formule « quelqu'un qui utilise l'IA vous remplacera ».

> if you need to ramp up on the latest AI tools, you can do it in like a day. (NeetCode)

> if you need to ramp up on the latest AI tools, you can do it in like a day. (Incertain)

Sources : [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 38:59](https://www.youtube.com/watch?v=LLUldqkvS6g&t=2339s) ; [Stop Obsessing Over AI Tools - They're Stupidly Easy to Learn, 0:00](https://www.youtube.com/watch?v=ebBul5ilkBI&t=0s)

### Le risque : être remplacé par quelqu'un qui utilise l'IA

*Incertain · opinion*

Ce n'est pas l'IA elle-même qui remplacera un ingénieur, mais une personne qui sait s'en servir. Les outils étant faciles d'accès, même pour qui n'a jamais utilisé un terminal, il n'y a pas de raison de ne pas les adopter.

> AI is not going to replace you. Somebody using an AI tool is going to replace you.

Source : [Stop Obsessing Over AI Tools - They're Stupidly Easy to Learn, 0:39](https://www.youtube.com/watch?v=ebBul5ilkBI&t=39s)

### Intégrer l'IA à son travail tout de suite, en restant sceptique et sélectif

*Invité (nom inconnu) ; Sundas Khalid · conseil*

L'IA ne prendra pas votre travail mais en fera partie : mieux vaut l'intégrer tôt au quotidien, pour qu'elle vous rende meilleur dans votre métier. Restez sceptique, n'en dépendez pas à 100 %, ne misez pas sur le vibe coding, et choisissez avec soin vos outils parmi les nombreux lancements.

> So embrace AI where you can, but be skeptic. Don't 100% depend on it. (Invité (nom inconnu))

> Yeah, it's not going to take over your job, but it's going to be part of your job. (Sundas Khalid)

Sources : [How to Future-Proof Your Tech Career: Embrace AI, 0:00](https://www.youtube.com/watch?v=HVZ-vEyQt5k&t=0s) ; [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 33:57](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=2037s)

### Utilisez tous les nouveaux produits pour forger votre intuition

*Aneesh Chopra · conseil*

Le cofondateur d'Aneesh, passionné de technologie, avait toujours 3 à 9 mois d'avance d'intuition parce qu'il essayait tout. Essayez la plupart des grands produits et modèles à leur sortie, même sans les utiliser très bien : ce sont des sources primaires.

> There's just so much alpha in using the products and having your own intuition.

Source : [The New Career Map for Software Engineers, 15:24](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=924s)

### Urgence d'apprendre l'IA : les projets importants vont aux 2 %

*Kun Chen · conseil*

Les entreprises confient les projets à fort impact aux meilleurs utilisateurs avec des jetons illimités. Les équipes qui donnent encore des estimations de 3 mois pour renommer un bouton (1:04:23) risquent d'être jugées inutiles par les CTO.

> they are moving the impactful projects to those 2% people

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:03:49](https://www.youtube.com/watch?v=q3ca41YIZjc&t=3829s)

### Traiter les outils d'IA comme un échafaudage temporaire

*Kun Chen · conseil*

Copilot, Cursor, Claude Code puis les orchestrateurs : tout change en 3 ans et continuera tant que les modèles progressent. Ne pas trop investir dans un outil précis ; supposer qu'on reconstruira tout tous les 6 mois et cultiver l'apprentissage continu (1:08:51).

> assuming everything is just temporary scaffold and we're going to rebuild everything every 6 months or maybe even faster.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:07:45](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4065s)

### Les entreprises gardent et récompensent ceux qui appliquent vraiment l'IA

*Steve Huynh · critère, opinion*

Les gros contributeurs et hauts performeurs qui comprennent l'IA et savent piloter des agents sont plus récompensés que jamais, alors qu'on imaginait six mois plus tôt remplacer les équipes d'ingénieurs par des chefs de produit avec un abonnement Claude Code, ce qui ne s'est pas vérifié. D'après ce que Steve voit, ceux qui appliquent l'IA à leur travail sont retenus ; ceux qui ne contribuent pas clairement et ne s'y mettent pas risquent davantage d'être licenciés.

> people that are really leaning into AI and applying it to their current workforce, those are the people that are being retained.

> people that are really leaning into AI and applying it to their current workforce, those are the people that are being retained.

Sources : [What Senior Engineers Are Actually Doing About AI, 44:51](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=2691s) ; [AI Is Pushing Out Top Performers, Here’s Why, 7:04](https://www.youtube.com/watch?v=Gp92Lqot-V8&t=424s)

### Son assurance : utiliser l'IA pour livrer plus de choses, plus vite

*Steve Huynh · conseil*

La productivité se juge sur ce qui est produit. Livrer davantage et plus vite grâce à l'IA est selon lui une bonne police d'assurance pour garder son poste.

> a good way to have an insurance policy is to use AI to to ship more things at higher speed.

Source : [AI Is Pushing Out Top Performers, Here’s Why, 10:54](https://www.youtube.com/watch?v=Gp92Lqot-V8&t=654s)

### Des experts très performants partent parce qu'on leur impose une façon de travailler avec l'IA

*Demetri Spanos · opinion*

Le statut de haut performeur dépend désormais de la perception à travers l'IA. L'invité connaît des spécialistes objectivement excellents avant l'IA (exemple hypothétique : un expert en sécurité de plusieurs décennies) qui ont donné leur démission, estimant ne plus pouvoir travailler avec la rigueur que le métier exige.

> all of that is contingent on being a high performer, viewed as a high performer through AI.

Source : [AI Is Pushing Out Top Performers, Here’s Why, 7:38](https://www.youtube.com/watch?v=Gp92Lqot-V8&t=458s)

### Faire en sorte que le directeur préfère passer par vous plutôt que par l'IA

*Demetri Spanos · conseil*

Un directeur pourrait demander directement à un LLM « améliore la latence P95 » ; votre valeur est la compréhension et l'expertise qui permettent de le faire mieux que lui, pour qu'il continue à vous confier le travail. Il ne faut pas le faire de façon pathologique (rétention d'information, système obscur qui garantit l'emploi) mais de façon vertueuse. Demetri Spanos raisonne sur un horizon d'environ 5 ans (au moins) pour les juniors qu'il mentore.

> whatever it is you do with AI, make sure that someone at the director level still prefers to route that through you

> make sure that someone at the director level still prefers to route that through you rather than routing it directly to the AI.

Sources : [What Senior Engineers Are Actually Doing About AI, 17:37](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=1057s) ; [Do Engineers Actually Need to Understand AI Code?, 9:53](https://www.youtube.com/watch?v=UqXg5l-8VZY&t=593s)

### Garder l'avantage sur le LLM en lisant le code et en connaissant l'architecture

*Demetri Spanos · méthode, conseil*

Quand le directeur vous sollicite, pouvoir répondre que vous avez lu le code, que vous comprenez l'architecture et que vous saurez orienter le LLM à tel et tel endroit, ce qu'il ne saurait pas faire. Cet avantage vaut pour l'instant : le jugement d'ingénierie informel des IA s'améliore, on ne sait pas de combien, et il est difficile à quantifier.

> I can direct the LLM to work here and here and here and the director wouldn't know to do that.

> the director wouldn't know to do that.

Sources : [What Senior Engineers Are Actually Doing About AI, 18:43](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=1123s) ; [Do Engineers Actually Need to Understand AI Code?, 11:00](https://www.youtube.com/watch?v=UqXg5l-8VZY&t=660s)

### Ignorer les fondamentaux peut passer 2 ou 3 ans, pas forcément après

*Demetri Spanos · opinion*

À court terme, les modèles progressent tant et les profils « AI natives » sont si recherchés qu'on peut se passer de la compréhension bas niveau. Au-delà, c'est spéculatif : risque de ne plus savoir évaluer les réponses de l'IA sur des tâches dépassant le niveau junior.

> I think you could at least in the very short term like the next two or three years you could just ignore all that stuff and it would probably work

Source : [Do Engineers Actually Need to Understand AI Code?, 0:32](https://www.youtube.com/watch?v=UqXg5l-8VZY&t=32s)

### Même les sceptiques admettent que l'IA fera une grosse part du code d'ici quelques années

*Demetri Spanos · opinion*

Selon lui, même la plupart des sceptiques jugent que l'IA progresse assez vite pour représenter d'ici 3 ou 4 ans une part importante au moins du code à faible enjeu. Pour les enthousiastes, on y est déjà : hors problèmes les plus durs, les modèles frontière suffisent avec des tests. Des gens qui disaient il y a six mois ne jamais vouloir l'utiliser jugent désormais cela inévitable, d'où l'anxiété des jeunes diplômés sur la valeur de leurs compétences dans 5 ans.

> from the boosters case, we're basically already there.

Source : [What Senior Engineers Are Actually Doing About AI, 2:47](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=167s)

### Devenez un ingénieur produit à la frontière

*Steve Huynh · conseil*

Steve résume le conseil durable aux développeurs juniors et intermédiaires : adopter la nouvelle technologie, se pencher sur les outils, devenir ingénieur produit plutôt qu'un spécialiste back-end enfermé qui fait tourner la machine. Aneesh approuve.

> becoming a product engineer instead of just a you know, some back end you know, nerd in the closet

Source : [The New Career Map for Software Engineers, 27:35](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1655s)

### Très optimiste pour l'ingénieur produit qui a du goût

*Tuomas Artman · opinion*

L'IA permet d'essayer ses idées bien plus vite. Celui qui a du goût et sait ce qu'il veut construire est bien placé, même si l'IA n'avançait plus.

> if you have good taste and you know what you want to build, um you probably have a have a good time

Source : [Why Promotions Can Quietly Kill Great Engineers, 38:10](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2290s)

### L'ingénieur qui ne fait que brancher des données risque d'avoir plus de mal

*Tuomas Artman · conseil*

Si on se contente de déplacer des données d'un tuyau à l'autre sans connaître le produit, l'IA deviendra si bonne à cela qu'il faudra peut-être trouver une autre niche.

Source : [Why Promotions Can Quietly Kill Great Engineers, 38:43](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2323s)

### Être fiable sur du travail à faible impact devient dangereux avec l'IA

*Steve Huynh · opinion*

Plus on est fiable sur ce type de travail, plus on en reçoit, jusqu'à être remplacé par une IA entraînée sur ce qu'on a produit. Le travail confortable et maîtrisé est le premier automatisé. Ne pas vouloir grimper est un choix respectable, mais rester sur place n'est pas être en sécurité.

> The fastest way to endanger your career is to become reliable at low impact work.

Source : [Nobody Is Coming to Save Your Career, 0:31](https://www.youtube.com/watch?v=jSleBySk9sI&t=31s)

### Seul le travail qui fait un peu peur continue de prendre de la valeur

*Steve Huynh · conseil*

Il y a cinq ans, rester bloqué signifiait une progression lente ; aujourd'hui cela accélère le licenciement. Si ta valeur repose sur ce que tu sais déjà faire, elle baisse chaque trimestre. Le travail inconfortable construit le goût, le jugement et l'expérience que les modèles n'ont pas encore.

> The only work that still compounds is the work that scares you a little because that's the work that builds the taste judgment and experience the models don't have yet.

Source : [Nobody Is Coming to Save Your Career, 3:50](https://www.youtube.com/watch?v=jSleBySk9sI&t=230s)

### Automatisez agressivement ce qui n'a pas de valeur différenciante

*Steve Huynh · conseil*

Il n'y a rien de sacré dans un clic de souris : on devrait être récompensé d'automatiser. Confier à l'ordinateur et à l'IA tout le travail lourd non différenciant ; écrire ses scripts à la main serait absurde, comme se priver du copier-coller (un script lui prenait de nombreuses heures ; il en prend encore, mais délègue). À l'objection que la récompense est plus de travail, Steve répond : tant mieux si ce travail a plus de levier et un périmètre plus large ; si c'est le même type de travail, automatisez au niveau méta. Il ne croit pas qu'il faille protéger le travail actuel.

> I don't buy this idea that we should like protect the work that we're doing today.

> you should aggressively use computers and AI for undifferentiated heavy lifting

Sources : [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 35:36](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=2136s) ; [My Simple Productivity System With Notion A.I. (FREE TEMPLATES), 5:41](https://www.youtube.com/watch?v=hmxrOkhUWZ4&t=341s)

### Les compétences humaines resteront, ne pas déléguer sa réflexion à l'IA

*David Markley · opinion*

Selon David, amener des gens à travailler ensemble et piloter l'IA (plutôt que la consommer) rendra plus employable. L'IA peut atrophier mémoire et fonctions exécutives ; il l'utilise tout le temps mais il faut entretenir sa pensée.

> the most survivable thing is learning how to work with other people

Source : [Why Quiet Engineers Stay INVISIBLE (And How to Fix It), 1:20:39](https://www.youtube.com/watch?v=RhGbvprFzGw&t=4839s)

### Le bug d'UI que l'IA ne savait corriger qu'avec un harnais de test

*Steve Huynh · anecdote*

Steve rapporte une interview de Peter Steinberger (OpenClaw) : bloqué sur un bug d'interface difficile en vibe coding, il aurait créé une version en ligne de commande de l'UI pour que l'IA voie l'entrelacement à l'origine du bug. Il conseille au candidat passionné de tests de glisser cela dans son CV (« je répare votre UI générée par IA »).

> he was vibe coding, and there was some really, really difficult UX bug

Source : [I Coached a Front-End Engineer to Sound Senior (Live), 54:25](https://www.youtube.com/watch?v=kt7HzEMHYbU&t=3265s)

### Le test d'UI est une spécialité qui résiste bien à l'IA

*Steve Huynh · opinion*

Beaucoup de gens vont faire du front-end avec des agents et produire des bugs d'interface très vilains. Créer une jolie UI et la revue de code IA seront peut-être réglées en quelques mois, mais le test d'interface paraît durable selon lui (avis donné fin mai 2026, avec réserve sur les futurs modèles).

> UI testing, I think that that's durable. So I I would really style myself around that if you're looking for a job right now.

Source : [I Coached a Front-End Engineer to Sound Senior (Live), 57:11](https://www.youtube.com/watch?v=kt7HzEMHYbU&t=3431s)

### Travail manuel et compréhension en profondeur sous-évalués, IA surévaluée

*Gergely Orosz (nom déduit) ; Gergely Orosz · opinion*

Selon Gergely Orosz, l'IA est surévaluée et le travail manuel sous-évalué : on a trop tendance à vouloir tout déléguer à Copilot. Il cite Chip Huyen, qui a suivi à la main 900 dépôts pour faire son schéma, sans outil d'IA. Comprendre chaque étape de ce que produit une IA ou un framework prend plus de temps mais rend expert, jusqu'au niveau senior ou staff que l'on appelle pour résoudre les problèmes.

> when you go down and understand every single step it takes longer but eventually you will become that expert

> I do think doing things manually is undervalued.

Sources : [What's Overvalued vs Undervalued in Tech Right Now, 0:00](https://www.youtube.com/watch?v=iLBe0LVp-9I&t=0s) ; [Gergely Orosz on Tech's Entry-Level Crisis and What Comes Next, 38:22](https://www.youtube.com/watch?v=o7Asyo9s2_M&t=2302s)

### Faire un projet d'infrastructure difficile plutôt qu'un énième front-end

*Invité (nom inconnu) · conseil, critère*

L'IA rend les projets bien plus rapides et on sous-estime ce qu'on peut créer. Étudiants : au lieu d'un front-end, cloner un service comme AWS Lambda, par exemple à partir d'un sujet vu en cours ; on y rencontre des problèmes intéressants. Un projet difficile sur le CV démarque facilement : les occasions abondent parce que les gens évitent ce qui est dur, comme les vidéos d'algorithmique en 2020. Si on y prend plaisir, cela fait sortir du lot.

> Try to create a clone of some kind of infrastructure service like AWS Lambda or something.

> if you had that on your resume, you'd stand out so easily.

Sources : [Why Everyone Does Frontend Projects (And You Shouldn't), 0:00](https://www.youtube.com/watch?v=z0Zeb3ZBNZs&t=0s) ; [Why Everyone Does Frontend Projects (And You Shouldn't), 0:40](https://www.youtube.com/watch?v=z0Zeb3ZBNZs&t=40s)

### Les recruteurs veulent un signal sur votre capacité à produire avec l'IA

*Michael Novati ; Michael Novati (nom déduit) · critère*

L'IA est devenue un outil quotidien, comme VS Code ou Stack Overflow, et influence fortement la productivité : le recrutement doit en capter un signal, même si les entreprises cherchent encore comment. Ordre de grandeur avancé par Michael Novati : à compétences égales, un candidat qui ne sait pas s'en servir pourrait produire 0 à 1x, contre 5x pour quelqu'un de très bon. Il pense que l'IA en entretien est là pour rester, même si le format continuera d'évoluer.

> if you hire someone who can't do that, they might be a like zero or 1x output and someone who's really good with AI might be 5x

> you need to have test some signal for that to know when you're hiring someone

Sources : [How Engineers Break Into The Top 1% | Michael Novati, 51:30](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=3090s) ; [Are AI Coding Interviews Here to Stay?, 0:00](https://www.youtube.com/watch?v=fBZNwIy2DcQ&t=0s)

### Un manager qui reste dans les détails techniques est plus employable

*Incertain · conseil*

Certaines entreprises n'attendent pas que leurs managers soient techniques, mais les postes de manager sont devenus instables et ceux qui peinent à retrouver sont restés longtemps déconnectés : on embauche des purs managers en croissance, pas en repli. Qui ne veut pas de technique peut s'orienter vers le produit ou d'autres fonctions.

> people who are really struggling to find a new

Source : [Should Managers Know How to Code?, 1:08](https://www.youtube.com/watch?v=dEVTAlYqTo4&t=68s)

### La peur d'être remplacé poussera plutôt à produire davantage avec l'IA qu'à prendre du temps libre

*Michael Novati · opinion*

Historiquement, les gains de productivité ont augmenté les loisirs. L'IA menace directement de nombreux emplois, donc la pression à se démarquer pour garder son poste pourrait conduire à plus de production. Il présente cela comme incertain.

> I might actually lean into the more output, more value creation than the efficiency side.

Source : [How Engineers Break Into The Top 1% | Michael Novati, 1:05:52](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=3952s)

### Les plus précieux demain : de bons programmeurs pas attachés à l'acte de coder

*Invité (nom inconnu) ; Casey Muratori · opinion*

Le métier pourrait devenir la surveillance d'IA : même de très bons programmeurs pourraient devoir relire et ramener au niveau attendu le code généré. Les plus précieux seraient ceux qui maîtrisent la programmation, aiment lire et vérifier, et voulaient surtout le résultat : ils ne s'épuiseront pas et sauront réparer les dégâts. Ceux qui, comme Casey, aiment avant tout écrire le code risquent de partir ; il se sent chanceux d'avoir vécu une époque où ce plaisir était bien payé.

> we need you to babysit these AIs. (Invité (nom inconnu))

> People who really knew programming very well but never really cared that much about the actual crafting of it. (Casey Muratori)

Sources : [The New Most Valuable Programming Job: AI Babysitter, 0:00](https://www.youtube.com/watch?v=ayZsjwzjars&t=0s) ; [Casey Muratori Doesn’t Care About AI (Here’s Why), 55:38](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=3338s)

### Choisir de ne pas suivre le battage autour de l'IA

*Casey Muratori · opinion*

Il ne la juge pas forcément surévaluée : elle ne l'intéresse simplement pas. Avec tant d'argent et d'attention sur le sujet, ce qui doit arriver arrivera sans lui, et il n'en veut pas à ceux qui en parlent.

> there's so much money and so much attention being paid to it. I don't need to care.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 43:07](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2587s)

### Qualité, éthique et épanouissement sont trois questions distinctes

*Casey Muratori · opinion*

La façon dont l'IA a été construite est une préoccupation légitime, tout comme la qualité de ce qu'elle produit. Mais ces critiques sont différentes de la question : est-ce que je retire de ce travail la satisfaction que j'y cherchais ?

> those concerns are different than am I getting the fulfillment that I wanted out of what I was doing

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 11:34](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=694s)

### D'où vient la fracture entre les gens sur l'IA

*Casey Muratori · opinion*

Celui qui veut le produit final peut légitimement avoir rejeté l'IA il y a un an et l'adopter aujourd'hui. Celui qui veut programmer soigne aussi la qualité, mais le produit n'est qu'un sous-produit : son avis ne changera pas, car il n'a jamais dépendu de qui fait mieux.

> That was a byproduct of the activity you actually wanted, which is programming a computer.

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 12:06](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=726s)

### Le seuil à partir duquel l'IA vaut le coup varie selon chacun

*Casey Muratori · opinion*

Si l'on veut seulement le produit, la question est de savoir si l'IA fait assez bien et plus vite que soi. La réponse dépend des compétences, notamment de l'aisance et de la vitesse à lire du code.

> it depends on your skill set, it depends on how good you are at like reading code

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:24:16](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=5056s)

### Un langage de programmation est plus précis que la langue naturelle

*Casey Muratori · opinion*

Expliquer l'informatique en anglais est déjà son métier d'éducateur ; quand il code, il veut un contrôle direct, quitte à descendre en assembleur. La probabilité qu'il veuille programmer en anglais est nulle.

> I want to program in a programming language. It's so much more precise

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 1:23:43](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=5023s)

### Refuser le vibe coding, c'est tenir au moteur thermique

*Invité (nom inconnu) · opinion*

Il en fait tous les jours. Les passionnés de moteurs thermiques sont frustrés que les VE les surpassent en étant ennuyeux à conduire ; un ingénieur qui n'est là que pour écrire du code trouvera le métier différent, mais la performance le vaut.

> if you're an engineer that's really only there to write code, just like you're a driver that's really only there to drive, you're going to you're going to find that it's different

Source : [Most Programmers Today Are Dinosaurs, 0:00](https://www.youtube.com/watch?v=wVfyy3mjU-M&t=0s)

### Ceux restés à Cursor et Windsurf sont des « dinosaures »

*Invité (nom inconnu) · opinion*

Il voit un gouffre entre ceux qui l'ont franchi et « volent » et ceux qui marchent encore à quatre pattes avec leur Cursor ou leur Windsurf. Formule volontairement provocante.

> There's a chasm of the people who have jumped across it and are now flying

Source : [Most Programmers Today Are Dinosaurs, 0:42](https://www.youtube.com/watch?v=wVfyy3mjU-M&t=42s)

## Le nouveau métier : chef d'équipe d'agents, rôles produit et généralistes

### Le développeur devient chef d'une équipe d'agents

*Steve Huynh · opinion*

Les outils ont progressé des exercices bien définis à la lecture de toute une base de code avec planification avant d'écrire. Quand le volume de code ne distingue plus, l'ingénieur devient chef d'une équipe d'agents, comme des stagiaires très capables qu'il faut recadrer et empêcher de dérailler. L'expérience d'avoir vu des projets échouer de nombreuses façons permet de reconnaître les mêmes échecs quand on lâche des agents sur un projet. Steve demande si l'époque de la machine à coder touche à sa fin.

> when I unleash a team of agents on a project, >> they all fail in this a way that I'm very familiar with

> your role is as a team lead

Sources : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 42:00](https://www.youtube.com/watch?v=BgE6yfblex0&t=2520s) ; [How Engineers Break Into The Top 1% | Michael Novati, 14:25](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=865s)

### Le programmeur devient chef d'équipe d'agents

*Steve Yegge · opinion*

Les agents font des choses brillantes ou stupides à parts égales ; votre travail est de faire passer les bonnes. Cela demande d'autres compétences, y compris un autre usage de git.

> you're not a programmer anymore. You're a um a team lead.

Source : [Vibe Coding Is The Only Future - Steve Yegge, 29:54](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1794s)

### Le rôle traditionnel du contributeur individuel est sans doute terminé

*Philip Su · opinion*

L'IC traditionnel se concentrait sur un problème et discutait des compromis avec deux collègues. Avec les agents, on fait un travail de manager : prioriser entre agents, arbitrer entre deux LLM en désaccord, planifier la semaine et déléguer presque tout. Philip précise avoir alterné environ six fois entre management et IC dans sa carrière.

> I do think the traditional role of the individual contributor is probably over.

Source : [The Career Bet Every Engineer Must Make, 2:47](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=167s)

### Coder avec l'IA rend très productif mais transforme le métier en relecture de code

*Philip Su · opinion*

Il est hyperproductif avec l'IA mais passe une grande partie de ses journées à relire son code médiocre, alors qu'il aimait l'écrire. L'employeur attend le maximum de production pour le salaire, ce qu'il trouve juste. Il distingue ce qui est le plus productif commercialement de ce qu'on aime faire, comme on taille du bois pour le plaisir.

> my job will suck relative to how it used to. Right now, I'm going to basically be reviewing subpar code the whole day.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 40:55](https://www.youtube.com/watch?v=BgE6yfblex0&t=2455s)

### Travailler avec une IA est désormais la norme ; l'humain apporte goût et vue d'ensemble

*Steve Yegge · opinion*

L'IA sera très bonne à votre travail, et vous serez le filet de sécurité qui donne la direction. Les nouveaux chantiers créeront des emplois pour ceux qui l'acceptent tout de suite.

> you are going to be working with an AI to do your job from now on and the AI is going to be very good at your job

Source : [Vibe Coding Is The Only Future - Steve Yegge, 24:20](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1460s)

### On passe d'un pilotage prescriptif des LLM à un pilotage déclaratif

*Steve Huynh · opinion*

Steve insiste pour toujours savoir quels leviers permettent d'obtenir les résultats voulus, ce qui est difficile sans comprendre l'intérieur. Il voit une tension : l'usage des LLM glisse de « voici comment faire » à « voici ce que je veux, peu importe comment ».

> You should always have a really good sense of that.

Source : [What Senior Engineers Are Actually Doing About AI, 20:17](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=1217s)

### Le travail va glisser vers décider quoi construire et orchestrer les agents

*Tuomas Artman · opinion*

Si les agents livrent de grandes fonctionnalités sur plusieurs jours, les outils de projet serviront surtout à déterminer quoi construire. Les ingénieurs délégueront davantage, orchestreront des agents et reliront leur travail.

> you will be using more agents um and you do more delegation

Source : [Why Promotions Can Quietly Kill Great Engineers, 37:01](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2221s)

### Le travail se déplace du code vers la définition de ce qu'il faut construire

*Kun Chen · opinion*

L'IA est passée du stagiaire au développeur junior capable d'une tâche entière. Puisque le code est rapide, le temps va aux exigences et au choix de la bonne chose à construire ; sinon les équipes croulent sous 20 prototypes à relire, parfois venus de VP et managers (1:17:47).

> when code can be written by AI and super fast, our time started be spent on defining what to code

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:17:13](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4633s)

### Avec l'IA, il faut comprendre produit et métier pour être autonome

*Stefan Mai · conseil*

Ceux qui attendent qu'un autre leur dise quoi faire ou décide à leur place avancent beaucoup moins vite. Le schéma PM qui écrit les specs, ingénieurs qui exécutent un backlog est dépassé et plafonne la carrière. Il faut développer des intuitions sur le produit et le business.

> if you're bottlenecked on someone else telling you what to work on next or to make decisions, you're going to move so much more slowly than someone who can be more autonomous.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 21:34](https://www.youtube.com/watch?v=58mpmDJkFI8&t=1294s)

### S'attacher au résultat produit plutôt qu'au plaisir technique

*Stefan Mai · conseil*

Certains ingénieurs s'enlisent dans un problème parce qu'il est amusant ; comme manager, Stefan les en sortait (inutile d'optimiser les 10 dernières millisecondes). L'IA retire une partie du plaisir : il faut apprendre à aimer les résultats plus que les intrants. Ceux qui résistent à cette vague seront emportés.

> I think engineers need to really fall in love with the outputs as opposed to the inputs.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 22:41](https://www.youtube.com/watch?v=58mpmDJkFI8&t=1361s)

### Savoir quoi déléguer à l'IA distingue les ingénieurs efficaces

*Stefan Mai · opinion*

Avant, on apprenait en regardant un collègue utiliser un raccourci ; maintenant on le voit confier une analyse de données à l'IA avec de bons résultats. Les entreprises cherchent ce discernement, mais même les meilleurs ingénieurs évaluent mal s'il est présent chez un autre.

> that kind of learning and that kind of understanding about where you can delegate and where you can't is what distinguishes effective engineers

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 6:08](https://www.youtube.com/watch?v=58mpmDJkFI8&t=368s)

### Les frontières entre ingénieur, PM et designer s'estompent

*Stefan Mai · opinion*

Avec l'IA, un designer ou un PM peut construire sans dépendre d'un ingénieur. La concurrence entre fonctions augmente et le rôle d'ingénieur devient plus collaboratif, avec probablement une réorganisation des entreprises tech.

> if you've got two people, you know, one designer who can, you know, basically build and then an engineer who can only operate in

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 23:48](https://www.youtube.com/watch?v=58mpmDJkFI8&t=1428s)

### Les généralistes montent et les rôles se spécialisent autrement

*Aneesh Chopra · opinion*

Aneesh pense que le futur appartient en partie aux généralistes et voit la gestion de produit se dégrouper : des PM très techniques proches de la recherche dans les grands labos, d'autres qui pilotent de multiples agents de code. Il attend une nouvelle spécialisation plutôt qu'une guerre entre ingénieurs, produit et design.

> I think the unbundling and specialization is going to be how it shows up

Source : [The New Career Map for Software Engineers, 19:51](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1191s)

### Les frictions produit, design et ingénierie sont transitoires

*Aneesh Chopra · opinion*

Un ingénieur qui relit la 57e PR d'un PM ou un designer qui voit une interface bâclée s'agacent, mais c'est le passage des anciennes définitions des métiers aux nouvelles.

> it's the moment of transition as we go from the old definition of our professions to the new ones.

Source : [The New Career Map for Software Engineers, 20:25](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1225s)

### Avec les agents, les managers retourneront à la pratique

*Aneesh Chopra · opinion*

Une grande part du management consiste à allouer la ressource rare, les ingénieurs, avec beaucoup de conflits de priorités. Si on peut tout construire, ce travail perd de l'importance.

> the reason most managers will go back to being hands-on is because the work of allocating the scarce resource is a lot less important

Source : [The New Career Map for Software Engineers, 22:41](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1361s)

### Automatiser l'optimisation libère le PM pour inventer

*Aneesh Chopra · opinion*

Si les tests A/B et les améliorations fondées sur les données sont automatisés, le PM peut concevoir le futur et faire passer le produit d'un maximum local à un maximum global, rôle bien plus satisfaisant que celui qu'il avait.

> the PM is free to do the new thinking and the new sort of product designing

Source : [The New Career Map for Software Engineers, 25:56](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1556s)

### Le « PM IA » n'est pas le seul gagnant

*Kun Chen · opinion*

Un PM avec un vrai goût capable de produire un succès est rare. Ingénieurs et designers aussi sont plus puissants qu'avant ; ce qui compte est de choisir les bons problèmes et d'apporter jugement et goût (1:32:49).

> It's actually pretty rare to have a PM with great taste that can translate to something that's actually successful.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:32:15](https://www.youtube.com/watch?v=q3ca41YIZjc&t=5535s)

### Les compétences vont converger vers des profils généralistes

*Kun Chen · opinion*

L'IA relève le plancher dans les métiers voisins (go-to-market, design, produit) ; on apprend des autres métiers et on opère plus seul. Les généralistes polyvalents auront l'avantage, ce qui poussera les autres à les imiter.

> the talent stack will collapse and everyone's skills tend to become more uniform

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:34:32](https://www.youtube.com/watch?v=q3ca41YIZjc&t=5672s)

### La collaboration humaine restera, avec un seuil plus élevé

*Kun Chen · opinion*

Plusieurs personnes intelligentes dans la même direction battront toujours une seule, mais une personne seule avec un abonnement à environ 200 dollars peut aller bien plus loin sans lever de fonds (1:35:38).

> I think human collaboration will not go away, but it will raise the bar for when do you need that collaboration

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:35:06](https://www.youtube.com/watch?v=q3ca41YIZjc&t=5706s)

### L'IA devrait réduire le nombre de spécialistes et augmenter celui des généralistes

*Incertain · opinion*

La fragmentation des bibliothèques, frameworks et pratiques est devenue impossible à suivre ; selon l'un des deux intervenants, l'IA va la lisser et améliorer le logiciel, même si l'ergonomie des outils se cherche encore.

> It's going to increase the amount of generalists that we have.

Source : [Vibe Coding Is The Only Future - Steve Yegge, 46:49](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2809s)

### Le rôle du développeur montera dans la hiérarchie : senior, manager, directeur

*Kun Chen · opinion*

Quand l'IA est un junior, l'humain fait le senior ; quand elle est senior, il devient manager ; puis directeur, soucieux de lever les blocages et d'accélérer les agents (1:23:57), jusqu'à VP et CEO. Pour lui, il n'y aura pas toujours un humain dans la boucle entre code et production.

> when AI is a junior developer, the develop the human developer is playing a senior developer's role.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:23:25](https://www.youtube.com/watch?v=q3ca41YIZjc&t=5005s)

### Valider comme un manager : poser des questions au lieu de lire le code

*Kun Chen · méthode*

Un manager ne relit presque jamais le code : il demande quels tests ont été faits, de bout en bout, en dogfooding, avec de vrais retours et des tests de charge. C'est ainsi qu'on peut valider le travail des agents et apprendre à lâcher prise (1:25:06).

> What have you done for testing? Did we do end-to-end testing? Did we do some dog fooding?

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:24:33](https://www.youtube.com/watch?v=q3ca41YIZjc&t=5073s)

### Steve doute de la transition pour les systèmes existants

*Steve Huynh · opinion*

Avec des millions de lignes, des cas limites non documentés, des métriques, alarmes et journaux, il ne voit pas comment on passe de senior à manager puis directeur d'agents ; il l'imagine plutôt pour des projets neufs. Kun répond que ce sera progressif, d'abord dans des startups.

> I just don't know how we get from senior dev to engineering manager to director.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:25:40](https://www.youtube.com/watch?v=q3ca41YIZjc&t=5140s)

### Se demander si la revue de PR doit encore exister

*Kun Chen · opinion*

La revue servait de contrôle entre deux humains ; avec un code écrit par un agent, l'auteur est déjà un contrôle. Au lieu d'accélérer la revue, repenser la conformité et les règles pour aider l'auteur à fusionner en confiance (1:20:33).

> Are we optimizing something that should no longer exist?

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:20:00](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4800s)

### Parler moins d'astuces d'outils, plus de la nouvelle façon de travailler

*Kun Chen · opinion*

Les réseaux sociaux se focalisent sur des compétences et fichiers markdown de planification. Ces optimisations valent d'être étudiées mais ne devraient pas être le sujet principal ; il faut repenser la façon de travailler.

> I think we actually need to spend more time to figure out what is the new way of working.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:19:27](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4767s)

### Le métier changera fortement en 5 ans : plus d'outils et de prompting que de code pur

*Maddy Zhang · opinion*

Elle a été diplômée avant ChatGPT et constate déjà de gros changements. Elle pense que les ingénieurs auront toujours des emplois, mais que savoir utiliser les outils comptera davantage que le code pur. Elle n'aime pas pour autant qu'on ajoute de l'IA partout pour le mot à la mode.

> it's more about prompting and about knowing how to use tools rather than just pure coding.

Source : [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 39:09](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=2349s)

### Les agents de code révèlent qui construit vraiment

*Steve Huynh · opinion*

Avec les directions qui imposent l'IA, on voit mieux qui est un bâtisseur et qui se cache derrière la lenteur des organisations. Pour les passionnés c'est une renaissance, avec un effet machine à sous : on relance le prompt quand le résultat n'est pas le bon.

> it's highlighting who's actually a builder and who has is kind of like trying to hide

Source : [The New Career Map for Software Engineers, 15:57](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=957s)

### Les agents de code fonctionnent comme des récompenses aléatoires

*Aneesh Chopra · opinion*

Parfois le résultat est formidable, souvent l'amélioration est marginale, parfois c'est un désastre : ce calendrier de récompenses variables explique l'effet casino. Aneesh pense aussi que la plupart des gens sont des bâtisseurs qui n'aspiraient pas à être des cadres intermédiaires.

> A lot of times there's a marginal improvement and sometimes it's a disaster.

Source : [The New Career Map for Software Engineers, 17:05](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1025s)

### Les vrais « vibe coders » butent après le prototype

*Kun Chen · opinion*

Il appelle ainsi ceux qui ne comprennent pas ce qui est construit : ils peuvent faire un prototype ou un MVP, mais avec des milliers d'utilisateurs arrivent les problèmes de production, de sécurité et de commerce qu'ils ne savent pas traiter.

> once they have thousands of users they have real production, security, commerce problems

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:15:34](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4534s)

### Quand produire devient facile, l'avantage va à ceux qui ont du goût

*Steve Yegge · opinion*

Selon lui, Google manquait de goût (la plupart de ses bons produits étaient des acquisitions) alors qu'Amazon avait la vision de Bezos. Dans les années à venir, ceux qui sauront quoi construire prendront l'avance, la production devenant peu coûteuse.

> the world is going to flip to where the people with taste are the ones the ones who know what to do

Source : [Vibe Coding Is The Only Future - Steve Yegge, 12:37](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=757s)

### La limite avec les agents sera la capacité à les piloter

*Steve Huynh · opinion*

À propos d'une ingénieure à 2 000 PR en un mois, Steve se demande ce qui empêche d'en faire 20 000. Il pense que la contrainte ne sera ni le calcul ni les jetons mais la capacité à diriger les agents, avec peut-être plusieurs couches d'abstraction entre eux.

> I think the constraint is going to be around like being able to steer.

Source : [How To Build Your Chief Of Staff | Peter Yang, 41:13](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2473s)

### L'IA fait 80 à 95 % du travail ingrat, et le reste devient le nouveau 100 %

*Steve Huynh · opinion*

Steve pense que l'IA fait très bien la grande masse du travail et que les lois d'échelle ne suivent pas forcément la même trajectoire. Comme toujours en technologie, les derniers 5 à 20 % deviennent le nouveau travail entier.

> that 20% 15% 5% just turns into the old the new 100%.

Source : [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 24:26](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=1466s)

## Travailler avec des agents de code : pratiques, contexte et garde-fous

### Laisser l'IA faire le code répétitif et garder les parties importantes

*Steve Huynh · conseil*

Un invité attaché à tout écrire lui-même trouvait l'IA inintéressante. Steve en est surpris : on peut au moins lui faire générer le boilerplate et remplir soi-même les parties qui comptent ou qu'elle réussit mal.

> you can just fill in the parts that are important to you or that it's not good at.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 39:48](https://www.youtube.com/watch?v=BgE6yfblex0&t=2388s)

### Vibe coding contre prompt engineering : une conversation corrigée en continu

*Steve Yegge · méthode*

Le prompt engineering construit des prompts statiques durables intégrés à une application, avec des suites d'évaluation. Le vibe coding crée des prompts dynamiques sur le moment : on peut passer 15 à 45 minutes sur le premier d'un chantier, puis on converse et on corrige la trajectoire.

> vibe coding is all about dynamic in the- moment crafting prompts

Source : [Vibe Coding Is The Only Future - Steve Yegge, 26:33](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1593s)

### Donner à l'IA des prompts sans marge d'interprétation

*Casey Muratori · méthode*

Conseil tenu de Dimitri, qui travaille avec l'IA chaque jour : il faut lui donner des consignes qui ne laissent aucune latitude.

> you have to basically give it prompts where there's no wiggle room

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 18:39](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=1119s)

### Découper les tâches des agents en pas conceptuels aussi petits que possible

*Steve Yegge · méthode*

L'agent remplit sa fenêtre de contexte en essayant de bien faire la première tâche ; si on en donne trop, il panique ensuite et accumule les bidouilles. C'est un thème central de son livre Vibe Coding.

> you have to decompose tasks into the smallest possible conceptual move forward that you could have the thing make

Source : [Vibe Coding Is The Only Future - Steve Yegge, 19:20](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1160s)

### Des sous-agents pour protéger la fenêtre de contexte

*Steve Yegge · méthode*

Quand il faut par exemple examiner 45 fichiers de test, AMP lance un sous-agent avec son propre contexte, qui rapporte le résultat ; l'agent principal n'en consomme qu'environ 1 %. Premier pas vers des agents qui gèrent des agents.

> I'm going to spin up a sub agent and it's going to go do it all, report the results back to me

Source : [Vibe Coding Is The Only Future - Steve Yegge, 37:35](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2255s)

### Confier la lecture d'un gros document à un sous-agent économise le contexte

*Arjay McCandless · chiffre*

Arjay salue les optimisations récentes : un sous-agent lit un document pour rapporter une seule réponse, au lieu de charger tout le document dans le contexte principal.

> using a sub agent to read a document to get one answer is actually very smart

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 10:39](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=639s)

### Donner à l'agent tout ce dont il a besoin pour finir sa tâche

*Arjay McCandless · méthode*

Arjay donne délibérément accès à la base en lecture seule, aux logs de production, à des bacs à sable, à GitHub, à un simulateur et à un appareil physique pour les apps. Si une tâche échoue, se demander quel contexte il manquait et le corriger pour la suite.

> I'm quite deliberate with making sure that it has access to like 100% of what it could possibly need to complete a task.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:06:20](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3980s)

### Quand l'agent échoue, on a deux problèmes au lieu d'un

*Steve Huynh · opinion*

La tâche reste en plan, et il faut en plus comprendre pourquoi le modèle n'a pas fait ce qu'il devait, ce qui fait chuter la confiance. Arjay répond qu'il faut alors travailler le contexte : que lui manquait-il ?

> when it doesn't work, you actually have two problems.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:05:13](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3913s)

### Écrire dans CLAUDE.md des principes de raisonnement, en restant sobre

*Arjay McCandless · méthode*

Arjay le garde aussi court que possible. Il y met plutôt des orientations de haut niveau sur la façon d'affronter les problèmes, une sorte de constitution, que des règles « toujours faire ». Attention aux effets : « privilégie toujours la haute disponibilité au coût » produit des conceptions surdimensionnées.

> it's like an interesting way to think about the types of instructions you actually put in there can be quite

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:09:39](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=4179s)

### En équipe, empiler un CLAUDE.md personnel et un CLAUDE.md de dépôt

*Arjay McCandless · méthode*

Les fichiers s'héritent. Celui du projet contient des consignes propres au dépôt : quels tests unitaires mettre à jour quand on change tel endroit, où vivent les fonctions utilitaires et les constantes. L'agent peut le déduire du code, mais l'écrire ne coûte rien.

> You could have your parent cloud MD

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:10:48](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=4248s)

### Beaucoup de « skills » ajoutés aux agents freinent désormais les modèles récents

*Arjay McCandless · opinion*

Pour les anciens modèles, des skills aidaient à maintenir la qualité du code et la réutilisabilité. Arjay juge qu'aujourd'hui ils gonflent le contexte sans rien apporter : le modèle sait écrire du bon code et pose de lui-même les questions sur les décisions importantes (par exemple l'infrastructure as code). Il fait de plus en plus confiance au modèle et à son environnement par défaut.

> think a lot of skills now will hold back your models.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 14:31](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=871s)

### S'entraîner à prédire la prochaine action du modèle

*Arjay McCandless · méthode*

Mieux on anticipe ce que le modèle fera d'une instruction, mieux on s'en sert. Cela permet de savoir quand préciser (« cherche les bonnes pratiques dans la documentation AWS ») et quand dire simplement « fais-le » parce qu'on sait qu'il a la connaissance ou ira la chercher.

> the more you understand what it's going to do if you say this, the more effectively you can use it.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:02:58](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3778s)

### Reconstruire sa confiance à chaque nouveau modèle, outil ou agent

*Arjay McCandless · méthode*

La confiance ne se transfère pas : un modèle peut changer de comportement (appel d'outils, recherche web). On repart de zéro, on monte progressivement la difficulté des tâches, puis on automatise davantage. Même démarche pour tout nouvel outil : se demander s'il peut détruire une newsletter ou envoyer du spam à 20 000 personnes, comme on n'arme pas un débutant au stand de tir.

> trust is not something that I carry over between models.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 59:07](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3547s)

### Appliquer aux agents ce qu'apprend le management : accepter de perdre le contrôle

*Kun Chen · conseil*

Comme avec une équipe, on ne contrôle plus le code, qui peut paraître laid. Micromanager l'IA pour obtenir le code exactement comme on veut est une erreur : il faut plutôt écrire des principes qui guident tous les agents (34:59).

> one of the things I benefited from quite a bit from my management experience was to learn to lose control.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 33:51](https://www.youtube.com/watch?v=q3ca41YIZjc&t=2031s)

### Enchaîner architecture, déploiement, tests et CI/CD entièrement via l'agent

*Arjay McCandless · méthode*

Le plan de la session : créer et itérer les schémas d'architecture, puis faire écrire le CloudFormation via l'AWS CLI dans Claude Code, déployer une application serverless complète, la tester, mettre en place les tableaux de bord et la CI/CD dans GitHub.

> So we'll start by creating the architecture diagrams, iterating a little bit on exactly how we want everything to look.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 2:17](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=137s)

### Avant de déployer, faire produire et valider un schéma d'architecture

*Arjay McCandless · méthode*

Première étape avec un agent comme Claude Code : lui dire ce qu'on construit (ici un clone de Medium, Conduit, sur AWS) et lui demander un schéma brouillon dans un outil comme Lucidchart. On relit, puis on donne un long retour (au besoin à la voix) pour corriger les choix, par exemple API Gateway, Lambda et DynamoDB plutôt que ALB, Fargate et Postgres. Le code vient après.

> The first thing I like to do before deploying any system is trying to get a complete visualization of what the design should look like.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 3:22](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=202s)

### La première conception proposée par l'IA sert de base solide pour découvrir les composants

*Arjay McCandless · opinion*

Même imparfaite, elle donne un point de départ pour passer en revue des composants AWS qu'il fallait auparavant connaître d'avance. Stagiaire, Arjay ne savait pas concevoir une simple API CRUD.

> it gives you a really solid baseline for looking at all the components of an AWS system

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 4:28](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=268s)

### Donner à l'agent la taille d'équipe, la capacité de maintenance et le trafic attendu, sinon il sur-conçoit

*Arjay McCandless · conseil*

Sans main qui guide, le modèle propose une architecture démesurée (CloudFront, Elasticache, WAF, réplique de lecture, etc.). Indiquer au prompt initial la taille de l'équipe, sa capacité à maintenir et le nombre d'utilisateurs hebdomadaires attendus le calibre, surtout quand on connaît mal la stack.

> it can do if you don't have a guiding hand over it or you don't give it a rough estimate for how big your development team is

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 11:13](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=673s)

### Une à deux semaines de travail ramenées à quelques minutes

*Steve Huynh · chiffre*

Selon Steve, monter cette API serverless prenait avant l'IA une à deux semaines ; Arjay est d'accord pour une API de base avec endpoints et tables, et propose de le faire en cinq minutes.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 12:19](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=739s)

### Concentrer sa revue sur les décisions critiques prises en amont plutôt que sur chaque ligne de code

*Arjay McCandless · méthode*

Ce qui compte est le produit final. Arjay relit l'architecture, la façon de tester et de déployer, faute de quoi on se retrouve avec trois VPC et 100 services inutiles. Une fois dans le code, il en lit très peu, mais reste attentif quand quelque chose ne marche visiblement pas.

> I spend most of my time reviewing the most critical decisions

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 15:35](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=935s)

### Beaucoup de seniors et principals ne lisent plus le code avant la PR, mais testent toujours les fonctions à la main

*Arjay McCandless · opinion*

D'après ses échanges, surtout dans les startups, l'étape de lecture dans l'IDE disparaît : la relecture se fait dans la pull request sur GitHub. En revanche ils demandent à tout lancer en localhost pour tester manuellement avant la production.

> they're definitely not reading the code until it's in GitHub.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 19:26](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=1166s)

### Lire ou non le code généré dépend de la personnalité et du travail

*Demetri Spanos · opinion*

L'invité lit le code : en calcul mathématique ou internes d'IA, un signe moins ou un entier au lieu d'un flottant ne se voit pas dans les sorties. D'autres gens brillants génèrent et testent avec une suite de tests. Chez ses clients, c'est plus un choix personnel que de management.

> those are all things that are very subtle and you have to read the code to verify the correctness

Source : [Do Engineers Actually Need to Understand AI Code?, 4:58](https://www.youtube.com/watch?v=UqXg5l-8VZY&t=298s)

### Test du tableau blanc : savoir dessiner son système

*Steve Huynh · critère*

Question posée à l'invité, attribuée à Mitchell Hashimoto : comprendre assez son système pour le dessiner au tableau, avec le rôle et les interactions de chaque composant. L'invité juge cela très raisonnable.

> you should understand how your system works such that you could actually whiteboard the system out and talk about what each one of the components do

Source : [Do Engineers Actually Need to Understand AI Code?, 5:32](https://www.youtube.com/watch?v=UqXg5l-8VZY&t=332s)

### Avec l'IA, le volume de code n'impressionne plus et les règles de qualité se rediscutent

*Michael Novati ; Incertain · opinion*

Comme l'IA permet de produire énormément et vite, même les juniors sont désormais censés produire beaucoup, et les hypothèses sur la manière d'écrire du code sont remises en question. Avant, copier une classe et changer trois lignes ne passait jamais la revue ; si des pipelines d'IA maintiennent une bibliothèque que personne ne lit, dupliquer un peu de code (entorse à DRY) pour gagner en performance peut devenir acceptable. Il vaut mieux observer ce qui se passe réellement que s'en tenir aux analogies, comme celle d'une équipe de stagiaires à gérer.

> there's more flexibility with like code quality volume all that stuff like so we're kind of challenging a lot of assumptions about how code's written. (Michael Novati)

> volume of code is no longer impressive. (Incertain)

Sources : [How Engineers Break Into The Top 1% | Michael Novati, 15:32](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=932s) ; [Are the Days of Being a Code Machine Numbered?, 0:00](https://www.youtube.com/watch?v=ws2FLGKNqCc&t=0s)

### Le goulot se déplace du code vers la revue et l'observabilité

*Steve Huynh · opinion*

Steve observe que le code devient un problème résolu et que les contraintes sont désormais la revue de code, l'observabilité et la garantie que le produit sert bien les clients. Aneesh pense qu'il faudra de bien meilleurs systèmes et qu'il restera des goulots et des arbitrages.

> code is becoming more and more of a solved problem is code review, observability

Source : [The New Career Map for Software Engineers, 24:50](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1490s)

### Le test est le goulot d'étranglement à l'ère des LLM

*Carlos Arguelles · opinion*

La vitesse de génération de code a augmenté, pas celle des tests, surtout dans un graphe de milliers de services. Les LLM doivent pouvoir itérer dans la boucle interne, pas après déploiement sur des environnements de test.

> LLMs need to iterate on it quickly in their inner loop, not the outer loop.

Source : [Why The Best Reinvent Themselves Every 2 Years | Carlos Arguelles, 41:19](https://www.youtube.com/watch?v=_ToZs0OVAUs&t=2479s)

### Seniors noyés sous le code IA : automatiser ce qu'ils vérifient

*Kun Chen · méthode*

Relire tout à la main est une bataille perdue d'avance. Noter ce qui compte vraiment en revue et les problèmes que l'IA détecte mal, puis en faire une compétence ou un agent qui le fait à sa place. Il n'y a pas encore de méthode éprouvée à grande échelle (1:22:15).

> if those senior engineers put themselves as the reviewer of all the AI slop, they will lose that battle, 100%.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:21:41](https://www.youtube.com/watch?v=q3ca41YIZjc&t=4901s)

### Utiliser l'IA comme accélérateur de son expertise et se méfier hors de son domaine

*Chris Brown · conseil*

Chris utilise les outils pour accélérer l'expérience qu'il a déjà. Il devient prudent quand l'outil fait pour lui une chose qu'il ne maîtrise pas, car il ne peut plus juger de la qualité. Avec un peu d'expérience on peut encore juger, mais une simple demande peut produire 25 000 lignes que personne ne relira.

> I am wary when the tool suddenly goes off and does a thing for me that I that I don't have expertise in.

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 24:11](https://www.youtube.com/watch?v=frqiUkjxAOE&t=1451s)

### Ne pas accepter du code de l'IA qu'on ne comprend pas

*Anjali Viramgama · conseil*

Sans comprendre, on ne peut pas corriger les bugs. Elle a accepté une ligne astucieuse à base de regex qui l'a ensuite piégée ; l'IA tourne parfois en rond en réintroduisant le bug précédent.

Source : [The Future For Engineers Is Not What You Think | Anjali Viramgama, 27:04](https://www.youtube.com/watch?v=p5-ldzaAa5E&t=1624s)

### Il faut savoir faire à la main pour valider ce que produit l'IA

*Sundas Khalid · conseil*

L'AutoML existe depuis des années et écrit le code tout seul, mais seul quelqu'un qui sait construire un modèle peut juger si la sortie est correcte. Avec l'IA agentique c'est pareil : si le résultat n'a pas de sens, il faut revenir en arrière et corriger. Elle a elle-même fait construire par Claude un modèle de prévision des ventes avec tableau de bord.

> Somebody who has done it by hand and knows how to do it by hand can only figure out uh if this is the correct output

Source : [High School Dropout to Google Principal: Sundas Khalid Makes More from Content Than Her Tech Salary, 28:52](https://www.youtube.com/watch?v=XvtuW0UN4aA&t=1732s)

### Prédiction : un code touché par des humains sera un jour vu comme de moindre qualité

*Philip Su · opinion*

Comme avec la conduite automatisée, on pourrait basculer vers des services garantissant qu'aucun humain incompétent n'a touché au code, au point de cacher les interventions humaines. C'est une prédiction assumée et discutée, pas un état présent : Steve objecte que pour une infrastructure critique comme S3 on ne voudrait pas de code non relu.

> I think we're going to tip to a point where like you will hide the fact that you have humans that intervene in your code.

Source : [The Career Bet Every Engineer Must Make, 23:52](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1432s)

### Façon de travailler début 2026 : très peu de code écrit à la main

*Philip Su · exemple*

Philip dit avoir écrit très peu de lignes depuis six mois et, depuis deux mois (Opus 4.5, Claude Code récent, Codex 5.2), faire bien plus confiance à l'IA pour l'analyse et le code. Avec deux bots de revue sur GitHub, il relit moins attentivement, sans aller jusqu'à tout valider les yeux fermés.

> say in the last 6 months I have written very few lines of code, right?

Source : [The Career Bet Every Engineer Must Make, 21:05](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1265s)

### Ne pas laisser un agent fusionner sans revue

*Steve Huynh · opinion*

Des pull requests trop grosses sont incompréhensibles ; pour un travail à conséquences réelles, on n'en est pas à laisser un agent pousser du code sans relecture. Chez Steve, tout le monde, lui compris, faisait relire ses changements.

> not at a point where we should allow agents to check code in without review.

Source : [Can Devin Actually Do Senior-Engineer-Level Work?, 8:16](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=496s)

### Lire chaque mot des résumés de l'agent : il exagère son impact et passe vite sur ses dégâts

*Steve Yegge · conseil*

L'agent ne ment généralement pas sur ce qu'il a fait, mais il grossit l'effet et peut annoncer en passant qu'il a supprimé votre base de données. Il faut lire vite et entièrement pour repérer le problème.

> you have to really read every word that it says, especially in the summaries, so that you can spot when it's done something bad.

Source : [Vibe Coding Is The Only Future - Steve Yegge, 41:53](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2513s)

### Quatre jours perdus faute d'avoir surveillé l'approche d'un agent

*Steve Yegge · anecdote*

Son agent détectait la fin des tâches avec des bidouilles de texte au lieu de le demander à Claude. Après discussion sur l'approche, l'agent a proposé un plan meilleur ; Yegge s'en veut de ne pas avoir regardé plus tôt.

> I'm mad that I let it go for 4 days in the wrong direction.

Source : [Vibe Coding Is The Only Future - Steve Yegge, 43:00](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2580s)

### Garder le mode avec demandes d'autorisation sur un projet sérieux

*Arjay McCandless · conseil*

Le mode « auto » de Claude Code classe les actions un peu risquées et demande la permission, alors que le mode sans permissions fait tout (y compris un rm -rf) ; beaucoup l'activent pour laisser tourner 30 heures. Arjay les juge presque aussi efficaces, et plus loin recommande de voir où l'outil s'arrête quand le projet est sérieux, par exemple pour une migration de base.

> you could think of it running a Jev under the hood to classify anything that's, you know, a little bit risky

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 23:54](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=1434s)

### Après un déploiement par agent, faire un contrôle de cohérence dans la console et dans l'application

*Arjay McCandless · méthode*

Arjay vérifie dans AWS (CloudFormation, API Gateway) que les ressources créées correspondent à ce qu'il attendait, puis essaie l'application publiée. On peut s'en passer si on fait très confiance, mais c'est un garde-fou peu coûteux.

> it's nice just to get a sanity check of

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 31:01](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=1861s)

### Premier échec de la session : une instance non éligible à l'offre gratuite

*Arjay McCandless · exemple*

L'agent a choisi T4g Nano, non éligible au free tier, puis est passé à Micro après l'échec du déploiement. Steve juge que c'était le bon choix vu le contexte donné (« le moins cher »), sans mention du free tier, comme il l'accepterait d'un SDE 1.

> it could have known that that wasn't free tier eligible.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:08:34](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=4114s)

### Un agent qui freine les erreurs de sécurité

*Steve Huynh · exemple*

Quand Steve a collé des clés privées dans le chat, Devin l'a arrêté, fait mettre en place une gestion des secrets et invalider les clés. Il a aussi proposé de protéger le site par mot de passe tant qu'il n'était pas prêt.

Source : [Can Devin Actually Do Senior-Engineer-Level Work?, 3:53](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=233s)

### Un agent autonome est un coéquipier, pas un outil

*Steve Huynh · opinion*

Un outil exige qu'on sache quand l'utiliser et ne se saisit pas seul. Un coéquipier reçoit un ticket et revient avec une pull request, sans surveillance. Dans une vidéo sponsorisée par Cognition, Steve juge Devin meilleur que le senior moyen sur ces tâches, mais pas capable d'être le plus senior de l'équipe.

> A teammate is assigned to an issue and comes back with a PR that solves the problem.

Source : [Can Devin Actually Do Senior-Engineer-Level Work?, 8:16](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=496s)

### Gérer plusieurs agents pose des problèmes d'équipe, sans les problèmes humains

*Invité (nom inconnu) ; Steve Yegge · conseil, méthode*

Même si l'on peut redonner 500 fois la même tâche à un agent, des périmètres qui se chevauchent les font se marcher dessus : merges, dépendances et séquencement (faire attendre un agent qu'un autre ait fini). Ces compétences de coordination, qu'on peut apprendre dès le lycée, diffèrent de la programmation mono-fil habituelle.

> If you're organized that way, your AI your AI agents will step on each other, too. (Invité (nom inconnu))

> if you're organized that way, your AI your AI agents will step on each other, too. (Steve Yegge)

Sources : [Leading AI Agents Is Like Leading a Team, 0:45](https://www.youtube.com/watch?v=0Oc-GQ6pXYM&t=45s) ; [Vibe Coding Is The Only Future - Steve Yegge, 33:42](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2022s)

### Ouvrir plusieurs terminaux sur un même projet a-t-il un sens ?

*Steve Huynh · question*

Arjay répond que certains le font avec des git worktrees, mais qu'il est plutôt d'accord que non : la charge mentale de nombreux terminaux est énorme. La parallélisation vaut entre projets différents.

> it doesn't necessarily make a ton of sense to have multiple terminals open for the same project.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 26:36](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=1596s)

### Une seule tâche par agent, et des agents chefs au-delà

*Peter Yang · méthode*

Peter a moins de dix agents, chacun avec un seul travail. Pour en gérer beaucoup plus, on parle à un agent chef de cabinet ou chef d'ingénierie qui dirige les agents en dessous, comme le font certains qui en ont plus de cent.

> for me each bot has like one job like community management, YouTube research and so on.

Source : [How To Build Your Chief Of Staff | Peter Yang, 40:40](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2440s)

### Doser la confiance selon la tâche quand plusieurs agents travaillent

*Steve Huynh · méthode*

Il lance plusieurs agents en parallèle : approbation automatique pour les tâches peu risquées (données de test), relecture des diffs avant validation pour les changements de l'interface (nouveau style de graphique), puis documentation en parallèle.

> For this one, I want to look at the diffs as they come in and then approve them.

Source : [My Team Of Agents Shipped in Hours - *INSANE* (Warp), 7:13](https://www.youtube.com/watch?v=xbvE_aoZ508&t=433s)

### Plusieurs agents simultanés ressemblent à une petite équipe à orchestrer

*Steve Huynh · opinion*

Trois agents à la fois (interface, analyse de données, cas limites) : ils encombrent un peu un petit projet, mais à grande échelle on pourrait paralléliser fonctionnalités, refactorisations et tests et orchestrer le tout. La vidéo est sponsorisée par l'outil Warp.

> running multiple agents simultaneously was like having a small dev team at my disposal.

Source : [My Team Of Agents Shipped in Hours - *INSANE* (Warp), 13:57](https://www.youtube.com/watch?v=xbvE_aoZ508&t=837s)

### Ne pariez pas l'avenir de l'équipe sur un workflow IA présumé stable

*Demetri Spanos · conseil*

Les orchestrateurs sont passés en six mois à des versions avec boucles puis essaims, et une autre rupture est probable dans six mois. Investissez des ressources à court terme pour explorer ces outils, mais ne croyez pas avoir trouvé la méthode définitive.

> I would not bet my team's future on that even though I would invest my team's resources in the short term to explore that.

Source : [What Senior Engineers Are Actually Doing About AI, 1:11:44](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=4304s)

### Un agent en triage résout environ 30 % des tickets

*Tuomas Artman · chiffre*

Chaque ticket entrant peut être analysé par un agent qui l'étiquette, l'assigne et tente une correction. Il estime la réussite à 30 %, peut-être 50 à 60 % avec les modèles récents, sans l'avoir vérifié. Même en échec, l'agent pointe les fichiers et décrit la cause probable.

> the success rate is maybe at the 30%.

Source : [Why Promotions Can Quietly Kill Great Engineers, 34:50](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2090s)

### Coût d'un test de charge chiffré à l'avance par l'agent

*Arjay McCandless · chiffre*

Instance T4g Nano à environ 0,004 dollar de l'heure, à détruire après usage ; le trafic coûte plus que la machine, mais 10 minutes à 20 requêtes par seconde ne représentent que quelques centimes. L'agent donne aussi l'estimation des coûts serverless.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:01:53](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3713s)

### Des agents en ligne de commande, sans IDE

*Steve Yegge · opinion*

Il juge qu'utiliser Cursor comme IDE, c'est employer la technologie de l'année précédente, et recommande des agents en terminal (Claude Code, AMP de Sourcegraph, Codex). Avis de mi-2025, avec un intérêt : AMP est le produit de son entreprise.

> everyone's coming out with like real agents

Source : [Vibe Coding Is The Only Future - Steve Yegge, 28:46](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=1726s)

### Les IDE deviennent des outils d'orchestration et de revue

*Invité (nom inconnu) · opinion*

Les applications en terminal gagnent en interface et en configuration et finiront par en sortir : un IDE centré sur le dialogue avec l'agent et la revue de son travail, pas sur la création de code, avec des fonctions de code en repli.

> it's an IDE, but it's around orchestration and review, not around code creation.

Source : [IDEs Are Not Dead - They're Evolving, 0:00](https://www.youtube.com/watch?v=bnKMWqTfsMs&t=0s)

### Ne pas se lier à un IDE ou à un modèle

*Invité (nom inconnu) · conseil*

Se lier à un IDE ou à un modèle particulier peut devenir un boulet : des choix qui paraissent bons peuvent être renversés six mois plus tard.

> If you tie yourself to a particular uh model, you got to be real careful which model you tie yourself to.

Source : [IDEs Are Not Dead - They're Evolving, 0:41](https://www.youtube.com/watch?v=bnKMWqTfsMs&t=41s)

### AMP rend les conversations avec l'agent visibles à l'équipe

*Steve Yegge · anecdote*

Fils publics et classements (tokens consommés, conversations les plus longues) permettent de voir ce que font les collègues, comme un Strava du code ; effet inattendu et ludique selon Yegge, qui travaille sur ce produit.

> it's like the straa of coding if that makes any sense.

Source : [Vibe Coding Is The Only Future - Steve Yegge, 37:02](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2222s)

### Mettre ses agents dans le cloud pour coder depuis n'importe où

*Steve Yegge · conseil*

Il veut ses environnements, dépôts et agents sur des VM dédiées ou jetables afin de travailler depuis son téléphone dans le bus.

> I need my agent work streams to move up into the cloud on dedicated VMs or throwaway VMs

Source : [Vibe Coding Is The Only Future - Steve Yegge, 40:48](https://www.youtube.com/watch?v=MFsYKQdcdz0&t=2448s)

### L'IA a doublé son nombre de commits parce que la frappe était son goulot d'étranglement

*Michael Novati · anecdote*

Il avait toute la base de code en tête et savait quoi faire avant de regarder ; écrire était le plus lent. Depuis les modèles type GPT-4, il décrit en mots et l'IA génère le code, et son graphe de commits a fait un saut en marche d'escalier. Ses prompts sont devenus des suites de mots très courtes, à peine lisibles.

> AI actually lets me do that because I'm able to now explain in words.

Source : [How Engineers Break Into The Top 1% | Michael Novati, 17:47](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=1067s)

### Traiter le LLM comme une « calculatrice de texte » avec des questions étroites

*Demetri Spanos · méthode*

Plutôt que de donner toutes les données à l'IA, lui poser sur chaque enregistrement des questions très précises : quel est le nom, demande-t-on un remboursement, est-on dans la garantie, y a-t-il un numéro de rappel. Exiger un JSON avec score de confiance ou « indéterminé », puis croiser avec un document de politique et traiter le reste en code déterministe. Utile dans les secteurs traditionnels (mines, bois, textile), où cette idée est encore peu connue.

> have the LLM just ask it a one very narrow question.

Source : [What Senior Engineers Are Actually Doing About AI, 1:16:50](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=4610s)

### Des tests et alertes générés à l'infini ne valent que si on peut les gérer

*Arjay McCandless · exemple*

Le fondateur de Nano Claw avait un agent qui testait chaque PR dans un navigateur et en ligne de commande, commentait les problèmes, qu'un autre agent corrigeait, puis on recommençait. Il l'a désactivé à cause du bruit. Arjay en retient que pouvoir générer des tests et alarmes sans limite ne signifie pas qu'il faille le faire.

> infinite tests and we can have infinite alarms on everything. But do we want to?

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 41:59](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2519s)

### Un redimensionnement de base annonçant 5 minutes de coupure après le clic

*Arjay McCandless · anecdote*

Sur Supabase, à 80 % de CPU, Arjay a cliqué sur redimensionner et n'a appris qu'ensuite qu'il y aurait 5 minutes d'indisponibilité (il n'y en a finalement pas eu). L'avertissement aurait dû venir avant ; il apprécie que les IA empêchent désormais de se tirer une balle dans le pied.

> you really should have said that upfront.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 43:02](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2582s)

### Les agents rendent faisables les migrations d'API chez 150 clients

*Arjay McCandless · exemple*

Arjay possédait chez Amazon un microservice à l'API mal conçue avec environ 150 clients actifs : une V2 incompatible n'aurait d'intérêt que si tous migraient. La solution identifiée était d'ouvrir la PR de migration chez chacun, mais personne ne voulait en écrire 150. Un agent peut désormais le faire, à condition d'avoir une très bonne CI/CD.

> if we opened a PR on every single person's repo doing the migration for them, it would probably work.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 38:41](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2321s)

### La dette technique pèsera moins, car les futurs modèles pourront la nettoyer

*Arjay McCandless · opinion*

Arjay pense que la dette prise aujourd'hui devient presque un investissement, puisque des modèles meilleurs la résorberont. C'est son pari, fondé sur l'hypothèse que les modèles continuent de progresser.

> as the models get better any tech debt you take on now is almost like tech investment

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 37:34](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=2254s)

### L'IA pourrait un jour nettoyer la dette technique par réécriture

*Demetri Spanos · opinion*

Réécrire un logiciel en retirant les rustines héritées, avec l'historique Git, est concevable et pas forcément plus dur qu'un portage vers Rust. Il précise qu'on en est très loin.

Source : [How Engineers Become Invaluable (AI Can't Do This), 57:18](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=3438s)

### Choisir son langage par habitude n'est plus forcément le bon choix

*Arjay McCandless · opinion*

Arjay prend Java, Python ou TypeScript parce que ce sont ses langages, alors que, lisant moins le code, Rust serait peut-être meilleur. Les modèles penchent vers TypeScript par préférences humaines et pourraient un jour viser seulement la performance.

> now I'm not reading that much of the code. Maybe I should have written it in Rust

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:13:04](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=4384s)

### Pourquoi l'IA ne choisit-elle jamais Java ?

*Steve Huynh · question*

Steve se demande si c'est parce que peu de Java d'entreprise est public sur GitHub, et donc si le modèle choisit le bon outil ou seulement ce qu'il connaît. Sur ses 18 ans chez Amazon, 17 étaient en Java. Arjay pense qu'entraîné sur du code d'entreprise il choisirait Java à chaque fois, et que les gens suivront de plus en plus la stack par défaut du modèle.

> Is it because that people typically don't check a bunch of Java in into GitHub and that most Java is like behind the doors of you know like corporate?

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:13:39](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=4419s)

### Les exploits de génération massive restent expérimentaux

*Arjay McCandless · opinion*

Des milliers de PR par mois ou une réécriture TypeScript vers Rust montrent les limites possibles et ont de la valeur, mais le développeur moyen ne travaillera pas ainsi. Le code de production, stable et hautement disponible, reste un autre territoire.

> there's always going to be people doing crazy stuff because you can and they should.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:30:04](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=5404s)

### Le code paraît résolu ; les laboratoires devraient traiter disponibilité et observabilité

*Steve Huynh · opinion*

Steve souhaite qu'ils mettent autant d'effort sur l'observabilité, la disponibilité et la résilience que sur la génération de code. L'attention s'est déplacée vers la QA, alors que les gens la détestent.

> I would love the labs to put a focus on observability, availability, resilience as much as they did on code generation.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:32:16](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=5536s)

### Que vaut son savoir d'ingénieur sur ce projet ? Presque rien jusqu'ici

*Steve Huynh · question*

Pour un blog personnel, Steve estime n'avoir rien apporté d'autre que de faire simplifier le schéma d'architecture ; le reste, l'agent l'a fait correctement. Un « vibe coder » aurait obtenu une vingtaine de services AWS sur-conçus.

> I don't think I've guided it any way other than to have it step back from the

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 54:07](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=3247s)

### Steve pense ne peut-être plus jamais avoir besoin d'écrire du code

*Steve Huynh · opinion*

Les agents ont tant progressé qu'il n'y a selon lui plus de raison utilitaire pour lui de taper une ligne ; il ne le ferait que par envie.

> I may never write another line of code again in my life unless I really want to.

Source : [How Engineers Become Invaluable (AI Can't Do This), 59:27](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=3567s)

## Agents personnels, contenu et usages de l'IA au-delà du code

### Déléguer à l'IA le travail de fond pour garder son temps pour la réflexion

*Peter Yang · conseil*

Pour une petite activité, Peter Yang propose de confier à l'IA un maximum du travail répétitif. L'humain se concentre sur la réflexion et traite l'IA comme un partenaire pour produire davantage.

> how to get AI to handle as much of the busy work as possible so that you can focus on like the thinking and kind of like partner with it to get more

Source : [How To Build Your Chief Of Staff | Peter Yang, 1:03](https://www.youtube.com/watch?v=OE4lIN235EQ&t=63s)

### Commencer par deux agents : un chef de cabinet et un conseiller long terme

*Peter Yang · méthode*

Peter juge deux usages universels. Un « chief of staff » qui lit courriels et agenda environ deux fois par jour et dit sur quoi agir. Un conseiller de long terme qu'on consulte pour les décisions de vie ou d'affaires. Il recommande de mettre ces deux-là en place avant d'aller plus loin.

> two universal things I found very helpful are just like a Cheerful Staff that looks at your emails and calendar like, you know, maybe twice a day

Source : [How To Build Your Chief Of Staff | Peter Yang, 1:36](https://www.youtube.com/watch?v=OE4lIN235EQ&t=96s)

### Auditer 30 jours de courriels avec un prompt précis

*Peter Yang · méthode*

Le prompt proposé demande de revoir 30 jours d'activité, de sortir les courriels et suivis les plus importants avec, pour chacun, pourquoi il compte, quand répondre et le lien du fil. Il demande aussi la liste des abonnements et courriels récurrents à annuler.

> For each explain why it matters, when I should respond and link to the thread.

Source : [How To Build Your Chief Of Staff | Peter Yang, 3:44](https://www.youtube.com/watch?v=OE4lIN235EQ&t=224s)

### Un agent par fonction, comme une équipe

*Peter Yang · exemple*

Ancien chef de produit sans équipe, Peter traite ses agents comme la sienne : un pour les courriels, un autre pour sa communauté Slack, et il leur parle comme à des collègues.

> I have like a Grok Bot that checks emails, another one that manages my Slack community.

Source : [How To Build Your Chief Of Staff | Peter Yang, 4:50](https://www.youtube.com/watch?v=OE4lIN235EQ&t=290s)

### Connecter sa messagerie à un agent suppose de lui faire confiance

*Peter Yang · conseil*

L'agent tourne sur une machine distante qui obtient accès aux courriels, ce que Peter juge un peu inquiétant. Il suppose que l'éditeur, qui vise les entreprises, prend les précautions nécessaires, sans le vérifier.

> that machine has access to your email, which is a little bit scary in some ways.

Source : [How To Build Your Chief Of Staff | Peter Yang, 4:50](https://www.youtube.com/watch?v=OE4lIN235EQ&t=290s)

### Construire la confiance avec l'agent avant de le laisser agir seul

*Peter Yang · conseil*

L'agent commence par regarder boîte, agenda et communauté et ne livre qu'une liste d'actions priorisées. Au fil du temps, la confiance établie, on le laisse exécuter certaines choses seul. Il faut aussi le rendre proactif en planifiant ses exécutions.

> over time you can build trust with it and have it action on things by itself.

Source : [How To Build Your Chief Of Staff | Peter Yang, 10:16](https://www.youtube.com/watch?v=OE4lIN235EQ&t=616s)

### Corriger un brouillon de l'IA coûte moins cher que partir de zéro

*Peter Yang · conseil*

L'agent demande validation avant d'envoyer quoi que ce soit. L'intérêt reste réel parce qu'éditer un courriel déjà rédigé est plus facile que l'écrire.

> it's easier to edit the email that I drafted than to draft one from scratch

Source : [How To Build Your Chief Of Staff | Peter Yang, 10:48](https://www.youtube.com/watch?v=OE4lIN235EQ&t=648s)

### Faire mémoriser à l'agent ce qu'il a déjà analysé

*Peter Yang · méthode*

Pour une routine quotidienne, on évite de rescanner 30 jours à chaque fois : on demande à l'agent de tenir un registre des courriels déjà traités. On peut aussi lui demander directement comment rendre la routine plus efficace.

> can you keep a record of your previous scan so that we don't have to rescan everything each time.

Source : [How To Build Your Chief Of Staff | Peter Yang, 11:20](https://www.youtube.com/watch?v=OE4lIN235EQ&t=680s)

### Donner des responsabilités à un agent comme à un employé

*Peter Yang · méthode*

Son agent de communauté surveille un Slack payant et liste chaque jour les demandes, comme les remboursements ; il en est à traiter seul 80 % des cas. La méthode : d'abord validation à chaque fois, avec correction, puis délégation croissante à mesure que la confiance se gagne.

> Just like an employee it has to build trust with you over time.

Source : [How To Build Your Chief Of Staff | Peter Yang, 34:08](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2048s)

### Un agent qui rédige mais ne publie jamais seul

*Incertain · exemple*

L'agent créé pour X a une seule mission : dire quoi publier à partir des meilleurs messages de l'utilisateur, des comptes similaires et des tendances. Il ne fait que des brouillons et ne publie, ne répond ni n'envoie de message privé.

> It only drafts and never posts, replies, or DMs anything.

Source : [How To Build Your Chief Of Staff | Peter Yang, 39:02](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2342s)

### Demander à l'IA un trait sur soi qu'on n'a pas vu

*Peter Yang · méthode*

Une fois l'agent conseiller connecté à ses notes et sources, on lui demande de revoir toutes les conversations, les sources et sa mémoire, puis de dire quelque chose de particulier sur soi qu'on n'a probablement pas remarqué. La réponse n'a pas à être positive ni gentille, seulement sincère.

Source : [How To Build Your Chief Of Staff | Peter Yang, 14:34](https://www.youtube.com/watch?v=OE4lIN235EQ&t=874s)

### Un conseil d'agents contradictoires pour les grandes décisions

*Peter Yang · méthode*

Pour quitter son emploi ou ouvrir une activité, le conseiller convoque trois agents : le client visé (cela l'intéresse-t-il ?), un sceptique qui éprouve les hypothèses et contradictions, et un opérateur qui règle l'exécution tactique. Donner des personas distinctes à chaque agent rend le débat plus utile.

> someone who's stress testing your assumptions and contradictions

Source : [How To Build Your Chief Of Staff | Peter Yang, 24:49](https://www.youtube.com/watch?v=OE4lIN235EQ&t=1489s)

### Créer des conseillers à partir des écrits publics de personnalités

*Peter Yang · méthode*

On peut demander à un agent générateur de fabriquer des conseillers « Bezos » ou « Hormozi » qui étudient leurs écrits, vidéos, principes et façon de parler, puis les inviter dans le même fil que ses agents pour mettre une décision à l'épreuve. Peter pense qu'on s'en approche assez.

> do some research on how Jeff likes to talk and his principles

Source : [How To Build Your Chief Of Staff | Peter Yang, 30:15](https://www.youtube.com/watch?v=OE4lIN235EQ&t=1815s)

### Croiser popularité d'un sujet et offre existante pour choisir ses contenus

*Peter Yang · exemple*

Son tableau de bord combine les données X et YouTube sur deux axes : combien de vidéos existent sur un sujet et combien il fait parler sur X. Il vise les vides, par exemple un nouveau modèle très discuté mais peu couvert, et se fait envoyer chaque lundi titres, miniatures et scripts suggérés.

> I think for every kind of like schedule task or dash dashboard I use Grok bot exclusively.

Source : [How To Build Your Chief Of Staff | Peter Yang, 37:56](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2276s)

### Des agents IA pour trouver des sujets et décliner le contenu

*Steve Huynh · exemple*

Chaque lundi, un agent Notion lit la base de sa newsletter, repère ce qui marche et propose 10 sujets avec un angle. Un autre transforme chaque newsletter en brouillons adaptés à LinkedIn, X et sa communauté. Il part ainsi de l'abondance plutôt que d'une page blanche.

> I started my week with abundance instead of an empty page.

Source : [I Left Amazon and Built a $1M Business — Using Notion, 5:33](https://www.youtube.com/watch?v=Rm3noBbrSSc&t=333s)

### Séparer les documents importants des fichiers jetables produits par l'IA

*Peter Yang · méthode*

Les documents qu'il veut lire et maintenir vont dans Google Docs, partageables avec ses proches. Le reste de ce que génère l'IA va dans de simples fichiers markdown.

> I use good old Google Docs for like important documents that I actually care about and want to read.

Source : [How To Build Your Chief Of Staff | Peter Yang, 21:34](https://www.youtube.com/watch?v=OE4lIN235EQ&t=1294s)

### Tous les grands modèles suffisent : bâtir son système de prompts et de contexte

*Peter Yang ; Peter Yang (nom déduit) · conseil*

Pour avancer son travail, tous les grands modèles (Grok, Claude, ChatGPT, Gemini) sont assez bons : on peut rester sur un seul outil sans avoir toujours la dernière version. Le meilleur modèle change d'une semaine à l'autre et passer sans cesse de l'un à l'autre coûte du temps. En construisant ses compétences (skills), prompts et documents de contexte (même dans Google Docs), on les emporte vers n'importe quel outil sans repartir de zéro.

> if you build your own system of skills and prompts, you know, even like Google Docs for context and memory

> you don't have to use the state of the art all the time if you're just trying to get work work done.

Sources : [How To Build Your Chief Of Staff | Peter Yang, 46:04](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2764s) ; [Stop Chasing The Newest AI Models (Do This Instead), 0:34](https://www.youtube.com/watch?v=UEsdgVOT76k&t=34s)

### Juger un nouveau modèle à son écriture et à sa fermeté quand on le contredit

*Peter Yang (nom déduit) ; Peter Yang · méthode*

Ignorer les démos 3D spectaculaires faites pour les clics. Peter Yang teste deux choses : la qualité d'écriture et la capacité à tenir une position (complaisance). À chaque nouveau modèle, il lance son skill de conseiller, débat avec lui, conteste le plan et observe à quel point il reste cohérent. Beaucoup cèdent au moindre désaccord (« vous avez tout à fait raison, j'avais tort »), ce qui ruine la confiance.

> What actually matters the other day as we just seen is like there's like two things that really matter to me.

> I see how principled it is in making the decisions.

> each time a new model comes out I run my advisor scale and like I kind of go back and forth with with it and I see how principled it is in making decisions.

Sources : [2 Tests To Evaluate How Good New AI Models Are, 0:00](https://www.youtube.com/watch?v=2-U_3Dhci8g&t=0s) ; [2 Tests To Evaluate How Good New AI Models Are, 0:32](https://www.youtube.com/watch?v=2-U_3Dhci8g&t=32s) ; [How To Build Your Chief Of Staff | Peter Yang, 49:48](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2988s)

### Les outils très personnalisables restent pour une minorité

*Peter Yang · opinion*

Des outils comme Open Claw ou Hermes sont les plus flexibles et potentiellement les plus puissants. Peter estime pourtant que 99 % des gens utiliseront ce qui marche dès la sortie de la boîte.

> 99% of people are going to use the stuff that comes out of the box here.

Source : [How To Build Your Chief Of Staff | Peter Yang, 44:26](https://www.youtube.com/watch?v=OE4lIN235EQ&t=2666s)

### Se servir de l'IA pour structurer ses idées dictées en vrac et affirmer le ton de ses e-mails

*Maddy Zhang · méthode*

Elle déverse ses idées dans un projet Claude ou ChatGPT, qui les structure (utile pour ses vidéos) ; Steve fait de même à la voix. Cursor et Claude Code accélèrent ses petits projets. Comme on lui dit qu'elle s'excuse trop par e-mail, elle demande à un agent de rendre le texte plus assertif. Les modèles restent très complaisants.

Source : [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 45:13](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=2713s)

### Utiliser l'IA pour ce qu'on fait mal, afin d'amplifier sa voix

*Steve Huynh · conseil*

Il est mauvais sur Twitter : il demande à l'IA un fil à partir du script d'une vidéo, obtient un bon point de départ, retouche quelques tweets et publie.

> you should also use AI to do things that you aren't good at to amplify your voice

Source : [My Simple Productivity System With Notion A.I. (FREE TEMPLATES), 6:15](https://www.youtube.com/watch?v=hmxrOkhUWZ4&t=375s)

### Assainir avec une IA interne avant de sortir ses notes

*Steve Huynh · méthode*

Ne pas violer les règles de l'entreprise sur les LLM externes. Si un LLM interne est approuvé, lui faire résumer son travail en retirant noms de projets, de code, de clients et détails propriétaires, puis utiliser cette version comme entrée du brag book personnel.

> Ask it to summarize all of your work, but strip out any of the project names, code names, customer names, and proprietary details.

Source : [How To Actually Use AI To Grow Your Career, 2:13](https://www.youtube.com/watch?v=cvhgWgHVJ58&t=133s)

### Faire extraire ses réalisations des notes de réunion par un agent

*Steve Huynh · méthode*

Avec Notion (vidéo sponsorisée), il demande à l'agent d'analyser un an de notes, d'exclure le coaching, de repérer ce qu'il a livré ou atteint, et de créer une base : date, réalisation, impact, preuve, compétences. Quelques minutes au lieu d'heures.

> I'm asking it to create a database with columns for date, achievement, impact, evidence

Source : [How To Actually Use AI To Grow Your Career, 3:21](https://www.youtube.com/watch?v=cvhgWgHVJ58&t=201s)

### Toujours relire ce que l'IA a extrait

*Steve Huynh · conseil*

Les transcriptions n'indiquent pas qui parle : l'agent lui avait attribué des succès de ses clients. L'IA fait environ 95 % du travail en quelques minutes ; les 5 % restants sont la vérification.

> AI gets you 95% of the way there in minutes. The last 5% is you scanning

Source : [How To Actually Use AI To Grow Your Career, 4:57](https://www.youtube.com/watch?v=cvhgWgHVJ58&t=297s)

### Utiliser l'IA comme vérificateur de ses comptes et contrats

*Steve Huynh · exemple*

Steve donne à l'IA son compte de résultat ou ses impôts déjà préparés pour les vérifier, et il y trouve parfois quelques milliers de dollars d'économies. Il lui fait aussi ajouter une clause à un contrat au lieu de payer un avocat à 650 dollars l'heure. Le métier garde une responsabilité signée par un humain.

> having having it check the work and then finding a couple grand here or there that might have been saved

Source : [How Engineers Become Invaluable (AI Can't Do This), 46:17](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2777s)

### Le gain d'un scribe sert à voir plus de patients, pas à mieux les voir

*Steve Huynh · exemple*

Un dermatologue disait encaisser environ 2 millions par an en gérant son cabinet comme une entreprise, avec des actes esthétiques facultatifs, et avoir investi dans un scribe qui lui permet de faire passer autant de patients qu'il veut. Exemple d'un gain de productivité réinvesti en volume.

> it's like they're not spending more time with patients, they're just taking on more patients and moving people through the system a little faster.

Source : [The Career Bet Every Engineer Must Make, 48:51](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=2931s)

### ClaudeBot donne l'impression d'envoyer des SMS à un employé

*Steve Huynh · anecdote*

Steve a acheté un Mac Mini pour installer ClaudeBot (renommé MultBot) et dit ne pas avoir été aussi enthousiaste depuis ChatGPT. Ce n'est plus un outil dans l'IDE mais quelque chose à qui il délègue comme à un salarié ; il pense que le travail de bureau clic et saisie n'a rien de spécial et que les développeurs doivent se préoccuper sérieusement de la suite.

> It really feels like an I'm like texting my employee.

Source : [The Career Bet Every Engineer Must Make, 45:28](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=2728s)

### Des non-développeurs construisent déjà leurs propres outils

*Philip Su · exemple*

Philip cite le podcast Hard Fork : un plombier a écrit son logiciel de prise de rendez-vous uniquement avec l'IA. Il voit le logiciel s'étendre vers des métiers non techniques, où ces gens font eux-mêmes leur travail logiciel.

> one of the guys said that he's a plumber, and he wrote himself a customer scheduling

Source : [The Career Bet Every Engineer Must Make, 3:52](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=232s)

### L'IA permet à un ancien ingénieur de reprogrammer et d'automatiser son commerce

*Christophe Bisciglia · exemple*

Elle fait 90 % du gros travail, à condition de pouvoir juger ce qui sort ; il ne croit pas encore qu'un néophyte puisse bâtir un produit. Exemple : une reconnaissance de plaques qui ouvre le portail aux clients (Python, Home Assistant, APIs), qui lui aurait pris des semaines. Il automatise aussi son back-office et son marketing.

> it's been incredibly helpful for me to have it do 90% of the heavy lifting and be able to look at what comes out

Source : [Should You Leave Big Tech or Ride It Out? | Christophe Bisciglia, 53:04](https://www.youtube.com/watch?v=efC1_kSIGhA&t=3184s)

### Détourner un coach vocal IA pour entraîner son fils au débat

*Christophe Bisciglia · exemple*

Il a paramétré un outil destiné aux équipes commerciales pour débattre avec son fils et lui apprendre l'improvisation. L'organisation de débat l'a adopté pour des centaines d'enfants, un rôle de facilitateur qui lui convenait mieux que celui d'opérateur.

> I got to be a facilitator more than an operator.

Source : [Should You Leave Big Tech or Ride It Out? | Christophe Bisciglia, 45:49](https://www.youtube.com/watch?v=efC1_kSIGhA&t=2749s)

### Optimiste sur OpenClaw, comparé à ChatGPT

*Kun Chen · opinion*

Il a apporté au grand public une configuration d'agent qui montre ce que les agents peuvent faire, comme ChatGPT l'avait fait pour les LLM. Il ne sait pas si c'est défendable face à des concurrents comme Claude Code (1:28:59).

> I think it is a really interesting combination of agent harness setups that allowed a mainstream adoption

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:28:26](https://www.youtube.com/watch?v=q3ca41YIZjc&t=5306s)

### Optimiste sur les agents autonomes, mais des catastrophes arriveront

*Tuomas Artman · opinion*

Il est très favorable à des outils comme OpenClaw, tout en prévoyant que quelqu'un leur donnera accès à ses comptes bancaires et que des gens perdront toutes leurs économies.

> The first time somebody gives access to their bank accounts.

Source : [Why Promotions Can Quietly Kill Great Engineers, 44:50](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2690s)

### Un agent avec tout le contexte : puissant et effrayant

*Aneesh Chopra · opinion*

L'idée forte d'Open Claw, avec un accès à l'ordinateur, est que le contexte n'est plus donné au compte-gouttes mais retiré seulement si on le choisit.

> instead of having context be opt-in, it's opt-out.

Source : [The New Career Map for Software Engineers, 39:04](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=2344s)

### Une vraie IA qui comprend le contexte du téléphone répondrait à une demande forte

*Steve Huynh · opinion*

Steve regrette que Siri ne soit pas à la pointe alors qu'il est sur des centaines de millions d'appareils, mais reconnaît qu'on se brûle facilement avec un faux départ.

Source : [How Engineers Become Invaluable (AI Can't Do This), 1:11:38](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=4298s)

### Construire un produit IA pour des non-initiés apprend ce qu'on n'apprend pas ailleurs

*Arjay McCandless · exemple*

Son app de mariage l'a fait travailler le harness, les evals et le cache de prompts. Ses clientes n'ont jamais utilisé ChatGPT : l'une, invitée par l'agent à joindre sa liste d'invités, l'a envoyée par email à Arjay.

> I've gotten to experience a lot of AI engineering and like building out a custom harness and writing evals

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:18:32](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=4712s)

## Économie de l'IA : coûts, bulle, concurrence et avenir du logiciel

### Les agents coûteront un temps plus cher qu'un ingénieur, puis presque rien

*Tuomas Artman (nom déduit) ; Tuomas Artman · opinion*

Si l'on apprend à faire coopérer les agents, on pourra en lancer des milliers, voire un million, sur un même problème, à un coût d'abord immense : certains agents coûteront plus qu'un ingénieur. Des pénuries de GPU et d'électricité sont possibles à court terme, mais à long terme, grâce à une meilleure efficacité, le coût doit baisser jusqu'à près de zéro.

> I think you will have agents that will cost more than a than a software engineer and then those costs will come down.

> you will have agents that will cost more than a than a software engineer and then those costs will come down

Sources : [Will AI Agents Cost More Than Software Engineers?, 0:00](https://www.youtube.com/watch?v=JoCcqy8hMLQ&t=0s) ; [Why Promotions Can Quietly Kill Great Engineers, 45:25](https://www.youtube.com/watch?v=g8iO2Z-oJDY&t=2725s)

### Préférez-vous quatre ingénieurs sans IA, ou trois plus le salaire du quatrième en crédits IA ?

*Demetri Spanos · question*

Il pose cette question à ses clients pour cadrer l'adoption de l'IA, avec des ingénieurs juniors de niveau big tech. Elle force à comparer coût et valeur, et se repose autrement selon la taille (9 contre 10 ingénieurs). Selon lui, vers trois ou quatre, on préfère souvent quatre ingénieurs avec IA à cinq sans, pour une facture comparable, ce qui concorde avec son gain d'environ 20 %.

> would you rather have those four people without AI, or would you rather have those three of them, and then the salary of the fourth in frontier model AI credits?

Source : [What Senior Engineers Are Actually Doing About AI, 50:51](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=3051s)

### Le « data center de génies » coûtera-t-il aussi cher que les génies ?

*Steve Huynh · question*

L'IA peut travailler à toute heure, contre environ 8 heures par jour pour un humain, mais les labos publient leurs revenus et non leurs marges. Steve soupçonne qu'entre centres de données, calcul, pré-entraînement et inférence, le coût réel de remplacement d'un développeur pourrait approcher son salaire.

> I think the big thing is like is that data center of geniuses going to cost like 100 geniuses?

Source : [What Senior Engineers Are Actually Doing About AI, 52:33](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=3153s)

### L'économie du remplacement par l'IA varie selon les pays

*Demetri Spanos · opinion*

Comparer l'IA au salaire d'un jeune de 24 ans chez Google à San Francisco ne dit rien du Japon, de Shanghai, de Mumbai ou de Riyad. Les marchés du travail locaux peuvent donner des calculs très différents.

> The economics of AI uh may end up looking very different in different parts of the

Source : [What Senior Engineers Are Actually Doing About AI, 53:41](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=3221s)

### Les « interruptions de jugement » limitent les agents qui tournent 24 h sur 24

*Demetri Spanos · opinion*

Un travail utile s'arrête régulièrement jusqu'à ce qu'un arbitre dise si le résultat est vraiment bon, pas seulement bon sur le papier. L'IA peut faire tout ce qu'on a demandé, par exemple passer les styles en rouge, et l'on découvre ensuite que la demande était mauvaise. On ignore encore jusqu'où un LLM juge peut remplacer ce jugement humain.

> how frequently are there uh what I call judgment interrupts where the process has to stop

Source : [What Senior Engineers Are Actually Doing About AI, 54:47](https://www.youtube.com/watch?v=DF5M5CJi9sM&t=3287s)

### Le prix des tokens : zéro pour le courant, plus haut pour la pointe

*Aneesh Chopra · opinion*

Chaque modèle donné tend vers zéro et les modèles sont substituables pour environ 80 % des requêtes ; pour les 20 % où ils se spécialisent, le prix de la pointe devrait monter ou du moins ne pas baisser.

> the cost of the 20% where they specialize should go up and the cost of the 80% where they're substitutes should go to zero.

Source : [The New Career Map for Software Engineers, 41:49](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=2509s)

### Refuser la publicité dans l'IA limite l'accès

*Aneesh Chopra · opinion*

La publicité permet d'offrir de bonnes choses à ceux qui ne peuvent pas payer ; sans elle, les payeurs auraient plus d'intelligence que les autres. Bien faite, comme sur Instagram, elle est une expérience produit.

> taking a stance against ads, and Mark has said this, is taking a stance against broad access.

Source : [The New Career Map for Software Engineers, 41:49](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=2509s)

### Les investissements massifs dans l'IA sont pour l'instant justifiés

*Aneesh Chopra · opinion*

Selon Aneesh, toute la capacité mise en service est absorbée par la demande ; une bulle viendrait d'une offre construite loin devant la demande, ce qu'il ne voit pas. La demande latente d'intelligence serait à peine entamée.

> 100% of the new supply and print supply that gets brought online is allocated to demand.

Source : [The New Career Map for Software Engineers, 35:46](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=2146s)

### La bulle IA : la technologie marche et il y aura quand même un krach

*Casey Muratori · opinion*

Idée de Dimitri, à opposer aux discours « effondrement dans un an » ou « fin du travail humain dans six mois ». Comme après le krach du web, il resterait un Google de l'IA tandis qu'AltaVista, Yahoo et les autres disparaissaient : l'argent de la plupart des entreprises tombe à zéro sans que la technologie disparaisse.

> both things are true is kind of the way he looked at it

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 21:28](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=1288s)

### Risque de bulle : investissements énormes et limites d'électricité, d'eau et de centres de données

*Chris Brown (nom déduit) ; Chris Brown · opinion*

Des milliards de contrats doivent être honorés pour que chacun continue à taper dans son terminal : les sommes dépensées supposent une industrie bien plus grande qu'aujourd'hui, alors qu'on bute déjà sur l'électricité, l'eau et la construction de centres de données. C'est une incertitude pour qui bâtit sa carrière en supposant que ces outils seront toujours là, meilleurs et en croissance.

> we're already seeing the limitations limitations of power and water.

> we're already seeing the limitations. The likes of the limitations of power and water.

Sources : [What Part of the AI Bubble Bursts First?, 0:00](https://www.youtube.com/watch?v=STfQ8DEpfZ8&t=0s) ; [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 37:20](https://www.youtube.com/watch?v=frqiUkjxAOE&t=2240s)

### La bulle internet comme précédent : surconstruction et lourdes dépréciations

*Chris Brown · exemple*

Chris était chez Internap, qui vendait le réseau aux startups (les pelles et les pioches) et a monté puis chuté avec elles. Cisco prêtait aux clients sous forme de matériel et a subi une dépréciation qu'il situe autour de 1,6 milliard de dollars. Il voit une bulle très semblable avec l'infrastructure d'IA.

> now we're building a bubble that is very much like that with AI infrastructure.

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 39:31](https://www.youtube.com/watch?v=frqiUkjxAOE&t=2371s)

### Les modèles d'IA n'ont pas de fossé défensif et la bulle cédera à la limite de déploiement

*Chris Brown · opinion*

Chris changerait de modèle demain pour 10 % de mieux, puis reviendrait quelques semaines après. Comme la course est très gourmande en ressources (énergie, eau, centres de données), il pense que cela cassera quand il n'y aura plus de place pour déployer. Un concurrent obtenant la même performance avec 1/10 à 1/100 des ressources changerait la donne.

> I would switch tomorrow if I thought one of them was more than 10% better

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 40:36](https://www.youtube.com/watch?v=frqiUkjxAOE&t=2436s)

### Les géants de l'IA sont trop couplés : la chute d'un peut en entraîner d'autres

*Chris Brown · opinion*

Les entreprises s'investissent et s'achètent mutuellement à des montants croissants. Citant de mémoire Scott Galloway, Chris dit qu'environ sept entreprises pèsent autour de 40 % (de la valeur ou de la croissance, il ne sait plus) et que si l'une tombe, au moins une autre suivra, avec un risque pour l'économie américaine.

> if any one of them falls, they will take at least another one with them

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 45:30](https://www.youtube.com/watch?v=frqiUkjxAOE&t=2730s)

### L'IA permet de cloner vite les concurrents : peu de barrières côté logiciel

*Steve Huynh · opinion*

Objection à l'idée de quelques grands gagnants : cette fois pourrait être différente, car l'IA aide à copier la concurrence. Il cite un modèle chinois correct construit pour 6 millions de dollars (chiffre qu'il juge incertain) et des entreprises qui se dépassent les unes les autres.

> AI helps you make or break the competition

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 24:11](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=1451s)

### Les gagnants de l'IA pourraient être le matériel et les centres de données

*Casey Muratori · opinion*

Il se peut qu'aucun éditeur de logiciel ne l'emporte, les avantages durables étant du côté des puces (un seul fondeur de pointe en pratique, TSMC) ou de ceux qui construisent les centres de données au plus bas coût par token. Il répète que ce n'est pas son domaine.

> it could be who are the people who built the really big data centers

Source : [Casey Muratori Doesn’t Care About AI (Here’s Why), 25:52](https://www.youtube.com/watch?v=suZ2Gt6i8do&t=1552s)

### Sceptique sur les LLM locaux comme base d'une industrie

*Kun Chen · opinion*

Le matériel local n'égalera jamais un centre de données ; il deviendra assez bon pour beaucoup d'usages gratuits, mais l'intelligence demande une infrastructure, comme l'électricité du réseau face à l'autonomie solaire (1:30:38).

> a local hardware is never going to match what a data center can do.

Source : [The 2% of Engineers Winning the AI Era (Ex-Meta L8), 1:30:05](https://www.youtube.com/watch?v=q3ca41YIZjc&t=5405s)

### Les agents de code vont s'étendre à tout le travail de la connaissance

*Aneesh Chopra · opinion*

Aneesh infère que la stratégie d'Anthropic est que le meilleur modèle de code devienne le meilleur pour les projections financières, les essais et le reste. Comme une transformée de Fourier, représenter un domaine sous forme de code permet de profiter des progrès exponentiels des modèles.

> coding agents are not just about creating software.

Source : [The New Career Map for Software Engineers, 36:18](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=2178s)

### La valeur ajoutée au-dessus des LLM est vite absorbée par le modèle

*Steve Huynh · opinion*

Steve cite une démo de visualisations construite sur un LLM : il y a deux ans on aurait loué la valeur ajoutée par le développeur, aujourd'hui c'est une fonction du modèle de base. L'évolution est trop rapide pour bâtir une discipline, et il semble ne plus y avoir d'endroit où se réfugier pour monter en compétence. Chris est d'accord qu'on ne peut pas prédire mais qu'il faut quand même planifier.

> it's sort of functionality of of the existing model that's there

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 20:20](https://www.youtube.com/watch?v=frqiUkjxAOE&t=1220s)

### Le monde manque de logiciel et l'IA va le diffuser

*Aneesh Chopra · opinion*

Il n'y aurait qu'environ un million de programmeurs, et même chez Google ou Meta une grande partie du travail reste « industrielle » (réunions, arbitrages) sans outil logiciel. Faciliter la création aurait donc un effet énorme.

> the number of people that can create technology is very, very small.

Source : [The New Career Map for Software Engineers, 9:55](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=595s)

### Un logiciel moins cher ouvre la voie au logiciel personnel et jetable

*Aneesh Chopra · opinion*

Comme la musique générée pour une blague avec Suno ou Udio, baisser le coût de création fait apparaître des besoins nouveaux, par exemple une mini application pour les voisins de tribune au Super Bowl, inutile le lendemain.

> if you reduce the cost of creating software, you make it less specialized.

Source : [The New Career Map for Software Engineers, 11:35](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=695s)

### Un logiciel bien moins cher fera naître des formats inédits, comme YouTube

*Aneesh Chopra ; Aneesh Chopra (nom déduit) · opinion*

En 2005, on croyait avoir assez de télévision ; des formats natifs inconcevables il y a 20 ans (déballage de jouets, get ready with me) dépassent aujourd'hui la télé classique, et Twitch a surpris de même. Aneesh Chopra attend la même chose pour le logiciel, au-delà de la question de savoir si le monde a besoin de plus de logiciels, et ne prétend pas savoir quels seront ces formats.

> I had a demand for things that I didn't know existed

> What is the equivalent of get ready with me or unboxing in software?

Sources : [The New Career Map for Software Engineers, 13:46](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=826s) ; [What's the "Get Ready With Me" of Software?, 0:00](https://www.youtube.com/watch?v=b1fFtmVCQyE&t=0s)

### Les entreprises ne vont pas recréer leur ERP en vibe coding

*Aneesh Chopra · opinion*

Le SaaS ne représente qu'environ 10 % des dépenses des entreprises, donc le gain est faible et le risque énorme.

> The sort of upside is so low and the downside is so high.

Source : [The New Career Map for Software Engineers, 29:10](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1750s)

### Les coûts de changement de fournisseur s'effondrent

*Aneesh Chopra · opinion*

Certaines entreprises (ERP SAP ou Oracle, systèmes de référence) ont « des otages, pas des clients ». Les agents de code rendent la migration bien moins coûteuse et complexe ; c'est là l'histoire importante, plus que la mort du SaaS.

> some companies have got hostages, not customers.

Source : [The New Career Map for Software Engineers, 30:18](https://www.youtube.com/watch?v=L4-sJcTr0YU&t=1818s)

### Quand produire du logiciel coûte presque rien, la valeur va aux utilisateurs

*Philip Su · opinion*

Le gain devient du surplus du consommateur : les gens utilisent le logiciel presque gratuitement, et il devient difficile d'en vivre très largement. Analogie : le traitement de texte a supprimé les étages de secrétaires dactylos ; plus de logiciel sera écrit par des gens moins compétents, et le monde y gagnera, même si les experts s'en plaindront.

> I think more software will be written by less software competent people than ever before.

Source : [The Career Bet Every Engineer Must Make, 32:43](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1963s)

### La marge logicielle de 90 % et le code quasi instantané ne peuvent pas coexister

*Chris Brown · opinion*

Si n'importe qui peut écrire beaucoup de code presque instantanément et mettre une application en ligne le lendemain, les marges brutes de 90 % du logiciel ne tiendront pas. Il s'attend à une certaine atténuation de la valeur.

> I don't think both of those things continue to hold true in the future.

Source : [EC2 Founding Engineer: The Career Decisions That Quietly Limit Your Future, 36:14](https://www.youtube.com/watch?v=frqiUkjxAOE&t=2174s)

### Les biens positionnels garderont leur prix même si le logiciel devient gratuit

*Incertain · opinion*

Certains biens (la meilleure place d'un match, un billet de Super Bowl) ne dépendent pas du coût de production mais de la concurrence entre acheteurs. Avec les inégalités, leur prix peut monter, et la demande continuera de repousser la frontière de ce qui a de la valeur.

> Those sorts of goods are independent of the cost of producing them.

Source : [The Career Bet Every Engineer Must Make, 52:43](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=3163s)

### Les logiciels à contenu renouvelé et les petites évolutions sont les premiers candidats à l'IA

*Demetri Spanos · opinion*

Comme Fortnite avec ses nouveaux personnages, cartes et événements : ajouter un peu à l'existant ou ajuster la mécanique selon les retours accumulés sur un an arrivera bientôt.

Source : [How Engineers Become Invaluable (AI Can't Do This), 58:54](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=3534s)

### La décompilation par IA rend les binaires presque aussi ouverts que du JavaScript

*Demetri Spanos ; Demetri Spanos (nom déduit) · opinion*

L'IA décompile de mieux en mieux, car la tâche se vérifie automatiquement (compiler, décompiler, comparer au code source) ; des binaires Adobe et Microsoft auraient été décompilés puis recompilés. Tout binaire livré devient presque aussi lisible que du JavaScript côté client, avec une simple couche d'obfuscation, même si l'on n'y est pas encore à 100 %. Les éditeurs de logiciels commerciaux hors grandes entreprises se demandent déjà s'il faut vendre en SaaS plutôt qu'en binaire, ou, pour un jeu, passer au service en ligne (live service). Demetri Spanos pense que la situation empirera avant de s'améliorer.

> shipping the binaries is to an AI not that different from shipping the JavaScript.

> shipping the binaries is to an AI not that different from

> My intuition is that that situation will get worse before it gets better.

Sources : [How Engineers Become Invaluable (AI Can't Do This), 23:19](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=1399s) ; [AI Backward Engineered Adobe Products. What's Next?, 0:00](https://www.youtube.com/watch?v=uInDv1u-XZI&t=0s) ; [AI Backward Engineered Adobe Products. What's Next?, 0:33](https://www.youtube.com/watch?v=uInDv1u-XZI&t=33s)

## Société : partage de la valeur, éducation, droits d'auteur et sécurité

### Les reconversions à l'échelle d'une génération ne sont plus possibles quand on remplace des gens en poste

*Philip Su · opinion*

La part des agriculteurs aux États-Unis est passée de 40 % à environ 4 %, mais ce sont les enfants qu'on a envoyés étudier, pas les agriculteurs qu'on a reconvertis. Aujourd'hui l'IA touche des gens en poste : il a dit franchement à une amie comédienne de doublage de jeux vidéo que son métier allait disparaître en quelques années. Il demande d'adapter les lois et la société.

> The difference now is we are telling people in their current jobs

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 13:19](https://www.youtube.com/watch?v=BgE6yfblex0&t=799s)

### Tout dépend de qui possède le robot

*Philip Su · opinion*

Un robot produit la même valeur, mais le résultat est opposé selon que le travailleur ou son patron l'achète, et on va vers le patron. Remplacer des emplois pénibles chez Amazon (il a fait ce travail) serait bien si le travailleur gardait une part de la production ; sinon il craint des troubles, voire une révolution. Il veut des règles proactives, un capitalisme conservé mais sans que toute la valeur aille à une seule personne ou entreprise.

> the outcome to you between you buying that robot and your boss buying that robot is a world of difference.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 27:36](https://www.youtube.com/watch?v=BgE6yfblex0&t=1656s)

### On pourrait payer plus parce qu'un humain a fait la chose

*Philip Su ; Philip Su (nom déduit) · opinion*

Tapis faits main, café préparé par un barista plutôt que par une machine à un bouton : on accepte un produit moins régulier et plus cher parce qu'un humain y a participé ; la question est de savoir si l'on paiera plus, par principe, pour une oeuvre humaine. Philip Su envisage un monde où notre valeur ne viendrait plus de la capacité à battre les machines mais du fait de vouloir contribuer au monde. Steve objecte que c'est peut-être un luxe de riches et que les artistes ont des loyers à payer.

> we often am willing to pay more for a lesser product because a human being was involved.

> We could find ourselves in a world where humans are valued for their humanness only.

Sources : [The Career Bet Every Engineer Must Make, 42:42](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=2562s) ; [Would You Pay More for Human-Made Art Than AI Art?, 0:00](https://www.youtube.com/watch?v=cZK3hZ7qm-4&t=0s)

### Une sorte de « commerce équitable » du travail humain

*Philip Su · opinion*

Il imagine qu'on paie volontairement environ 15 % de plus parce qu'un humain fait le travail, pour sa dignité et sa contribution. Sans cela, il craint une course aux salaires les plus bas à mesure que l'IA remplace tout.

> you're deliberately paying 15% more for this because a human being is doing this work

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 35:23](https://www.youtube.com/watch?v=BgE6yfblex0&t=2123s)

### Une société doit offrir à chacun un travail respecté qui nourrit

*Philip Su · opinion*

Le principe « qui ne travaille pas ne mange pas » ne tient que si toute personne prête à travailler peut être payée pour ce qu'elle sait faire. Il cite un employé trisomique qui emballe les courses et demande ce qui arrive quand nous paraîtrons tous peu intelligents face à l'IA.

> our society should have an ethic of like even this person deserves a job he can be respected in and deserves to eat.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 32:33](https://www.youtube.com/watch?v=BgE6yfblex0&t=1953s)

### Côté optimiste : éducation, santé, pauvreté

*Philip Su ; Philip Su (nom déduit) · opinion*

L'IA offre gratuitement un tuteur infiniment patient à un enfant que les parents ou l'école ne peuvent pas aider : le fils de Philip Su a beaucoup appris avec ChatGPT/GPT pendant ses deux dernières années de lycée, comme avec un Wikipédia qui parle. Il attend aussi des découvertes sur les protéines et la santé, et des progrès sur la pauvreté et les infrastructures, à condition que la technologie soit bien orientée. La question est la répartition de cette abondance.

> That child now can for free get an infinitely patient tutor, right?

> Like if it's all shunted in the right way, the AI is about to make the bounty unbelievable.

Sources : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 29:14](https://www.youtube.com/watch?v=BgE6yfblex0&t=1754s) ; [The AI Good News Nobody Talks About, 0:00](https://www.youtube.com/watch?v=LOxhdA7Urh4&t=0s)

### L'IA sera adoptée d'abord là où l'alternative est rien

*Philip Su ; Philip Su (nom déduit) · opinion*

Pour des gens sans accès à un médecin ou à l'école, un outil juste deux fois sur trois vaut mieux que rien, même si les classes aisées ne voudraient pas d'un tel chatbot à la place de leur médecin. Philip Su trouverait dystopique que ses enfants soient éduqués uniquement par l'IA, mais pas pour ceux qui n'ont presque aucun accès à l'école. Les progrès viendront d'abord par ces marges, avant de concurrencer l'offre premium.

> So, I think at the margins is where the improvements

> We do not want our doctor to be replaced by some AI chatbot that's hallucinating a third of the time.

Sources : [The Career Bet Every Engineer Must Make, 19:56](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1196s) ; [Is AI Education Dystopian? It Depends on Your Perspective, 0:00](https://www.youtube.com/watch?v=WiM-KQ7GZpY&t=0s)

### Copier le style d'un auteur sans protection pose un problème d'incitation

*Steve Huynh · opinion*

S'inspirer des autres est normal, mais reproduire le style d'une seule personne à partir de ses données n'est pas acceptable à ses yeux. La constitution américaine protège les inventions pour encourager l'innovation ; rien d'équivalent n'existe pour l'IA en 2026, et quand l'imitation ne coûte rien on peut hésiter à publier.

> Yes, I think it's totally okay to be inspired by other people. That's just how art works.

Source : [The Career Bet Every Engineer Must Make, 26:06](https://www.youtube.com/watch?v=HLxA1Gh-x3g&t=1566s)

### La question de la propriété intellectuelle du code généré par IA n'est pas réglée

*Casey Muratori · opinion*

Muratori qualifie l'entraînement actuel de vol et pense que le problème aura des conséquences : si le code produit par un LLM dans votre base s'avérait utilisé sans licence, qu'adviendrait-il de l'entreprise et du code ? Les sociétés foncent en remettant les procès à plus tard, et le sujet devrait être davantage discuté.

> if right now you're putting code into your codebase that's being spit out by an LLM

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 47:38](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2858s)

### Sans partage équitable, l'IA risque un fort retour de bâton

*Casey Muratori · opinion*

La société doit parvenir à une solution jugée équitable ; que quelques entreprises prennent tout n'en est pas une. Il craint des réactions très négatives qui nuiraient à l'informatique et à l'IA, et un long chemin fait de conflits avant toute utopie.

> a bunch of AI companies taking all the money is not really a very acceptable version of that.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 50:25](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=3025s)

### Publier en ligne n'est pas consentir à l'entraînement d'un modèle

*Casey Muratori · opinion*

Le partage reposait sur un contrat implicite entre humains : on sait ce qu'un autre humain fera d'un article ou d'un cours. Les lois et les créateurs n'ont pas envisagé les LLM, donc personne n'y a consenti. Il estime que cela doit être traité.

> the societal contract was between humans.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 52:05](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=3125s)

### Les créateurs devraient être rémunérés ou pouvoir retirer leur contenu des modèles

*Steve Huynh · opinion*

Steve constate que les derniers modèles savent qui il est et contiennent vraisemblablement tous ses écrits, sans autorisation. Il reconnaît que ces outils sont très utiles parce qu'entraînés sur tout cela, mais demande soit un partage équitable des profits, soit le droit de refuser l'indexation et de faire retirer son travail.

> either share some of the profits with me in an equitable equitable way or allow me to say I don't want my stuff to be indexed.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 53:44](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=3224s)

### La sécurité des applications IA n'est pas assez prise au sérieux

*Maddy Zhang · opinion*

Elle cite un cas récent où des gens ont obtenu les informations bancaires d'autrui par de simples prompts dans Comet. Il faut équilibrer capacités des modèles et garde-fous, et les ingénieurs devraient s'en préoccuper davantage.

> versus like just putting guard rails on those said models.

Source : [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 40:48](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=2448s)

### La principale menace de l'IA : ne plus distinguer le vrai du généré

*Maddy Zhang · opinion*

Les vidéos et les voix clonées en quelques secondes peuvent peser sur des élections ou des procès et servir à des arnaques ; le filigrane ne suffit pas. Elle souhaite une régulation, écrite avec l'aide de gens qui comprennent la technique, et plus d'attention aux garde-fous (fuites de données bancaires par prompts).

> I think that's one of the biggest threats

Source : [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 42:28](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=2548s)

### Sur l'IA et la sécurité informatique, les décisions clés se prennent sans doute à huis clos

*Demetri Spanos · opinion*

Toute capacité de compromission de réseaux intéresse les États, en défense comme en attaque. Il pense que les acteurs privés recevront le résultat des compromis entre agences gouvernementales et labos de pointe.

> the most important action here is probably happening behind closed doors

Source : [How Engineers Become Invaluable (AI Can't Do This), 36:26](https://www.youtube.com/watch?v=rMi8-c1T0Ao&t=2186s)

### Il a prévenu son développeur qu'il n'était plus rentable sans maîtriser l'IA

*Philip Su · anecdote*

Il développe une application de podcast avec un développeur brésilien moins expérimenté et lui a dit franchement que, financièrement, l'embaucher n'avait plus de sens. Il lui a demandé d'étudier à fond les LLM et de les utiliser en permanence. Il le garde parce qu'il aime travailler avec lui.

> you have to embrace AI and study the crap out of all the LLMs. You got to use the tools all the time.

Source : [Why Even The Best Engineers Are Afraid Of What’s Coming | Philip Su, 33:41](https://www.youtube.com/watch?v=BgE6yfblex0&t=2021s)

### L'IA générative a ravivé la culture « Day One » d'Amazon

*Carlos Arguelles · opinion*

Il jugeait certaines poches de l'entreprise proches du « Day Two » ; l'IA générative a redonné de l'énergie et permis des choses impossibles avant.

> GenAI has really kind of re-energized a lot of organizations

Source : [Why The Best Reinvent Themselves Every 2 Years | Carlos Arguelles, 23:42](https://www.youtube.com/watch?v=_ToZs0OVAUs&t=1422s)

