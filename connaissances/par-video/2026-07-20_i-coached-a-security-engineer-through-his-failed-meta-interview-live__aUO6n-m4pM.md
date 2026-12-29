# I Coached a Security Engineer Through His Failed Meta Interview (Live)

[Voir la vidéo](https://www.youtube.com/watch?v=_aUO6n-m4pM) · 37 takeaways

## Improviser « parlez-moi de vous » mène aux digressions

*1:41 · Muhan · anecdote · Entretien comportemental*

En boucle Meta pour un poste de sécurité intermédiaire, Muhan avait des histoires mais n'avait préparé ni la présentation ni les réponses : il est parti dans des tangentes et s'est senti un peu pris de court à presque chaque question.

> I did kind of wing the entire thing.

## Première version de sa présentation : parcours, outils, puis seulement les résultats

*2:14 · Muhan · exemple · Entretien comportemental*

Il enchaîne années d'expérience, pipeline d'analyse statique avec Claude, article détaillé, CVE, puis pentest chez son ancien employeur et AWS. Le contenu est jugé plutôt bon, mais les résultats arrivent après le procédé et le troisième point, AWS, ne dit rien de lui : à réordonner résultats d'abord et à finir sur la motivation.

> my experience is mostly in application security.

## « Parlez-moi de vous » : nom et métier, puis trois choses essentielles sur soi

*3:20 · Steve Huynh · méthode · Entretien comportemental*

Dire clairement son nom et ce qu'on fait, puis donner les trois éléments les plus importants à retenir. Pour Muhan, Steve propose : les CVE trouvées, les vulnérabilités majeures découvertes en pentest pour de gros clients, puis la passion pour la sécurité. Le troisième point vaut mieux comme motivation ou talent propre que comme compétence technique générale.

> basically you have like the opportunity to give like three things about you that are the most important things about Muhan that people should know.

## Commencer par le résultat, pas par l'outil : « j'ai trouvé sept CVE »

*3:54 · Steve Huynh · exemple · Entretien comportemental*

Mauvais : « j'ai construit un pipeline avec un outil d'analyse statique et Claude », puis seulement les CVE trouvées. Meilleur : « j'ai trouvé sept CVE dans des plugins WordPress, quatre publiques, trois pas encore, et j'aide à les corriger ». Raconter le procédé diminue même l'exploit, car ces outils semblent faciles à utiliser. Le chiffre doit rester factuel.

> tell people like how you found it instead of like starting from the beginning

## Citer l'impact d'un pentest même sans pouvoir nommer le client

*7:11 · Steve Huynh · conseil · Entretien comportemental*

Ne pas noyer le résultat sous plusieurs phrases : dire qu'on a trouvé des failles d'injection chez un client confidentiel. Chez Amazon, beaucoup de failles remontées par des prestataires étaient sans intérêt, alors qu'une injection permettant d'exécuter du code sur un serveur faisait tout arrêter : mettre en avant la gravité distingue.

> I would highlight the fact that you found some major vulnerabilities during those that pen testing

## Se définir par ce qui vous motive plutôt que par une compétence générique

*7:43 · Steve Huynh · conseil · Entretien comportemental*

« Je connais bien AWS » ne définit pas une personne. Remplacez ce point par ce qui vous anime et ce pour quoi vous êtes naturellement bon, par exemple : la sécurité comme un puzzle, l'envie de durcir les systèmes, le faire sur son temps libre. À compétences égales, on embauche le passionné ; la compétence AWS peut aller sur le CV ou dans une question de fin d'entretien.

> instead of highlighting a skill >> especially if that skill is like general purpose like hey I understand AWS I don't think AWS skills define you

## À technique égale, on embauche celui que le métier définit

*9:18 · Steve Huynh · critère · Entretien comportemental*

Entre un candidat qui dit bien connaître AWS et un autre qui vit le pentest, y compris sur son temps libre, on prend le second. La passion doit être vraie ; elle montre aussi l'adéquation à la culture.

> Suppose there are two candidates. They are both equal in terms of the tech.

## « Quelle est votre meilleure histoire ? », puis creuser le problème de fond

*12:05 · Steve Huynh · question · Entretien comportemental*

Steve demande l'histoire la plus forte (ici l'initiative ou le leadership), puis relance : quel était le problème fondamental résolu ? La relance révèle que Muhan a rendu un test possible, et a documenté pour tous, plutôt que seulement fait gagner du temps.

