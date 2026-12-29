# Entretien technique

Code, system design, préparation technique, LeetCode.

Sous-thèmes, avec le nombre de fiches et la ligne où ils commencent :

- À quoi servent les entretiens, et leurs limites (12 fiches, ligne 17)
- Ce qui est évalué, selon le niveau visé (13 fiches, ligne 145)
- Planifier et doser sa préparation (11 fiches, ligne 281)
- S'entraîner en conditions réelles et garder ses compétences chaudes (9 fiches, ligne 395)
- Préparer le code : quels problèmes et comment (15 fiches, ligne 491)
- Se comporter pendant l'entretien (11 fiches, ligne 639)
- System design : ce qui est jugé et comment le préparer (16 fiches, ligne 753)
- Creuser le travail passé du candidat (drill down de Casey Muratori) (8 fiches, ligne 919)
- L'IA dans les entretiens et la triche (9 fiches, ligne 1003)

## À quoi servent les entretiens, et leurs limites

### Les entretiens servent à éviter les mauvaises embauches, pas à tester le métier

*Steve Huynh · critère*

Faute de pouvoir donner un vrai travail à faire en une heure, les entreprises utilisent des questions de substitution (proxy) et optimisent pour le moins de faux positifs : elles préfèrent écarter des gens qui auraient réussi plutôt que risquer une mauvaise embauche. Les compétences pour réussir au travail diffèrent de celles pour réussir l'entretien. Ne pas le prendre personnellement : se préparer à la réalité telle qu'elle est et jouer au jeu tel qu'il est.

> the purpose is to ensure that companies never hire a bad candidate even if that means filtering out people who would otherwise perform well

> the purpose is to ensure that companies never hire a bad candidate even if that means filtering out people who would otherwise perform well

Sources : [I Did 850 Tech Interviews For Amazon And I Learned This, 3:50](https://www.youtube.com/watch?v=Sb0p1-TGjmc&t=230s) ; [I Conducted 850 Tech Interviews For Amazon And This Is What I Learned, 3:59](https://www.youtube.com/watch?v=Xq0Fo0W4ttQ&t=239s)

### Les compétences d'entretien ne sont pas celles du poste

*Steve Huynh · opinion*

Le portail d'entrée ne ressemble pas au club : les questions LeetCode servent à entrer mais plus une fois en poste, où il faut prouver sa valeur autrement (NeetCode confirme qu'elles ne sont pas utiles au travail). Réussir les questions d'entretien ne rend pas meilleur ingénieur : le travail quotidien prend bien plus d'une heure, alors qu'on demande en entretien des problèmes compliqués, avec une astuce ou une intuition clé, résolubles vite. Steve n'a presque jamais utilisé la récursion et la programmation dynamique professionnellement, et inverser une liste chaînée ou un arbre binaire n'a rien à voir avec le quotidien. L'entretien de system design non plus : on ne conçoit pas le fil Twitter en 30 minutes avec un inconnu, cela demande bien plus d'efforts, de détails et de coordination.

> the clubhouse does not resemble the gate house.

> turns out that getting good at interview programming questions doesn't make you a better software engineer

> Does not resemble system design in the slightest.

Sources : [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 20:01](https://www.youtube.com/watch?v=LLUldqkvS6g&t=1201s) ; [I Try To Forget Everything And So Should You, 5:28](https://www.youtube.com/watch?v=UAzQZdttdsA&t=328s) ; [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 31:32](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1892s)

### Les entretiens reposent sur des substituts difficiles à imiter

*Steve Huynh · critère*

Faute de temps pour évaluer conception et leadership réels, on utilise des substituts : les algorithmes prouvent qu'on sait coder ; des histoires de grands systèmes construits et d'équipes menées prouvent la conception et le leadership.

> these proxy should be very difficult to imitate

Source : [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 3:17](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=197s)

### Les entretiens de code sélectionnent surtout l'intelligence brute et la ténacité

*Stefan Mai · critère*

Peu de questions LeetCode servent au travail, mais elles filtrent deux choses : l'intelligence brute et la volonté de travailler dur vers un but. Stefan pense que la combinaison code, design, comportemental arrive en bout de course.

> it's basically selecting on two things like raw intelligence

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 1:03:01](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3781s)

### L'entretien tech fait beaucoup d'erreurs sans être totalement cassé

*Stefan Mai · opinion*

Les entreprises continuent de croître et de concurrencer avec ; beaucoup de défauts persisteront. Les critiques du type « je n'utiliserai jamais ça au travail » se trompent sur le but de l'entretien.

> The tech process makes tons of mistakes. Yes.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 1:01:21](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3681s)

### Le processus d'entretien tech n'est pas idéal mais c'est un compromis rationnel qui passe à l'échelle

*Michael Novati · opinion*

Les grandes entreprises l'ont ajusté pour obtenir des résultats précis, pas parfaits, puis les évaluations de performance corrigent les erreurs de recrutement. Les essais d'une semaine sous contrat (Stripe au début) ne passaient pas à l'échelle et posaient des problèmes juridiques. Facebook a réduit les entretiens de code des stagiaires de deux à un : résultats similaires, 500 heures d'ingénieurs économisées pour 500 stagiaires.

> The interview process is like a rational process, especially at the big companies that has been fine-tuned over time

Source : [How Engineers Break Into The Top 1% | Michael Novati, 39:50](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2390s)

### Chez Amazon, passer de deux présélections téléphoniques à une n'a rien changé aux résultats

*Steve Huynh · anecdote*

Les résultats étaient indiscernables, mais la seconde doublait le travail et éliminait des gens qui auraient réussi, réduisant le vivier.

> we moved it down to one

Source : [How Engineers Break Into The Top 1% | Michael Novati, 40:55](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2455s)

### Les meilleurs intervieweurs choisissent environ 30 % mieux, les pires font pire que le hasard

*Steve Huynh · chiffre*

Steve rapporte les propos d'un Bar Raiser qui l'a formé : les meilleurs intervieweurs sont meilleurs d'environ 30 %, mais laissent quand même passer des gens qu'il ne faudrait pas et en refusent de bons. Les pires font moins bien qu'un tirage à pile ou face. Selon Steve, ni Amazon, ni Google, ni Meta n'ont résolu le problème du recrutement.

> And then they said that the worst interviewers were worse than random chance.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 27:45](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1665s)

### Un entretien mesure la compétence en programmation, pas la productivité future

*Casey Muratori · opinion*

Muratori pense pouvoir toujours déterminer si quelqu'un sait programmer, mais aucun entretien ne dit s'il sera productif chez vous. On voit s'il l'a été par le passé, pas s'il le restera. Il considère cette seconde moitié comme peut-être insoluble.

> I think that I can always do an interview that can tell whether someone knows a lot about programming. I do not think there is any way to tell whether they will be productive.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 28:49](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1729s)

### On tombe parfois sur un intervieweur non formé : ce n'est pas la norme

*Michael Novati · conseil*

Des candidats coachés sur la démarche et la communication reviennent en disant que leur intervieweur sortait de l'école depuis deux ans. Cela arrive et fausse le jeu, mais ce n'est pas le cas typique. Selon sa compréhension, Meta essaie de s'appuyer davantage sur ses ingénieurs les plus seniors pour les entretiens.

> you do get like the untrained interviewer sometimes, too. That throws a wrench in it.

Source : [How Engineers Break Into The Top 1% | Michael Novati, 47:02](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2822s)

### Steve a formé des milliers d'interviewers chez Amazon, sans que ça suffise

*Steve Huynh · anecdote*

Steve animait des sessions de 3 à 4 heures pour former à l'entretien technique, mais elles ne faisaient pas de bons interviewers. Le recrutement à grande échelle l'imposait.

> I trained thousands of interviewers on how to conduct technical interviews. It's not adequate.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 59:09](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3549s)

