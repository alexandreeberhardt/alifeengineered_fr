# I Coached an AWS Engineer From Mid-Level to Senior (Live)

[Voir la vidéo](https://www.youtube.com/watch?v=v3Pn71WQmOI) · 36 takeaways

## Un bon CV ne suffit pas : il faut raconter en sonnant senior

*0:00 · Steve Huynh · critère · Entretien comportemental*

Beaucoup d'ingénieurs intermédiaires bloquent aux entretiens senior malgré un beau parcours, faute de savoir raconter leurs histoires à ce niveau. Steve parle en tant qu'ex-principal chez Amazon et bar raiser, avec près de mille entretiens menés.

> he doesn't know how to tell those stories in a way that makes him sound senior.

## Répéter son introduction jusqu'à ne plus penser aux mots

*1:10 · Steve Huynh · méthode · Entretien comportemental*

Une introduction est un art : la dire tant de fois qu'on ne réfléchit plus à chaque mot. Cela permet de se concentrer sur le message plutôt que sur la formulation.

> I think giving a introduction is an art. What you want to do is you want to give the intro like so many times

## Mauvaise introduction : la chronologie des équipes au lieu de la personne

*3:25 · Steve Huynh · exemple · Entretien comportemental*

Aaron a déroulé les équipes (Alexa puis Bedrock), ce qu'elles faisaient et leurs organisations. Steve répond qu'il veut connaître Aaron, qu'il y a trop de contexte d'organisation et de projets. Une intro doit parler du candidat, pas faire l'historique de ses équipes.

> Super interesting, but it was more like a timeline of the teams

## L'employeur n'embauche pas l'équipe : dire sa propre contribution

*3:57 · Steve Huynh · critère · Entretien comportemental*

Trop de « nous avons fait » brouille ce que le candidat a réalisé lui-même. Il faut être net sur sa contribution et ses résultats. « Nous » reste acceptable pour une très grosse initiative, à condition d'identifier le sous-problème qu'on a porté.

> unfortunately, your you know, your prospective employer is not hiring the team.

## L'introduction doit envoyer un signal d'adéquation avec l'entreprise

*5:04 · Steve Huynh · conseil · Entretien comportemental*

Chaque élément de l'intro doit aider le recruteur à juger si on convient à l'entreprise visée. Ex. reformulation pour Aaron : « Je suis chez Amazon depuis 6 ans, côté ingénierie de la science et de la compréhension du langage, chez Alexa et AWS Bedrock », qui signale qu'il est ingénieur et non scientifique.

> Think about the introduction as like an opportunity to give a signal about like whether you're a good fit for the company that you're applying to.

## Extraire un seul problème difficile, simple à énoncer, pour piquer l'intérêt

*6:11 · Steve Huynh · méthode · Entretien comportemental*

Dans un projet complexe, isoler un sous-problème qu'on peut formuler simplement, de sorte que l'interviewer se dise « je ne saurais pas le résoudre ». Ex. : Alexa sans mot d'activation sans se déclencher pendant un film.

> If there's like a sub problem in there that is simple to state, you know, would get the interviewer to be like, man, that I don't know how I would solve that problem.

## Poser le problème sans donner la solution dans l'intro

*7:18 · Steve Huynh · méthode · Entretien comportemental*

Dire « j'ai résolu ce problème » sans expliquer comment : si l'interviewer ne voit pas la solution immédiatement, il juge le candidat habile. Donner tout de suite la solution (un moteur de règles avec des conditions) enlève la magie, car les solutions sont souvent banales.

> If you give the problem, but say, "Hey, I solved this problem." instead of saying how you solve the problem, and I can't immediately come up with the solution,

## Un problème bien défini vaut 90 % de la solution

*8:23 · Steve Huynh · conseil · Entretien comportemental*

Formuler le problème avec peu de mots fait l'essentiel du travail : une fois le cadrage donné, la solution paraît évidente (« tout le monde a construit un moteur de règles »).

> Cuz ultimately, a problem well defined is 90% solved.

## Supprimer les détails vrais mais inutiles

*11:40 · Steve Huynh · critère · Entretien comportemental*

Mentionner par exemple la distinction service interne/externe fait que l'interviewer se prépare à devoir la retenir et gaspille de l'attention. Si aucune histoire ne dépend de ce détail, ne pas le dire : viser un fort rapport signal sur bruit.

> We don't need to bother the interviewer with these details.

## Bonne formulation du problème Bedrock : texte seul contre multimodal

*13:19 · Steve Huynh · exemple · Entretien comportemental*

Au lieu de citer S3 et les tailles : « Le framework d'évaluation des LLM ne gérait que le texte, facile car petit, avec des raccourcis pour aller plus vite. Les scientifiques voulaient des évaluations multimodales, or les vidéos sont gigantesques et ces raccourcis ne marchent plus. » Cela montre un problème difficile sans noyer l'auditeur.

> The problem I solved was that when I got there within Bedrock, the evaluation framework, which is super important for all of these LLMs, it really only handled text.

## L'interviewer compare la taille de tes problèmes à la sienne

*14:27 · Steve Huynh · critère · Entretien comportemental*

Il fait du pattern matching : tes problèmes sont-ils de niveau junior, intermédiaire ou senior, et correspondent-ils à ceux de l'équipe qui recrute ? La taille de la solution suit celle du problème, qu'il faut donc décrire clairement.

> They're just looking at the size of the problem and comparing those

## Un problème est de niveau supérieur si on ne le confierait pas à un junior

*16:04 · Steve Huynh · critère · Promotion et niveaux*

Les solutions sont souvent sans éclat, mais savoir quoi surveiller en production et anticiper les problèmes opérationnels demande de l'expérience. Un service interne reste un enjeu élevé.

> It's just like you just need to be around production systems long enough to know what to watch out for, what's going to be an operational problem.

## Étendre un framework sans dépendre de la source de données

*17:42 · Aaron · exemple · Technique et métier*

Aaron devait résoudre trois problèmes : un format de jeu de données indépendant du stockage et prenant le multimodal, une abstraction de l'inférence pour brancher d'autres endpoints et clients (dont un endpoint de production en streaming), et une refonte du flux de données. Les scientifiques voulaient évaluer plusieurs jeux de données et modèles.

> I had like three problems to solve. Had to generalize the data set format to be agnostic to where the data set's stored

## Choisir S3 file mode plutôt que FSx ou un découpage maison

*19:26 · Aaron · exemple · Technique et métier*

Pour charger des données volumineuses dans un job SageMaker, Aaron a comparé son propre algorithme de téléchargement par morceaux, FSx for Lustre (puissant mais cher) et S3 file mode. Il a retenu ce dernier : moins cher, performance suffisante, aucun code de découpage à maintenir. Il a ensuite rédigé un document et transmis la méthode.

> Ended up going with S3 file mode just cuz it was cheaper than FSx. We didn't need the performance there and we didn't have to write our own algorithm.

## Un document réutilisé est une preuve d'impact durable

*19:59 · Aaron · anecdote · Visibilité*

Après le transfert du service à une autre équipe, Aaron a fait un partage de connaissances ; il voit que son document est beaucoup lu et que la nouvelle équipe a ajouté de nombreux clients sans modifier son abstraction.

> they didn't have to change what I did.

## Relance clé sur une histoire technique : « Pourquoi est-ce difficile ? »

*22:14 · Steve Huynh · question · Entretien comportemental*

Quand un candidat décrit une refonte pour étendre un système, Steve demande pourquoi c'est difficile alors qu'une simple interface semble suffire. La réponse attendue porte sur un faisceau de contraintes : ne pas casser l'existant, délai serré, désaccords sur le degré d'extensibilité, particularités du domaine.

> So, the reason things are difficult usually are a confluence of constraints that you have, like the need to keep it up and running.

## Faire ressortir les contraintes (surtout le délai) pour rendre l'histoire difficile

*23:50 · Steve Huynh · méthode · Entretien comportemental*

Sans contraintes, l'histoire sonne « on finira bien par le faire ». Retrouver dans ses notes le délai (ex. trois semaines, date promise sans avoir été consulté) et le choix entre bricoler un chemin spécifique ou construire quelque chose de générique.

> What makes it hard is and you can go back to your notes or you know, think back on it, but probably given like 3 weeks to do something like somebody had signed a check.

## Version améliorée de l'histoire d'extensibilité

*25:29 · Steve Huynh · exemple · Entretien comportemental*

« Mon manager voulait plus de flexibilité sur les données, le multimodal, et sortir d'un Docker très spécifique, avec peu de temps. Je pouvais bricoler ou faire un peu plus ; j'ai conçu quelque chose d'assez robuste et respecté l'échéance. Je ne travaille plus dessus, mais je vois que d'autres ont étendu mon code. » L'accent est sur le choix et l'impact durable.

> whether I wanted to just sort of hack on or if there was an opportunity to do a little bit more.

## Extensibilité contre simplicité : les deux avaient raison et tort

*26:34 · Steve Huynh · anecdote · Technique et métier*

Steve penche pour l'extensible, qui coûte plus de temps et d'adhésion. Un senior principal avec qui il s'opposait lui disait qu'on ne sait pas où on sera dans un an ni sur quelles dimensions étendre, et qu'un objet trop générique finira par casser. Personne n'a la réponse définitive : c'est un pari à assumer.

> I tend to be on the extensible side, which tends to take more time and more buy-in and all of that stuff.

## Ajouter des chiffres et des noms concrets au résultat

*27:07 · Steve Huynh · conseil · Entretien comportemental*

Dire par exemple qu'on visait trois clients et qu'il y en a maintenant quinze, et citer les modèles et versions exacts ajoutés. Comme on est encore en poste, aller chercher les vrais chiffres.

> So, you want to give some concrete numbers.

## « Parle-moi d'un conflit avec un collègue »

*27:38 · Steve Huynh · question · Entretien comportemental*

Question posée à Aaron. Elle vise à voir si le candidat écrase les autres ou sait avancer avec des gens qui pensent autrement. Relances : comment avez-vous avancé malgré le désaccord (nouveaux arguments, nouvelles données, escalade, engagement), et quel était le cadrage.

> Tell me about a time you had a conflicts with a coworker.

## « J'évite les conflits, je n'ai pas d'histoire »

*28:12 · Aaron · exemple · Entretien comportemental*

Aaron explique qu'en cas de deux conceptions défendables, il laisse le collègue passionné l'emporter, et ne trouve donc pas de vrai conflit. Steve répond que cette situation même peut faire une très bonne histoire, à condition de montrer l'évaluation de l'enjeu.

> if you're really like passionate about this approach, I'm willing to just like go with what you think.

## La question du conflit vérifie qu'on progresse malgré les désaccords

*29:17 · Steve Huynh · critère · Entretien comportemental*

Des gens capables vont forcément diverger. L'interviewer veut écarter le têtu qui ne change jamais d'avis et transforme tout en bataille. Parfois il faut insister, parfois céder ; l'important est de montrer qu'on avance.

> But we need to demonstrate that we make progress despite differences of opinion.

## Présenter le point de vue adverse comme rationnel

*30:22 · Steve Huynh · méthode · Entretien comportemental*

Expliquer « je voulais faire ainsi pour X, Y, Z » et « eux pour A, B, C ». Éviter l'histoire « ils voulaient faire la chose stupide, j'ai imposé la bonne et tout s'est bien passé ». Puis montrer comment on a avancé.

> a rational person can also take a difference of opinion with you and it it's not like this guy is stupid.

## Le désaccord choisi révèle ton niveau

*30:53 · Steve Huynh · critère · Entretien comportemental*

Un conflit sur les tabulations contre les espaces ne prouve rien. Choisir un désaccord avec une personne et sur un sujet qui montrent le niveau visé (avec un senior engineer, ou opposer le terrain à un principal « en fauteuil » qui ne voit pas les détails).

> Now, what I'll say is like the difference of opinion kind of gives people a view into how what level you're at.

## Tant qu'on est en poste, écrire sa future histoire d'entretien par ses actes

*32:31 · Steve Huynh · conseil · Visibilité*

Un problème en cours peut devenir une excellente histoire : on peut agir pour la construire, par exemple en résolvant soi-même un blocage inter-équipes.

> you get to write the story right now with your actions.

## Généraliser l'histoire pour qu'un non-technicien la comprenne

*33:04 · Steve Huynh · méthode · Communication*

Retirer les noms de projets et les détails internes des LLM et la raconter comme à une personne seulement proche de la technologie.

> it's good to generalize it because it needs to pass that test of somebody that's technology adjacent, right?

## Résoudre à son niveau un blocage entre équipes prouve le niveau senior

*38:03 · Steve Huynh · critère · Promotion et niveaux*

Quand une équipe a sa feuille de route et qu'on a des objectifs en conflit avec elle, obtenir qu'elle bouge soi-même montre qu'on est au moins senior. Passer par son product manager ou sa hiérarchie donne un exemple d'influence plus faible qu'un contact direct avec son homologue.

> cuz I think if you were able to resolve it from your level

## En escaladant, présenter la demande comme peu risquée et bonne pour le client

*39:09 · Steve Huynh · conseil · Leadership*

Cas d'Aaron : une autre équipe refuse l'intégration d'une nouvelle plateforme d'inférence. Cadrer l'escalade ainsi : on fait le travail pour eux, les clients y gagnent, il n'y a guère d'inconvénient, il suffit de nous laisser faire.

> Yeah. When you escalate, just making sure that it's just like, "Hey, we're just going to do it for them and it customers are going to be better off for it.

## Exemple de récit de conflit : SQL contre NoSQL

*41:23 · Steve Huynh · exemple · Entretien comportemental*

« Je voulais SQL : requêtes par plage, index inconnus au départ, données relationnelles à joindre. L'équipe voulait Dynamo, une table en trois secondes, sans schéma complexe ni approbation à obtenir. » Personne n'a raison : on montre les raisons des deux côtés (Dynamo offre tables globales et DAX) puis comment on a avancé.

> Who's right? Nobody's right. I have my reasons for wanting to do this.

## Clore le récit de conflit : avancer, sans triomphalisme ni diabolisation

*42:29 · Steve Huynh · méthode · Entretien comportemental*

Issues possibles : escalade avec un tiers objectif, décision réversible (two-way door) qu'on pourra migrer ensuite, ou disagree and commit. Ne pas inventer un succès avec applaudissements, ne pas paraître borné, ne pas vilipender l'autre camp.

> Obviously, it resolved in some way. So, we don't want to lie and just be like, again, you know,

## Choisir ses batailles selon la gravité des conséquences

*43:02 · Steve Huynh · critère · Leadership*

Si les conséquences sont tolérables : désapprouver puis s'engager (disagree and commit). Si une erreur serait inacceptable : en faire une affaire. Le récit doit montrer qu'on a évalué l'enjeu.

> this was not the hill that I wanted to die on because the consequences weren't as bad.

## Le livre de Steve : ne pas tricher sur l'effort, viser l'adéquation

*44:06 · Steve Huynh · anecdote · Entretien comportemental*

Un premier jet de son livre conseillait de raconter des nuits et week-ends de travail ; des lecteurs l'ont jugé toxique. Sa conclusion : l'entretien sert à montrer l'adéquation. Si on tient à l'équilibre et que l'entreprise n'en a pas, ce n'est pas une question de récit, mieux vaut ne pas y aller.

> And what I came down to is like, no, you just want a good fit.

## Peu conflictuel : choisir une culture qui ne vous écrasera pas

*45:13 · Steve Huynh · conseil · Choix de carrière*

Certaines cultures cherchent des gens prêts à se battre dans la boue longtemps, et un profil conciliant s'y ferait écraser. Il peut mieux convenir à une entreprise plus détendue, et ceux qui acceptent de tout sacrifier (souvent dans la vingtaine) doivent trouver les entreprises qui l'attendent.

> I do worry a little bit that like there are certain company cultures that you just get completely steamrolled,

## Montrer une concession réfléchie, pas une soumission

*45:46 · Steve Huynh · exemple · Entretien comportemental*

Ne pas dire « je fais ce que veut l'autre ». Dire : « J'ai évalué la question, et ce n'était pas si important » lorsque les options sont équivalentes. Aaron, qui évite les conflits, peut ainsi raconter un désaccord sans paraître passif.

> But, I evaluated it and I was like, "You know what? It's really not that important."

## Se faire coacher aide à façonner ses histoires

*47:28 · Aaron · opinion · Entretien comportemental*

Aaron dit que ces questions nuancées sont difficiles à travailler seul et que l'avis d'une personne très expérimentée aide beaucoup. Il disait aussi raconter ses histoires différemment à chaque fois ; le cadrage du problème, surtout pour quelqu'un hors d'Amazon, a été le déclic.

> it's tough to learn by yourself with these things.