> what's your strongest story?

## La portée d'une histoire doit correspondre au niveau visé

*15:19 · Steve Huynh · critère · Entretien comportemental*

L'histoire de Muhan (wiki expliquant comment tester l'IPv6 via une instance EC2) montre de l'initiative et de la documentation, mais ne touche que 5 à 10 % des cas de test : c'est une très bonne histoire de junior. Pour un poste intermédiaire, viser quelque chose comme la moitié des tests, accélérer tous les tests ou changer un processus plus large.

> I think that that story is a really good junior engineer story.

## Deuxième histoire : un outil de dépendances passé de 15 minutes à 1

*17:00 · Muhan · exemple · Entretien comportemental*

Situation : un outil vérifiait chaque dépendance auprès d'une base en ligne qui le bridait. Action : il a découvert qu'il existait une API au lieu du site scrapé, et a réécrit le programme (puis ajouté un cache). Résultat : une minute au lieu de 15. C'est un résultat chiffré clair, jugé entre junior et intermédiaire tant que le contexte d'équipe manque.

> I rewrote the program to handle that API and and ran like in one minute now instead of 15.

## Poser le contexte de l'équipe avant l'action technique

*17:00 · Steve Huynh · méthode · Entretien comportemental*

Commencer par la situation humaine : « les pentesters sont bons pour trouver des failles, pas forcément pour écrire leurs outils ; quelqu'un avait bricolé un script Python qui ramassait les dépendances et se faisait brider sans cesse ». Ce décor donne du sens à ce que le candidat a fait ensuite.

> I think maybe some context around the culture on the team might help.

## Élever une histoire technique en montrant qu'on a changé la culture de l'équipe

*19:09 · Steve Huynh · exemple · Entretien comportemental*

Faits : un script maison de vérification des dépendances scrapait un site, était bridé et prenait 15 minutes. Muhan a trouvé l'API, l'a réécrit (1 minute) et a ajouté un cache. Cadrage proposé : « toute l'équipe attendait que la limite se libère et relançait plus tard ; j'ai montré qu'on pouvait appeler l'API et mettre en cache, et le problème a disparu ». C'est le changement d'habitude, plus que le code Python, qui fait monter l'histoire.

> everybody else on the team was just like waiting for the request to go through

## Pour atteindre le niveau intermédiaire, rattacher l'histoire à un changement de processus

*19:42 · Steve Huynh · conseil · Entretien comportemental*

Même avec l'angle culture, Steve juge l'histoire du script à 1,5 ou 1,75 sur une échelle où l'ingénieur sécurité 3 serait senior. Il suggère de chercher la revue plus large dont la vérification des dépendances était une étape et ce qui y a changé. Si c'est la meilleure histoire disponible, elle reste acceptable.

> I think for mid you would probably want to do couple that with like a process change as well.

## « Parlez-moi d'une initiative ou d'un moment de leadership » : ce qu'elle cherche

*20:15 · Muhan · question · Entretien comportemental*

La question vise à savoir si la personne résout proactivement les problèmes. La difficulté fréquente : beaucoup d'améliorations petites ou moyennes et aucune grande, difficiles à fondre en une seule histoire.

> they're basically looking are you the kind of person that proactively looks uh to solve problems

## Muhan contre les distractions : bloqueurs, lecture, méditation

*21:56 · Muhan · anecdote · Productivité*