### Même après près de mille entretiens, Steve a parfois posé une question sans connaître la réponse optimale

*Steve Huynh · anecdote*

Il essaie de se corriger et souhaiterait un registre de questions où l'intervieweur devrait prouver qu'il sait les résoudre avant de les poser.

> I've done nearly a thousand interviews and every once in a while I'll, you know, I'll ask a question that I don't know the optimal answer to.

Source : [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 20:35](https://www.youtube.com/watch?v=LLUldqkvS6g&t=1235s)

## Ce qui est évalué, selon le niveau visé

### On peut avoir une offre avec de gros indices, et être rejeté en connaissant les réponses optimales

*Steve Huynh · critère*

Il a mené près de mille entretiens techniques chez Amazon. Chaque question (code, system design pour les plus seniors, comportemental) a un niveau de surface et une « question derrière la question », qui est ce qui est réellement évalué.

> it's possible to get an offer even though you needed big hints to clear the coding and system design questions?

Source : [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 1:04](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=64s)

### La plupart des conseils d'entretien visent les débutants

*Steve Huynh · opinion*

L'obsession des algorithmes se justifie pour un diplômé ou un sortant de bootcamp, pas pour viser senior, principal ou staff. Steve parle de plus de 800 entretiens techniques menés.

> it's all geared toward junior and entry level positions

Source : [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 0:36](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=36s)

### Pour senior et au-dessus, le code est nécessaire mais insuffisant

*Steve Huynh · critère*

L'entretien a trois niveaux à franchir : code, system design, leadership. On cherche des leaders capables de contribuer à de grands projets de plusieurs années. Répéter sans cesse le niveau 1 est une perte de temps.

> if you're interviewing for a senior principal role coding is necessary but not sufficient

Source : [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 3:49](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=229s)

### Répartir sa préparation selon le niveau visé

*Steve Huynh · méthode*

Sortie d'études ou bootcamp : 90 % code, 10 % comportemental. Peu d'expérience : 75 / 25. Expérimenté mais sous senior : 40 code, 20 design, 40 comportemental. Il ne faut pas négliger le code.

> recommend prepping 90 coding and 10 behavioral questions if you're coming straight out of school or a boot camp

Source : [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 10:30](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=630s)

### Senior : 30/30/40 ; principal : 20/40/40

*Steve Huynh · méthode*

Senior : 30 % code, 30 % design, 40 % leadership. Principal : 20 % code, 40 % design, 40 % leadership. Une fois le code jugé suffisant, tout se concentre sur le niveau réel de séniorité.

> for senior engineers the percentage i recommend is 30 code 30 design and forty percent leadership

Source : [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 11:04](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=664s)

### Les quatre dimensions d'évaluation au niveau senior

*Steve Huynh · critère*

Qualité de ce qu'on construit (craft), jugement (prendre les bonnes décisions), résolution de problèmes (venir à bout des obstacles difficiles) et communication (rendre compte de ce qu'on a fait). Chacune est notée : abaisse la barre, l'atteint ou la relève, puis vient la décision d'offre.

> craft, which is the quality of what it builds, judgment, which is whether it makes the right calls or not, problem solving

Source : [Can Devin Actually Do Senior-Engineer-Level Work?, 1:05](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=65s)

### Ce qui fait relever la barre en jugement : ne pas sacrifier la sécurité pour la vitesse

*Steve Huynh · critère*

Devin a fait le travail en plus que la sécurité exige, là où l'ingénieur type envisage au moins de rogner sur les bonnes pratiques. Il a aussi présenté les décisions avec assez de contexte, sans sur-ingénierie, grande crainte de Steve avec les agents.

> the typical engineer will at least entertain moving a bit faster by trading away best practices.

Source : [Can Devin Actually Do Senior-Engineer-Level Work?, 6:38](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=398s)

### Relever la barre en résolution de problèmes exige un problème vraiment ambigu

*Steve Huynh · critère*

Devin a corrigé tout ce qu'on lui a donné, mais tous les problèmes avaient une forme connue. Il obtient seulement « atteint la barre » faute de preuve sur un problème ambigu.

> that it solved a truly ambiguous problem

Source : [Can Devin Actually Do Senior-Engineer-Level Work?, 7:44](https://www.youtube.com/watch?v=XLTM3HCzg0o&t=464s)

### L'entretien de code évalue la démarche de résolution et l'organisation du code, pas la réponse finale

*Michael Novati · critère*

Le format vise à neutraliser les frameworks et langages pour comparer des candidats aux parcours différents. L'intervieweur calibré regarde comment vous pensez un problème simplifié et si vous organisez le code proprement. Il n'existe pas de liste secrète de questions qui dispenserait de cela.

> It's the thinking process of how you think about code and how you write code.

Source : [How Engineers Break Into The Top 1% | Michael Novati, 43:07](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2587s)

### Un intervieweur calibré ajoute des rebondissements pour sonder le jugement senior

*Michael Novati · critère, question*

Novati part d'un problème (par exemple sur les arbres) et ajoute des variantes pour voir votre aisance réelle et évaluer surtout ce qui est entre les lignes : comment vous raisonnez, de haut en bas ou bloc par bloc. En system design, il regarde si vous identifiez les frontières entre les composants (les boîtes) et savez redécouper et les reconnecter comme des Lego.

> can they identify the boundaries between boxes and reconnect them and reconfigure them like Legos?

> you're really like kind of testing for between the lines

Sources : [How Engineers Break Into The Top 1% | Michael Novati, 45:21](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2721s) ; [How Engineers Break Into The Top 1% | Michael Novati, 45:21](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2721s)

### Un bon intervieweur teste votre agilité quand les contraintes changent

*Steve Huynh · critère*

Steve cherchait à voir si le candidat peut déplacer son raisonnement quand le problème se décale un peu. Ce style ne passe pas à l'échelle : quand il faut embaucher des milliers de développeurs, beaucoup d'intervieweurs sont mal formés, et certains n'attendent qu'une seule réponse.

> Can you do the mental gymnastics that are necessary as constraints change as the problem slightly shifts?

Source : [How Engineers Break Into The Top 1% | Michael Novati, 45:54](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2754s)

### L'entretien en direct sert aussi à vérifier qu'on embauche la bonne personne

*Stefan Mai · critère*

Face aux risques de triche et de fuite des questions préparées, l'entretien est une vérification : on juge les capacités en regardant la personne travailler, ce qui ne se réduit pas au résultat.

> is a way to to sense and kind of a subjective assessment that you can make on someone's capabilities based on watching them work.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 8:52](https://www.youtube.com/watch?v=58mpmDJkFI8&t=532s)

### Apprendre quelque chose à l'intervieweur rend un entretien exceptionnel

*Steve Huynh ; Steve Huynh (nom déduit) · critère, conseil*

Ce qui fait passer un entretien de bon à exceptionnel est d'apprendre à l'intervieweur quelque chose sur un sujet qu'il connaît pourtant bien. Exemple : un candidat au poste d'ingénieur système (system development engineer) avait répondu à toutes les questions de code, puis enseigné à Steve beaucoup de choses sur les systèmes ; il a été embauché et a progressé très vite. Même chose pour le poste de responsable YouTube que Steve recrute ; c'est facile et peu probant si le recruteur ne connaît pas le domaine (la vente pour Steve).

> The thing that turns a good interview performance into an exceptional one is when you're able to teach the person that's interviewing you about a subject that they know deeply.

> The thing that turns a good interview performance into an exceptional one is when you're able to teach the person that's interviewing you

Sources : [I Coached a Ex-Microsoft Manager for His Netflix Interview, 26:28](https://www.youtube.com/watch?v=oNxRxSE_eog&t=1588s) ; ["Delivery Is the Currency of Trust" - How to Answer Mistake Questions, 0:00](https://www.youtube.com/watch?v=v84Hqh6y1Zs&t=0s)

## Planifier et doser sa préparation

### Préparer des entretiens en étant en poste est un travail à plein temps de plus

*Steve Huynh · opinion*

Il faut couvrir le code (Blind 75, Grind 75, NeetCode 150, des milliers de problèmes), le system design à partir de senior et les questions comportementales, sans savoir quand on est prêt. D'où la nécessité de choisir.

> preparing for interviews while you have a job is a full-time job on its

Source : [How To Prep For Tech Interviews While Working Full-Time, 0:32](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=32s)

### Vouloir être exhaustif mène à des puits sans fond en largeur et en profondeur

*Steve Huynh · opinion*

En largeur (ML, IA, Rust, frameworks, embarqué) comme en profondeur (on remonte de Dijkstra à la philosophie), il n'y a pas de limite naturelle.

> you're battling two things that can turn into rat holes breadth and depth

Source : [How To Prep For Tech Interviews While Working Full-Time, 2:44](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=164s)

### Préparer en ciblant ses faiblesses et en décidant ce qu'on ne préparera pas

*Steve Huynh · conseil*

Comme retoucher les traces de feutre au lieu de repeindre toute la maison : ne pas lire Designing Data-Intensive Applications de bout en bout ni faire LeetCode dans l'ordre des numéros. Le temps est la ressource rare.

> you need to be intentional about the things that you won't be preparing for just as much as the things that you need to prepare for

Source : [How To Prep For Tech Interviews While Working Full-Time, 2:12](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=132s)

### Consacrer 5 à 10 % du temps de préparation à planifier

*Steve Huynh · méthode*

Pour 3 mois (environ 90 jours), environ 5 jours pour cerner les priorités, découper en petits morceaux, fixer des jalons et anticiper les conflits d'agenda. Il parie davantage sur un candidat organisé à rebours que sur celui qui ne travaille que ses points faibles.

> I think it makes a ton of sense to spend a minimum of 5% and optimally 10% of your allotted time to prepare for interviews to dedicate towards planning

Source : [How To Prep For Tech Interviews While Working Full-Time, 9:52](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=592s)

### Planifier à rebours depuis la date des entretiens pour être au pic le bon jour

*Steve Huynh · méthode*

Comme un combattant avant la pesée : entourer sur un calendrier la date visée et remonter jusqu'à aujourd'hui, pratique courante chez Amazon. Planifier de gauche à droite (le plus gros point faible d'abord) ne garantit pas que tout soit prêt en même temps et finit en bachotage.

> working backwards from the date is is a very common Amazon practice and something that I highly recommend that you lean into

Source : [How To Prep For Tech Interviews While Working Full-Time, 8:47](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=527s)

### Laisser la préparation d'entretien dicter les fondamentaux à étudier

*Steve Huynh · méthode*

Commencez directement LeetCode ; quand un problème bloque (par exemple comparer deux solutions en complexité, ou la cohérence en system design), étudiez précisément ce point. Vouloir tout apprendre d'abord prend des années. Cela vaut mieux que lire DDIA d'un bout à l'autre.

> let the interview prep tell you what concepts you need to study

Source : [How To Find A Tech Job In An Impossible Market (ex-Amazon Principal Engineer), 9:24](https://www.youtube.com/watch?v=557a30Ss_44&t=564s)

### Algorithmes et structures de données : un filtre d'embauche à préparer sans en faire tout le métier

*Steve Huynh · conseil*

Beaucoup d'entreprises les utilisent pour les postes les mieux payés, en code en direct. C'est surtout un savoir livresque avec d'excellentes vidéos pour apprendre à résoudre vite ; ne pas surinvestir.

> don't over index on this stuff just because it's required to get a job

Source : [How I Would Learn To Code (If I Could Start Over), 6:35](https://www.youtube.com/watch?v=_LsreBQ4NF8&t=395s)

### Former un groupe d'étude avec entretiens blancs

*Incertain ; Maddy Zhang · méthode, conseil*

Préparer en poste est une tâche géante : la découper en sous-tâches la rend réaliste. S'entourer d'amis ou de collègues qui cherchent aussi un poste, organiser des séances d'étude et se faire passer des entretiens blancs. L'engagement envers quelqu'un force à tenir ses objectifs et rend la préparation moins solitaire.

> we would give each other mock interviews and that really helped maintain accountabilities. (Incertain)

> if I said said to a friend, I'm going to solve this and we're going to talk about it and I don't solve it, then I feel bad. (Maddy Zhang)

Sources : [How to Interview While Still Employed, 0:00](https://www.youtube.com/watch?v=3yaCq3HP5X0&t=0s) ; [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 23:39](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=1419s)

### Comment Steve est passé du support à développeur : étude, wiki interne, entretiens blancs

*Steve Huynh · méthode*

Sans LeetCode à l'époque, il a cherché des problèmes de code partout, les a résolus au tableau et dans un IDE pendant des heures, a fouillé le wiki interne d'Amazon pour connaître les types de questions et a forcé ses amis développeurs à lui faire passer des entretiens blancs. Résultat en 2007 : trois candidatures internes, trois offres.

> I forced my SD friends to give me mock interviews I interviewed for three developer roles internally at Amazon and got offers for all three

Source : [How Much I Made at Amazon in 18 Years (As a Principal Engineer), 5:31](https://www.youtube.com/watch?v=3gk93625r-o&t=331s)

### Une équipe en turbulence transformait une réunion en révision de system design

*Steve Huynh · anecdote*

Un ami de Steve avait planifié un point avec son groupe de travail qui servait en fait à étudier ensemble le system design ; son manager était invité mais n'est jamais venu, sinon il aurait vu la préparation aux entretiens à l'écran.

> he scheduled a sync with his working group that ended up just being them

Source : [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 24:44](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=1484s)

### Se lancer sans préparation a coûté cher à John

*John · anecdote*

John a fait 12 à 15 entretiens en presque un an. Sûr de retrouver vite un poste, il a commencé tout de suite, dont Amazon en premier, où il s'est fait « crucifier » : trop peu préparé en system design et en conception de classes (le casier Amazon). Il n'arrivait plus à sortir de cet échec, même sur les questions de management où il se pensait fort.

> I definitely wasn't interview ready.

Source : [I Coached a Ex-Microsoft Manager for His Netflix Interview, 22:04](https://www.youtube.com/watch?v=oNxRxSE_eog&t=1324s)

## S'entraîner en conditions réelles et garder ses compétences chaudes

### Passer de vrais entretiens plutôt qu'enchaîner les LeetCode seul

*Num · conseil*

Au lieu de viser un nombre de problèmes résolus en isolation, passer des entretiens réels. On y apprend à gérer le stress, à saisir les indices de l'intervieweur et à expliquer son raisonnement ; l'entretien est une compétence qui ne se maîtrise qu'en le pratiquant.

> interviewing is a skill you can only Master by doing more interviews

Source : [The Best Tech Career Advice For 2025 (From 15 Tech YouTubers), 4:25](https://www.youtube.com/watch?v=hQPrILnHlpQ&t=265s)

### Passer des entretiens dans des entreprises de second rang et des simulations avant les cibles

*Steve Huynh · méthode*

La meilleure façon de savoir si on est prêt est de passer de vrais entretiens : programmer des entreprises « tier 2 » avant l'événement principal, et des mocks quelques semaines avant, en étant déjà en forme pour ne pas les gaspiller.

> I think that the best way to know whether you're ready to interview is by actually doing interviews

Source : [How To Prep For Tech Interviews While Working Full-Time, 8:47](https://www.youtube.com/watch?v=-LBUjaNEHcs&t=527s)

### S'exposer au stress par paliers avant le vrai entretien

*Steve Huynh · méthode*

D'abord se filmer seul et se forcer à revoir la vidéo, puis des entretiens blancs avec amis ou collègues, puis des mocks payants. La nervosité ne disparaît jamais, mais elle ne doit pas être découverte le jour de l'entretien.

> You don't want to process high anxiety for the first time during the interview.

Source : [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 6:37](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=397s)

### Réviser un peu chaque jour pour exploiter la courbe de l'oubli

*Steve Huynh · méthode*

D'après la courbe d'Ebbinghaus, réapprendre ce qu'on a déjà appris coûte bien moins que partir de zéro, et se retient plus longtemps à mesure qu'on le revoit. Réserver chaque jour du temps pour revoir ce qu'on devrait déjà savoir : quelques exercices LeetCode au hasard, et un entretien blanc environ par mois avec des amis en recherche. Selon Steve, cet entretien des acquis coûte 5 à 10 % du temps d'apprentissage initial.

> it's important to set time away every day to review things that you should already know

> schedule a mock interview every month or so with some friends that are also unemployed

Sources : [Avoid Interview Atrophy At All Costs, 0:39](https://www.youtube.com/watch?v=OKMhTDvvIRw&t=39s) ; [If I Were Looking For A Tech Job In 2025 I'd Do This, 8:43](https://www.youtube.com/watch?v=fOnUAAUXC1E&t=523s)

### Ne pas laisser rouiller ses compétences d'entretien, en faisant passer des entretiens

*Steve Huynh · conseil*

Steve a fait 850 entretiens techniques chez Amazon, formé des milliers d'ingénieurs et est bar raiser. Un entretien coûte environ 2 h à 2 h 30 (questions, entretien, compte rendu, débrief), mais c'est un levier car il entretient d'autres compétences rares.

> I've done 850 technical interviews at Amazon I've taught thousands of Engineers how to conduct technical interviews

Source : [3 High-Leverage Career Skills (From a Principal At Amazon), 5:30](https://www.youtube.com/watch?v=wc9gBBybgLw&t=330s)

### Faire passer des entretiens ne prépare pas à en passer

*Steve Huynh · conseil*

Cela aide un peu (écoute), mais ne pas préparer, c'est se voir échouer en direct. Une fois à l'aise, faire des entretiens périodiquement suffit ; plus de 100 par an, comme Steve certaines années, devient une charge et n'est plus un levier.

> if you don't prepare for interviews properly you'll actively understand that you are tanking an interview

Source : [3 High-Leverage Career Skills (From a Principal At Amazon), 9:18](https://www.youtube.com/watch?v=wc9gBBybgLw&t=558s)

### Faire du LeetCode chaque matin sans chercher de poste était une erreur

*Steve Huynh · anecdote*

Intervieweur (plus de 850 entretiens techniques), il voulait poser des questions qu'il maîtrisait à fond, donner de bons indices et suivre ce que demandaient les autres entreprises ; il résolvait donc des problèmes chaque matin. C'est devenu une corvée qui lui prenait des ressources pour rien. Un peu de préparation sur quelques questions à l'approche d'un entretien aurait suffi.

> really all I needed was to do a bit of prep on a couple of questions when an interview was coming up

Source : [I Try To Forget Everything And So Should You, 6:01](https://www.youtube.com/watch?v=UAzQZdttdsA&t=361s)

### Un candidat très qualifié a raté tout son loop faute de préparation

*Steve Huynh · anecdote*

Steve s'attendait à un entretien facile : candidat recommandé, venant d'une entreprise respectée, même niveau et même pile technique. La personne avait quitté une grosse base de code bancale pour souffler 6 mois et voyager. Elle savait clairement coder mais n'avait rien préparé, ce qui se voyait dans tous les entretiens : elle a complètement échoué. Chez Amazon, tout SDE doit démontrer qu'il sait coder. Il faut garder ses compétences d'entretien chaudes même sans rappels, car il y a deux phases : obtenir l'entretien et le réussir.

> it was clear to me that this person knew had to code but he didn't spend any time preparing for the interview

> you have to keep your interviewing skills warm

Sources : [Avoid Interview Atrophy At All Costs, 0:00](https://www.youtube.com/watch?v=OKMhTDvvIRw&t=0s) ; [If I Were Looking For A Tech Job In 2025 I'd Do This, 8:11](https://www.youtube.com/watch?v=fOnUAAUXC1E&t=491s)

### Steve a raté un entretien interne faute de préparation

*Steve Huynh · anecdote*

Il y a dix ans, développeur senior très sûr de lui, fraîchement bar raiser, il voulait changer d'équipe et n'a pas préparé son entretien avec un senior principal, devenu distinguished engineer. Il a échoué lourdement et l'a su pendant l'entretien.

> just because you go to the gym regularly doesn't make you prepared for a bodybuilding competition

Source : [3 High-Leverage Career Skills (From a Principal At Amazon), 9:51](https://www.youtube.com/watch?v=wc9gBBybgLw&t=591s)

## Préparer le code : quels problèmes et comment

### Se préparer au code avec une liste structurée et commencer tout de suite

*Steve Huynh · méthode*

Pour un débutant : prendre un jeu de problèmes comme Grind 75 ou NeetCode 75, noter le nombre d'essais et la date de dernière résolution, et en faire un peu chaque jour. Ne pas attendre d'avoir fini un cours ou un livre d'algorithmique pour commencer : plus on tarde, plus la préparation s'allonge.

> track the number of times that you've attempted the problem and the last time that you solved it

Source : [How To Prep For An Interview (From an ex-Principal Engineer), 0:00](https://www.youtube.com/watch?v=Iuni7rj6OlQ&t=0s)

### Commencez : le volume compte, mais plafonne

*Steve Huynh · conseil*

Le nombre total de problèmes résolus compte, avec un plafond net : inutile de dépasser 500. L'important est de démarrer si vous êtes à zéro ; la médiane est déjà atteinte vers 300 problèmes.

> the total number of problems you solve matters but there's a clear ceiling so don't go over 500

Source : [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 1:39](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=99s)

### Comprendre en profondeur plutôt qu'enchaîner des centaines de problèmes

*Steve Huynh · conseil*

Il n'est pas nécessaire de résoudre tout LeetCode ; visez une compréhension profonde des problèmes plutôt que la course au nombre. Et rien de cela ne sert si vous n'obtenez pas de rappels ni d'entretiens.

> focus on understanding problems deeply rather than racing through hundreds of them

Source : [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 17:17](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=1037s)

### Préparer le code : concepts et motifs plutôt que du LeetCode à l'aveugle

*Steve Huynh · méthode*

Maîtriser les concepts fondamentaux et reconnaître les motifs. Pendant l'entretien, penser à voix haute, dire ce qu'on sait et accueillir les indices permet de synthétiser la solution sur place.

> receptive to hints is the critical skill that you want to focus on.

Source : [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 3:16](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=196s)

### Les questions LeetCode reposent sur des patterns qu'il faut apprendre avant de pouvoir jouer

*NeetCode · conseil*

Sans connaître le pattern applicable, on échoue, même si un peu de créativité sert parfois. Il faut donc d'abord apprendre tous les patterns. Il reconnaît que ce n'est pas forcément la meilleure façon de recruter.

> if you don't know the pattern, well then you're not going to do well at it.

Source : [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 18:56](https://www.youtube.com/watch?v=LLUldqkvS6g&t=1136s)

### Mélanger les difficultés et vraiment comprendre les solutions

*Maddy Zhang · méthode*

Faites un mélange d'easy, medium et hard. Bloqué, ne vous contentez pas de regarder la réponse : lisez-la, comprenez-la, retapez-la et exécutez-la. Sinon une variante du même problème vous bloque à nouveau, comme il lui est arrivé.

> if you get stuck, don't just look at the answer. Actually read the answer, understand it, type it out yourself and run it

Source : [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 21:26](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=1286s)

### Continuer à faire du LeetCode

*Maddy Zhang · conseil*

C'est un mal nécessaire. Certaines entreprises comme Meta testent des entretiens avec assistant IA ; pour ceux-là, elle conseille de s'entraîner à coder avec des LLM, sans pouvoir en dire beaucoup.

> definitely still grind le code. I know no one really likes it, but it's a necessary evil.

Source : [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 20:52](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=1252s)

### Les ingénieurs en FAANG ont davantage travaillé les problèmes difficiles

*Steve Huynh · chiffre*

Steve cite une étude d'interviewing.io : ceux qui se concentraient sur les problèmes hard étaient bien plus souvent en FAANG que ceux qui avaient résolu des centaines de medium. C'est vrai même si les entreprises posent surtout des easy et des medium. L'étude croise plus de 100 000 entretiens techniques avec les profils LeetCode et LinkedIn de plus de 700 personnes.

> Engineers who focused on hard problems were much more likely to work at Fang companies than those who solved hundreds of medium ones

Source : [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 0:32](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=32s)

### 135 problèmes hard sur 210 valent 690 problèmes surtout medium

*Steve Huynh · chiffre*

Exemple hypothétique tiré des données : Alex a résolu 690 problèmes dont 630 medium, Cara 210 dont 135 hard, et ils auraient à peu près la même performance en entretien. Les hard obligent à combiner plusieurs techniques (programmation dynamique avec fenêtre glissante, parcours d'arbre avec sommes préfixes), alors que les autres testent souvent une seule idée. La difficulté compte bien plus que le nombre.

> according to the data these two would likely perform exactly the same in their interviews

Source : [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 2:46](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=166s)

### Choisir ses problèmes hard selon trois critères

*Steve Huynh · méthode*

Prendre des problèmes au taux de réussite correct (donc faisables), qui reviennent souvent en vrais entretiens, et qui admettent plusieurs approches pour les attaquer sous différents angles. Ceux qui reposent sur une astuce précise rapportent peu.

> have multiple valid solution approaches so you can tackle

Source : [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 3:54](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=234s)

### Les concours de programmation ne sont utiles que si vous les aimez

*Steve Huynh · conseil*

Aucune corrélation n'a été trouvée entre la performance en concours et l'embauche dans les grandes entreprises. Le concours optimise la vitesse et la solution parfaite sous pression ; votre temps est mieux utilisé ailleurs pour préparer un entretien.

> there was no correlation between contest performance and getting jobs at top tech companies

Source : [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 3:20](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=200s)

### Liste courte de problèmes « couteaux suisses » à préparer

*Steve Huynh · méthode*

Après Longest Increasing Path : Trapping Rain Water (deux pointeurs, programmation dynamique, pile), The Skyline Problem (diviser pour régner, BIT, tas), Word Break II (de la programmation dynamique aux tries) et Smallest Range Covering Elements from K Lists (fenêtre glissante et tas). Chacun fait travailler plusieurs outils utiles en entretien.

Source : [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 12:18](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=738s)

### Le hard le plus accessible : Reverse Nodes in k-Group

*Steve Huynh · exemple*

Il s'agit d'inverser une liste chaînée par groupes de k. Qui sait inverser une liste simple (un easy classique) a fait 80 % du chemin ; il reste à n'inverser que k nœuds à la fois et à garder les liens entre groupes. Amazon, Meta et Google l'aiment parce qu'il teste l'adaptation d'une compétence de base à un cas un peu plus complexe, comme au quotidien.

> if you can reverse a simple link list a classic easy problem you're 80% of the way there

Source : [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 7:16](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=436s)

### Problème le plus rentable à préparer : Longest Increasing Path in a Matrix

*Steve Huynh · exemple*

On cherche le plus long chemin strictement croissant dans une grille. On pense d'abord DFS, puis on voit qu'il faut de la programmation dynamique, et que c'est un graphe déguisé (tri topologique possible). Il combine huit concepts, a 54 % de réussite et a été posé par Amazon, Meta et Google dans les 6 derniers mois.

> you need dynamic programming because you're solving the same sub problems repeatedly

Source : [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 11:44](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=704s)

### Le hard le plus redoutable réellement posé : partitionner un tableau pour minimiser la différence

*Steve Huynh · exemple*

Il faut couper un tableau de taille paire en deux moitiés égales dont les sommes diffèrent le moins possible ; la force brute est impraticable et il faut combiner recherche binaire, programmation dynamique et manipulation de bits. Taux de réussite de 21 %, posé par Google, Meta et Amazon. Suivent Regular Expression Matching, Reverse Pairs, Median of Two Sorted Arrays et Max Points on a Line.

Source : [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 14:01](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=841s)

## Se comporter pendant l'entretien

### En entretien, la communication et la démarche comptent plus que la vitesse

*Steve Huynh · critère*

Un très bon entretien peut commencer par 15 minutes à réfléchir et discuter l'approche avant d'écrire la moindre ligne, ce qui serait un désastre en concours. La communication et la façon de résoudre le problème pèsent beaucoup plus que la vitesse brute de codage.

> in an interview communication and problem solving approaches matter much more than raw coding speed

Source : [I Found The HARDEST LeetCode Question (79% FAILURE RATE), 3:54](https://www.youtube.com/watch?v=0XUzt0D3xMw&t=234s)

### Coding : la vraie question est « cette personne sait-elle résoudre des problèmes ? »

*Steve Huynh · critère*

Une solution optimale sortie en 3 minutes en silence montre seulement un surentraînement. Il vaut mieux raisonner à voix haute, de la force brute (trier, n log n) vers la table de hachage linéaire puis le calcul courant sans mémoire linéaire, même quand on connaît la réponse. Cela permet de réussir sans connaître la réponse au départ.

> the question behind the question for coding is, is this person a good problem solver?

Source : [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 2:10](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=130s)

### Toujours penser à voix haute, dans les trois types d'entretiens

*Steve Huynh · conseil*

Cela maximise la chance de recevoir un petit indice décisif en code, permet une vraie conversation en system design même en terrain inconnu, et montre son raisonnement en comportemental. L'ajouter explicitement à sa préparation.

> If you can think out loud, this maximizes your luck surface area.

Source : [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 17:42](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=1062s)

### Lisez et suivez les documents de préparation du recruteur

*Steve Huynh · conseil*

Les recruteurs donnent guides, vidéos, articles et parfois les questions elles-mêmes (par exemple trier LeetCode par questions de Meta des 3 derniers mois). Un client qui avait survolé le document de LinkedIn a découvert que les exemples étaient exactement les questions posées. Ne révisez pas au hasard.

> They are telling you what's going to be in the interview. Listen to them.

Source : [7 Mistakes Every Candidate Makes (From an Amazon Bar Raiser), 3:53](https://www.youtube.com/watch?v=HXFX9yrenzQ&t=233s)

### En system design, écouter l'intervieweur et se laisser guider

*Steve Huynh · conseil*

La question n'est pas de concevoir un système qui prendrait des mois : l'intervieweur veut une conversation intéressante sur les sujets qu'il a choisis pour vous jauger.

> make sure to listen to what the interviewer is saying and let them guide you through their questioning

Source : [I Conducted 850 Tech Interviews For Amazon And This Is What I Learned, 5:18](https://www.youtube.com/watch?v=Xq0Fo0W4ttQ&t=318s)

### Ne dites jamais « j'ai déjà vu cette question »

*Steve Huynh · conseil*

On brise le cadre de l'entretien : soit l'intervieweur attend une réponse parfaite, soit il choisit une question plus dure non préparée. Beaucoup de questions célèbres ne sont que la première moitié, avec une contrainte ou un changement d'échelle prévus ensuite. En conception de système, le dire n'apporte rien : suivez la direction de l'intervieweur.

> You want to be honest and demonstrate that you're a person with integrity.

Source : [7 Mistakes Every Candidate Makes (From an Amazon Bar Raiser), 0:32](https://www.youtube.com/watch?v=HXFX9yrenzQ&t=32s)

### Montrez votre préparation au lieu de l'annoncer

*Steve Huynh · exemple*

Sur l'inversion d'une liste chaînée, dites : « je peux le faire de trois façons : avec une pile, en récursion avec pile implicite, ou en place sans mémoire supplémentaire ; laquelle voulez-vous voir ? ». L'intervieweur voit que vous maîtrisez et demande en général la solution optimale.

> Don't tell them that you've prepared. Show them.

Source : [7 Mistakes Every Candidate Makes (From an Amazon Bar Raiser), 1:38](https://www.youtube.com/watch?v=HXFX9yrenzQ&t=98s)

### Préparer une question technique pointue pour « Avez-vous des questions ? »

*Steve Huynh · méthode*

Trouver un billet ou une vidéo de l'entreprise lié à l'organisation visée, dire qu'on l'a trouvé intéressant, puis interroger la personne la plus technique du panel sur un aspect précis, survolé ou délicat. Cela signale le bias for action, la compréhension technique et la capacité à formuler une question impressionnante.

> ask a question about a specific aspect of it that you're curious about that was maybe glossed over or maybe is sensitive

Source : [I Coached a Ex-Microsoft Manager for His Netflix Interview, 28:06](https://www.youtube.com/watch?v=oNxRxSE_eog&t=1686s)

### Il a raté un system design sur un système qu'il avait lui-même construit

*Steve Huynh · anecdote*

Interrogé sur un système qu'il avait construit et dans le domaine duquel il avait déposé des brevets, Steve a parlé de la réalité de la mise en production alors que l'intervieweur voulait aller ailleurs, et a échoué. L'intervieweur cherche une conversation sur les sujets qu'il choisit : écouter et se laisser guider.

> I'm trying to have an interesting conversation about some of the topics I want to talk about to size you up

> I bombed that question that I should have crushed

Sources : [I Did 850 Tech Interviews For Amazon And I Learned This, 4:56](https://www.youtube.com/watch?v=Sb0p1-TGjmc&t=296s) ; [I Conducted 850 Tech Interviews For Amazon And This Is What I Learned, 4:38](https://www.youtube.com/watch?v=Xq0Fo0W4ttQ&t=278s)

### Les entretiens ont des imprévus : garder une bonne attitude

*Maddy Zhang · anecdote*

Un intervieweur d'astreinte a interrompu son entretien de code pour un incident majeur ; elle a plaisanté en disant qu'au moins elle n'utilisait pas leur modèle pour tricher, et elle a réussi. Un autre a disparu après une coupure de courant : après 20 minutes d'attente elle a écrit au recruteur et l'entretien a été replanifié.

> least you know, I'm not using your model to cheat on this interview.

Source : [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 14:53](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=893s)

### Diagnostiquer par dichotomie et un seul changement à la fois

*Steve Huynh · méthode*

Les meilleurs en appel d'incident font une recherche binaire, en coupant l'espace de recherche en deux à chaque itération. Deux correctifs simultanés empêchent de savoir lequel a marché, voire si cela s'est résolu seul.

> they made one change at a time because if you do two fixes at once and it works, now you don't know which one fixed it

Source : [If You're Worried About Layoffs in 2027, Watch This, 6:42](https://www.youtube.com/watch?v=7jKH8ROESz0&t=402s)

## System design : ce qui est jugé et comment le préparer

### Un entretien de system design est une discussion de conception, pas la conception réelle du système

*Steve Huynh · critère*

Concevoir Instagram, Amazon, Prime Video ou un fil Twitter qu'on mettrait en production est impossible en 30 à 45 minutes (des centaines de personnes, des années d'évolution) et il n'y a pas de bonne réponse. La vraie question est « cette personne pourrait-elle contribuer à notre conception ? » : on évalue la capacité à mener une discussion solide et utile sur des systèmes existants, la qualité de la conversation (écoute active, esprit critique, apport). Aucun manuel crédible ne couvre vraiment l'ingénierie des grandes entreprises, au-delà de livres comme DDIA. Sur un désaccord, on vérifie surtout que les divergences ne tournent pas à la bagarre. Même en code, on peut réussir sans trouver tout de suite la solution optimale.

> The real right answer is that you convince the other person that you've got the system design chops

> the mental model for me when I was doing all of the system design interviews was can we have a useful conversation

> The underlying question is, do I believe that this person could make a contribution to our systems design?

Sources : [7 Mistakes Every Candidate Makes (From an Amazon Bar Raiser), 11:35](https://www.youtube.com/watch?v=HXFX9yrenzQ&t=695s) ; [How Engineers Break Into The Top 1% | Michael Novati, 48:10](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2890s) ; [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 12:10](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=730s)

### Les questions de system design sont des questions comportementales déguisées

*Steve Huynh · critère*

« Comment concevrais-tu le fil Facebook ? » sonde si vous avez déjà bâti de tels systèmes. Les relances viennent : passage à des millions ou milliards d'utilisateurs, disponibilité et résilience, latence avec des données mondiales. Sans expérience, cela se voit ; on ne l'apprend pas comme un problème de code.

> system design questions on the surface look like situational questions but in reality they are veiled behavioral

Source : [Most Tech Interview Prep is GARBAGE. (From a Principal Engineer at Amazon), 4:57](https://www.youtube.com/watch?v=0Z9RW_hhUT4&t=297s)

### En system design il n'y a pas de bonne réponse, que des compromis

*Stefan Mai · conseil*

Beaucoup d'ingénieurs sont mal à l'aise hors du binaire juste ou faux : le design relève du goût et du jugement. L'accepter est la première étape. La lecture remplace une partie de l'expérience, mais pas tout (une fuite mémoire en production s'intériorise autrement).

> It's all trade-offs. There is really no optimal and I think that is maybe the first step to learning system design.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 52:36](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3156s)

### L'entretien de system design est un diagnostic, pas le travail réel

*Stefan Mai · critère*

Il cherche un signal corrélé à l'efficacité : cadrer les exigences, poser une architecture de haut niveau, plonger dans des parties, peser les compromis. Les vrais arbitrages durs demandent des jours et des benchmarks, qu'on ne voit pas en 45 minutes.

> a signal that tries to correlate with whether you'd be effective on the job.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 56:26](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3386s)

### En system design, on juge les arbitrages et le raisonnement, pas seulement la solution

*Stefan Mai · critère*

L'évaluation ne porte pas que sur une solution jugée correcte : elle porte sur les compromis faits en chemin et sur la façon de penser du candidat. Ces jugements restent subjectifs et difficiles à structurer.

> It's about all the trade-offs that they came in on the way there.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 9:24](https://www.youtube.com/watch?v=58mpmDJkFI8&t=564s)

### Le system design sert aussi de test subjectif par un ingénieur senior

*Stefan Mai · critère*

Il y a une grille, mais aussi une grande part subjective : un ingénieur plus expérimenté juge si le candidat est « assez bon ». C'est important, car embaucher des gens que l'équipe n'estime pas fait se fissurer l'organisation.

> there is a huge subjective factor which is just basically you know someone else saying is this engineer you know

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 1:03:34](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3814s)

### Au-delà de senior ou staff débutant, on s'appuie sur la rétrospective de projet

*Stefan Mai · critère*

Le system design classique plafonne vers le niveau senior, voire début staff. Pour les niveaux plus élevés, on demande de raconter un système réellement construit, avec les décisions, la démarche et les contraintes. Ces entretiens exigent un interviewer assez compétent pour juger.

> go tell me about a system that you actually built like let's really dive into the decisions that you made

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 57:30](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3450s)

### Un schéma fait d'icônes AWS reliées par des traits n'est pas une conception de système

*Steve Huynh · critère*

Steve raconte qu'un de ses agacements chez les SDE 1 et 2 était de recevoir comme « system design » des briques AWS assemblées comme des Lego. Ce qu'il attend, c'est la conception elle-même, pas un assemblage de services.

> like all these SD ones and twos coming in is like, here's my system design and it was just like a bunch of AWS icons with lines between them

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 8:54](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=534s)

### Déroulé d'un entretien de system design

*Steve Huynh · méthode*

1) Clarifier le besoin et recueillir exigences fonctionnelles et non fonctionnelles, sans quoi l'interviewer conclut qu'on construit sans réfléchir au problème. 2) Définir les entités principales et des API sensées. 3) Proposer une architecture de haut niveau qui tient. 4) Suivre l'interviewer dans les approfondissements (passage à l'échelle, cas délicat, extensibilité).

> does this person clarify what I mean and gather both functional and non-functional requirements.

Source : [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 12:44](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=764s)

### Design Ticketmaster : comment garantir des sièges côte à côte ?

*Steve Huynh · question*

Après entités (client, billet, événement), recherche et transaction, il creusait un point délicat : quatre billets achetés pour un concert à places assignées doivent être voisins, comment le modéliser ? Il ne cherchait pas la solution d'Amazon (il a dirigé son offre billetterie) mais une discussion utile. Les pires candidats détournaient vers un sujet préparé ou cherchaient un piège.

> The candidates that did the worst were the ones that tried to steer the conversation away to something that they had prepared for

Source : [The Best Interview Advice You Never Got (from ex-Amazon Principal Engineer), 14:25](https://www.youtube.com/watch?v=l7JHKa_Qocw&t=865s)

### Et si tu avais 10 000 fois plus de données ?

*Christophe Bisciglia · question*

En entretien de jeunes diplômés chez Google, après un exercice d'algorithmique, il relançait avec 10 000 fois plus de données, où tout casserait. La relance teste la capacité à raisonner à grande échelle, ce que les études de premier cycle n'enseignaient pas.

> what would you do if you had 10,000 times as much data and just everything would break down

Source : [Should You Leave Big Tech or Ride It Out? | Christophe Bisciglia, 5:36](https://www.youtube.com/watch?v=efC1_kSIGhA&t=336s)

### Préparer le system design en construisant des systèmes

*Steve Huynh · conseil*

Sans expérience de conception, on peut réussir avec quelques livres et la compréhension de systèmes existants, mais les réponses restent scolaires. Les meilleures conversations viennent de l'expérience : savoir pourquoi faire un choix plutôt qu'un autre, parfois parce que ça vous a explosé à la figure. Chercher dans son poste actuel à contribuer à la conception.

> the best way to prepare for a system design interview is to actually build a bunch of systems

Source : [HOW OLD ARE YOU?!, 6:05](https://www.youtube.com/watch?v=MHdPt46R6ec&t=365s)

### Apprendre le system design à rebours depuis le système à construire

*Stefan Mai · méthode*

Plutôt que de partir de briques comme le consistent hashing en espérant savoir bâtir WhatsApp, partir du besoin (un système de chat à grande échelle) et se demander quelles intuitions et quels motifs éprouvés mobiliser. Exemple de motif : pour un classement, enregistrer, agréger hors ligne, servir depuis un cache.

> we instead walk backwards from all right we need to build a large scale chat system like what should your intuition be here

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 54:49](https://www.youtube.com/watch?v=58mpmDJkFI8&t=3289s)

### S'exposer à des paradigmes absents de son quotidien pour le system design

*Arjay McCandless · conseil*

Chez Amazon, tout ce qu'il faisait était du CRUD avec API Gateway, Lambda et DynamoDB, sans jamais toucher Kafka et rarement SQS. Il recommande aussi LeetCode et Hello Interview pour aller en profondeur.

> Never exposed to things like Kafka.

Source : [A Month of Dev Work in 90 Minutes With Arjay McCandless, 1:18:00](https://www.youtube.com/watch?v=hOYzvUQKq8s&t=4680s)

### System design pour les niveaux intermédiaires et au-delà : deux ressources

*Maddy Zhang · conseil*

Elle recommande la chaîne Hello Interview, qui montre ce qui passe au niveau mid, senior ou staff, et « Grokking the System Design Interview » pour les fondamentaux et les cas classiques.

> they give you, oh, this is passing for a mid-level candidate or for a senior candidate or for a staff candidate.

Source : [Why Even Google Engineers Are Relearning Everything | Maddy Zhang, 21:59](https://www.youtube.com/watch?v=7FKNmNYAP-4&t=1319s)

### Comment John a comblé ses lacunes techniques

*John · anecdote*

Chez Anduril, un entretien de conception de classes (écrire une classe qui transfère un fichier vers le cloud) a révélé une faiblesse. Il s'est fait aider par un pair chez Netflix qui coache, puis s'est tourné vers l'ingénierie IA (piste AI engineering de ByteByteGo, communautés MLOps) et s'est mis à coder et construire, ce qui lui donnait plus de confiance que LeetCode. Il travaille maintenant avec une jeune startup.

> I just started getting my hands on on code

Source : [I Coached a Ex-Microsoft Manager for His Netflix Interview, 24:15](https://www.youtube.com/watch?v=oNxRxSE_eog&t=1455s)

## Creuser le travail passé du candidat (drill down de Casey Muratori)

### Le « drill down » : faire enseigner au candidat son propre code, sur un sujet choisi par l'intervieweur

*Casey Muratori · méthode*

Méthode apprise de Chris Hecker : discuter, lire le CV, désigner soi-même un travail passé du candidat (pour qu'il ne puisse pas amener son sujet préparé, tout en restant sur quelque chose qu'il a réellement fait), descendre jusqu'à un détail d'implémentation littéral et lui demander de vous l'enseigner. Un bon programmeur y arrive toujours, un faible non, et Muratori dit ne l'avoir jamais vue échouer. Elle fonctionne mieux quand l'intervieweur est du même domaine et peut orienter vers ce qu'il connaît.

> you go all the way down to a literal implementation detail and you make them teach you that thing.

> You narrow in on something of your choosing so that they don't really have the ability to pick it.

Sources : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 29:54](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1794s) ; [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 29:54](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1794s)

### Pendant le drill down, l'intervieweur joue l'ignorant sans piéger

*Casey Muratori · méthode*

Il fait enseigner des choses qu'il sait parfois déjà : il ne cherche pas à induire en erreur, mais ne souffle aucune réponse et laisse le candidat faire le travail. Un candidat à l'aise pour discuter technique avec lui est la condition du bon entretien.

> I do already know. So I don't I I'm acting dumb in this.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 32:08](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1928s)

### Interroger sur le travail du candidat pour le mettre en terrain sûr, puis ajouter des contraintes

*Casey Muratori · méthode*

Partir d'un code que la personne a écrit la met à l'aise et la fait raisonner comme au travail, au lieu de la tester sur un exercice mémorisé ou jamais vu. Si elle ne comprend pas son propre code, c'est déjà une information forte. Ensuite viennent les balles courbes, par exemple : et s'il fallait le faire en 30 millisecondes, ou sans tel composant ?

> If you focus on something the person has done, it's coming from a place of comfort already.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 32:41](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1961s)

### Ne pas comprendre le code qu'on a écrit est un signal très fort

*Casey Muratori · critère*

Un bon programmeur se souvient de comment il a fait les choses, même 30 ans plus tard, avec quelques imprécisions. S'il ne comprend pas son propre code, Muratori conclut qu'il ne s'agit probablement pas de la bonne personne. Les exercices appris par cœur, eux, ne l'aident pas à juger.

> this code that they worked on, that they wrote and they don't understand it, that's already very good information to me

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 32:41](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=1961s)

### Le drill down marche mieux entre gens du même domaine

*Casey Muratori · critère*

Un intervieweur du domaine connaît les difficultés typiques et peut orienter la discussion pour vérifier que le candidat les connaît. Hors domaine, comme lui face à une billetterie, il suit ce qui paraît intéressant et cela fonctionne encore, moins bien. En pratique on recrute généralement dans sa propre discipline.

> it still kind of works but it works better if you and and you always presumably would be interviewing someone in the similar

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 40:55](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2455s)

### Question de drill down : « Quelle partie de ce code avez-vous écrite, et comment était-elle structurée ? »

*Casey Muratori · question*

Après « parle-moi de code que tu as écrit toi-même », il enchaîne : quel back-end, quel langage, quelle partie exactement, comment le programme était structuré, puis quel type de requête arrive et comment l'objet client est obtenu. Il cherche à voir si le candidat peut descendre indéfiniment dans les détails. La version longue ferait parcourir tout le système, par exemple le verrouillage des billets sur plusieurs machines.

> walk me through kind of like roughly how that was structured this this Java program that that's handling these tickets

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 36:29](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2189s)

### Creuser jusqu'au problème dur : « les billets doivent être verrouillés sur plusieurs machines »

*Casey Muratori · question*

La version complète de son entretien fait parcourir tout le système et pousse vers la difficulté, ici le verrouillage des sièges avec plusieurs serveurs, en relançant encore et encore. Si le candidat continue à répondre en profondeur, il est manifestement assez compétent pour le travail ; on le voit très vite.

> you have multiple machines and the tickets need to be locked, right?

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 38:09](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2289s)

### Exemple de réponse de Steve sur une billetterie : réservation en deux étapes et fragmentation des sièges

*Steve Huynh · exemple*

Sur un clone de Ticketmaster en Java découpé en services web, il explique les grosses mises en vente où le trafic culmine à l'ouverture et où on ne peut pas vendre deux fois un siège : une recherche verrouille les billets (« encumber »), le client a 15 minutes pour payer, puis le minuteur les remet en vente. Il ajoute le problème des sièges isolés invendables, proche de la fragmentation mémoire de malloc, non résolu en général. La réponse est bonne parce qu'elle donne les contraintes, le mécanisme et un problème difficile précis.

> You would search and encumber these tickets >> and then you had a lock on them basically.

Source : [What Big Tech Still Gets WRONG about Great Programmers | Casey Muratori, 37:03](https://www.youtube.com/watch?v=gZ2V5VtwrCw&t=2223s)

## L'IA dans les entretiens et la triche

### L'IA ne change presque rien à une préparation d'entretien bien faite

*Michael Novati · conseil*

Sa cofondatrice a présenté la même diapo pour préparer les entretiens avant et après l'IA, seul le titre changeait. La préparation mentale, la communication, la réflexion et la façon de parler du problème restent identiques.

> not not much has actually changed before and after AI if you're preparing properly for interviews.

Source : [How Engineers Break Into The Top 1% | Michael Novati, 44:14](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2654s)

### Face à la triche par IA : retour au tableau blanc ou IA autorisée avec une barre bien plus haute

*Steve Huynh ; Steve Huynh (nom déduit) · opinion*

La triche avec GPT s'est généralisée, y compris aux entretiens de code. Deux réponses possibles : faire revenir les candidats sur place devant un tableau blanc, ou autoriser explicitement l'IA, relever fortement l'exigence et évaluer les 5 ou 10 % qu'elle ne sait pas faire.

> fly people in for the interview

> They're just going to go back and do what they used to do, which is fly people in for the interview and then give them a whiteboard.

Sources : [How NeetCode Turned Two Months of Hell at Amazon Into a Million-Dollar Business, 30:03](https://www.youtube.com/watch?v=LLUldqkvS6g&t=1803s) ; [How AI is Reshaping Technical Interviews, 0:00](https://www.youtube.com/watch?v=vjMJjIzowpI&t=0s)

### À quoi ressemble un entretien de code avec IA

*Stefan Mai · méthode*

On est placé dans une base de code à plusieurs fichiers, plus réaliste qu'un problème type Two Sum mais plus petite qu'en entreprise, avec un panneau de chat IA. L'interviewer enchaîne des questions (en général 3 ou 4 sont traitées) : explorer le code, corriger des bugs, ajouter des fonctions, discuter la conception et la scalabilité. La qualité compte, car le code généré fonctionne souvent mais ne tient pas dans la durée.

> Candidates usually make it through three or four of these questions.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 4:28](https://www.youtube.com/watch?v=58mpmDJkFI8&t=268s)

### Avec l'IA, l'échec typique est de tout déléguer sans examen critique

*Stefan Mai · critère*

Les interviewers regardent surtout les résultats : le code fonctionne-t-il, le candidat comprend-il ce qui se passe. L'échec fréquent est de laisser l'IA tout faire sans relire ni comprendre. Peu d'entreprises savent évaluer la qualité des prompts, leurs grilles portent plutôt sur l'usage (utilisation, surutilisation) et les sorties.

> they're just, you know, getting the AI to do everything, but they're not critically examining what's going on.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 7:13](https://www.youtube.com/watch?v=58mpmDJkFI8&t=433s)

### Dans ces nouveaux entretiens, la mémorisation de motifs LeetCode pèse moins

*Stefan Mai · critère*

Les structures de données et algorithmes restent présents, mais on attend moins de reconnaître « fenêtre glissante » ou « programmation dynamique », que l'IA sait faire. L'accent est mis sur construire une fonctionnalité et trouver seul l'étape suivante.

> the problems do have data structures and algorithms like data structures and algorithms are still there I think there's less emphasis on kind of memorizing

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 11:02](https://www.youtube.com/watch?v=58mpmDJkFI8&t=662s)

### Les entretiens de code avec IA n'ont pas encore de critères clairs

*Stefan Mai · critère*

Chez Meta, les entretiens de code avec IA sont largement déployés, mais candidats et interviewers ne savent pas bien comment les évaluer. Finir le problème peut dépendre d'un prompt chanceux, et certains réussissent sans utiliser l'IA du tout.

> So whether they finished the problem may be related to whether they stumbled into the right prompt.

Source : [Tech Interview Expert: AI Isn’t Killing Careers, But THIS is, 2:51](https://www.youtube.com/watch?v=58mpmDJkFI8&t=171s)

### Meta ajoute un entretien de code assisté par IA, avec du code de départ volumineux

*Michael Novati · conseil*

Selon Novati, en complément partiel du tableau blanc classique, le candidat reçoit un pad de code, des LLM simples et beaucoup de code de départ, qu'il doit explorer puis étendre avec des fonctionnalités. Meta devrait calibrer ces questions avant de généraliser. D'autres entreprises suivront probablement.

> you have access to simple LLMs and much larger amounts of starter code that you likely need an LM to help navigate and then adding features

Source : [How Engineers Break Into The Top 1% | Michael Novati, 49:50](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2990s)

### Le format des entretiens avec IA reste très variable : se renseigner sur le type d'exercice

*Michael Novati · conseil*

Un fichier façon LeetCode avec un peu d'IA, quelques classes d'un jeu de plateau à modéliser ou une base de code où ajouter une fonctionnalité donnent des expériences très différentes. Novati n'avait pas encore d'information concrète, sinon que ce sera plus pratique avec plus de code de départ.

> There's a huge spectrum of coding

Source : [How Engineers Break Into The Top 1% | Michael Novati, 53:09](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=3189s)

### « Concrètement, comment Meta utilise-t-il l'IA en entretien ? »

*Steve Huynh · question*

Steve demande la forme pratique du changement, puis si c'est durable ou un essai qui sera abandonné. Il lit la nouveauté comme une expérimentation plutôt que comme une bascule acquise de toute l'industrie.

Source : [How Engineers Break Into The Top 1% | Michael Novati, 49:16](https://www.youtube.com/watch?v=S9ioPP-n-iI&t=2956s)