Interrompu par Reddit, YouTube et les messages, il finissait son travail de 19 h à 22 h et frôlait le burnout. Il a appliqué de petits changements, surtout inspirés d'Atomic Habits : bloqueurs sur téléphone et ordinateur (une application qui fait payer environ deux dollars pour ouvrir Reddit), un complément alimentaire et la méditation.

> I would basically have to like start at like 7:00 p.m. and work until 9:00 p.m. or 10:00 p.m.

## Question sur la plus grande faiblesse : origine du constat, actions en cours, sans se saborder

*23:01 · Steve Huynh · méthode · Entretien comportemental*

Répondre à deux choses : comment avez-vous su que c'était un problème, et que faites-vous maintenant pour le corriger. Bons déclencheurs : un retour du manager, ou le constat qu'on devait se reconnecter le soir pour finir. Veiller à ne pas se peindre inutilement sous un mauvais jour. La question porte au fond sur la capacité de réflexion et d'amélioration.

> One thing that we need to be careful about is that we don't unnecessarily paint ourselves in a in a negative light by answering this question.

## Certains aveux disqualifient : tout ce qui suggère qu'on fait du perso au travail

*23:34 · Steve Huynh · critère · Entretien comportemental*

Évoquer Reddit, le défilement ou LinkedIn fait penser que le candidat ne sépare pas vie personnelle et travail, un aveu plus proche de « j'ai un problème d'addiction » que d'un axe de progrès.

> oh, this guy actually isn't very well calibrated between like personal and work life.

## Autre formulation : « j'abandonne ma tâche dès qu'on me pose une question »

*24:38 · Steve Huynh · exemple · Entretien comportemental*

« Quelqu'un me sollicite et je lâche ce que je fais pour l'aider. C'est mauvais pour deux raisons : je n'avance pas sur mon travail et je paie un coût de changement de contexte ; l'autre obtient ce qu'il veut à mes dépens. » La faiblesse est réelle sans dévaloriser le candidat.

> I will drop what I'm doing and go and help them.

## Faiblesse « distraction » : parler d'interruptions et de notifications, pas de Reddit

*25:42 · Steve Huynh · exemple · Entretien comportemental*

Mauvais : « je suis sur Reddit et YouTube au travail », qui signale une confusion entre perso et travail (citer LinkedIn aussi). Meilleur : « une notification me force à changer de contexte immédiatement ; je traite cela de trois façons : bloqueurs, complément, méditation ». On reste honnête, sans mentir, en choisissant une formulation diplomate.

> notifications just force an immediate context switch for me.

## « Qu'est-ce que vous apprenez, comment cherchez-vous à vous améliorer ? »

*27:20 · Steve Huynh · question · Entretien comportemental*

Steve n'aime pas trop la question sur la plus grande faiblesse, mais des variantes sur l'apprentissage et le progrès sont posées. Elles cherchent à mesurer la capacité d'auto-réflexion et d'amélioration ; il faut être honnête sans donner des détails du type « je traîne sur YouTube toute la journée ».

> they might ask questions about like what you're learning or how you're trying to better yourself.

## « Parlez-moi d'un collègue difficile » : la question que Muhan redoute

*27:20 · Muhan · question · Entretien comportemental*

Il craint les questions qui obligent à parler en mal de quelqu'un : mauvaise expérience avec un employeur ou collègue qui lui a fait du tort. Steve propose de partir d'un conflit réel puis de le reformuler avec coaching.

> I think it's sort of questions where I might have to talk negatively about someone.

## Le dilemme brut de Muhan : un client qui voulait des failles à tout prix

*30:37 · Muhan · anecdote · Entretien comportemental*

Un client voulait un pentest en un jour (au lieu de quatre ou cinq) pour s'en servir contre un autre prestataire et rompre le contrat, en laissant entendre d'autres affaires à la clé. Muhan a jugé que mentir était contraire à l'éthique et aussi contraire à son intérêt, un autre testeur pouvant vérifier. Après négociation à un jour et demi et des heures en plus, il n'a trouvé qu'une faille de faible gravité.

> even from a self-interest perspective, it makes no sense.

## Raconter un conflit en laissant l'autre raisonnable

*31:42 · Steve Huynh · méthode · Entretien comportemental*

Présenter l'interlocuteur comme ayant des motifs compréhensibles, qui demandait quelque chose qui vous mettait mal à l'aise, puis comment vous avez refusé et avancé malgré le désaccord. Éviter « il était sordide et j'ai dit non ». Supposer la bonne intention : quelqu'un qui cherche le mieux pour son entreprise n'est pas un méchant.

> you want to frame it as though the other person was still being reasonable

## Une histoire héros contre méchant vous désigne comme un risque

*33:20 · Steve Huynh · critère · Entretien comportemental*

L'autre partie n'est pas là pour donner sa version : le recruteur se demande si ce n'est pas vous le problème et s'il sera le prochain « méchant ». L'entretien n'est pas un tribunal ; il dispose de peu de temps et évalue vos comportements. Énoncez les faits sans jugement, puis ce que vous avez fait.

> whenever there's a conflict story, the other side isn't there. So they can't litigate.

## Modèle de récit de dilemme : le client qui veut un test de 4 jours en 1 jour

*35:28 · Steve Huynh · exemple · Entretien comportemental*

Contexte : un client mécontent d'un autre prestataire a besoin vite de vulnérabilités pour rompre le contrat. Dilemme : « c'est mon nom et celui de l'entreprise sur le rapport, on ne peut pas tenir 4 jours en 1 ». Action : proposer un jour et demi à périmètre réduit, le faire. Résultat : une seule vulnérabilité mineure, client déçu, mais pas de rapport bâclé signé. Le récit est bon car il n'a ni héros ni méchant.

> It's my name. It's my professional name and it's our company's name that we put against these tests.

## Poser une limite en proposant ce qu'on peut garantir

*36:36 · Steve Huynh · méthode · Communication*

Dire franchement qu'on ne peut pas approuver un test avec 25 % du temps nécessaire, puis offrir une alternative réaliste : une version à 25 % du périmètre, présentée comme telle. On refuse la fausse garantie, pas la personne.

> I can't put a a stamp of approval on a test that like you literally have only given me 25% of the time to run.

## La question du conflit teste comment vous annoncerez de mauvaises nouvelles en interne

*37:42 · Steve Huynh · critère · Entretien comportemental*

Chez Meta ou Amazon, le partenaire d'un pentesteur interne est une équipe de développement, pas un client douteux. Steve dit ne pas s'être bien entendu avec beaucoup d'équipes sécurité qui bloquaient ses développements. Le développeur qui demande « peut-on livrer quand même ? » n'est pas un méchant, et le traiter ainsi inquiète l'intervieweur.

> And so I think part of that question, if they were to ask it to you, is basically like, hey, are you going to be the villain?

## Face à un interlocuteur déraisonnable, raconter une réaction professionnelle

*39:52 · Steve Huynh · exemple · Entretien comportemental*

On rencontrera des gens pénibles ; l'intervieweur veut savoir si l'on s'effondre, explose ou reste pro. Bonne forme : « un fournisseur avait des exigences très déraisonnables ; je le lui ai dit et nous sommes allés chez un autre ». Le comportement compte plus que le jugement porté sur l'autre.

> What you want to do is you want to be a pro. You want to be a professional.

## Un candidat qui a jeté son équipe sous le bus, et que Steve n'a pas voulu recruter

*40:26 · Steve Huynh · anecdote · Entretien comportemental*

Au début de sa carrière d'intervieweur, Steve a interrogé sur un incident de production un candidat venant d'un CDN : dans son récit, il avait raison et ses collègues étaient des idiots qui avaient de la chance de l'avoir. Steve s'est imaginé à leur place, devenant le méchant de sa prochaine histoire, et n'a pas voulu travailler avec lui.

> He just threw his team under the bus.

## Cadrer un désaccord au travail comme professionnel, pas comme moral

*42:38 · Steve Huynh · conseil · Communication*

Pour Steve, la morale concerne le bien et le mal, l'éthique professionnelle le correct et l'incorrect, et presque rien au travail ne relève de la morale. Dire « je ne franchis pas cette limite professionnelle : je ne signe pas ce que je ne peux pas garantir, mais je peux faire une version réduite » affirme une frontière sans condamner personne.

> Nothing you do at work is really moral, right?

## Faut-il jouer l'enthousiasme en entretien ?

*43:43 · Muhan · question · Entretien comportemental*

Muhan demande si montrer beaucoup plus d'énergie qu'à l'habitude n'est pas jouer la comédie. Réponse de Steve : il faut compenser ce que retirent nervosité et caméra, en restant soi-même et sans rien inventer.

> I guess it just seems kind of fake

## En entretien, monter son énergie : la nervosité et la caméra en retirent environ trois points sur dix

*44:17 · Steve Huynh · conseil · Entretien comportemental*

Une énergie ressentie à 7 est perçue à 4, à cause de la nervosité, des questions difficiles et du jugement. Il faut donc en faire un peu trop pour arriver à son niveau normal, sans mentir ni jouer un autre personnage.

> you came in with an energy of seven, they pick up a four.

## Adapter son registre à l'entretien n'est pas être faux

*45:25 · Steve Huynh · opinion · Entretien comportemental*

On parle différemment à sa mère, son manager, un collègue ou son conjoint sans cesser d'être soi (pas de gros mots devant sa mère). En entretien, la question est d'être la version la plus authentique de soi compte tenu du contexte professionnel.

> how can we within the context of this interview >> be the most genuine person that we can be.

## Les gens veulent travailler avec des enthousiastes : laisser passer la passion

*45:57 · Steve Huynh · critère · Entretien comportemental*

Muhan disait aimer la sécurité comme un puzzle et la pratiquer sur son temps libre : cet enthousiasme contagieux doit se sentir. Ce n'est pas feindre, c'est faire remonter ce qui existe déjà. À l'inverse, des réponses d'un mot et un air nerveux font penser à quelqu'un qui plombe l'ambiance, même techniquement bon.

> Generally, people want to work with other enthusiastic people, >> right?

## S'entraîner en se filmant sur « parlez-moi de vous »

*47:02 · Steve Huynh · méthode · Entretien comportemental*

Allumer la caméra, répondre à la question, puis regarder l'enregistrement : on voit les points d'énergie perdus et on ajuste. Steve dit recommander cela aussi dans son livre.

> turn the camera on >> and answer the question tell me about yourself

## Compenser son énergie sans mentir ni se trahir

*47:36 · Steve Huynh · conseil · Entretien comportemental*

On ne ment jamais et on n'agit pas à l'opposé de son caractère. Mais quelqu'un qui sourit peu et perd encore trois points paraît déprimé ; monter l'énergie ne fait que corriger l'effet de l'environnement.

> You never want to be factually incorrect, right? You never want to lie.

## Bien réussir la technique ne suffit pas : Muhan a échoué au comportemental chez Meta

*49:14 · Muhan · anecdote · Entretien comportemental*

Muhan, avec environ trois ans d'expérience en sécurité applicative, a bien réussi le technique chez Meta mais a échoué sur le comportemental, qu'il avait improvisé avec STAR et une banque de questions. Il en retient qu'il faut mettre en avant des histoires à plus grande responsabilité et retirer les détails qui induisent l'intervieweur en erreur.

> my performance of behavioral interviews is definitely at least cost me one significant opportunity

