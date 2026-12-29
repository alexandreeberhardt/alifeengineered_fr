# Contrat : base de connaissances A Life Engineered

## 1. La demande, mot pour mot (2026-12-24)

Contexte, premier message (travail déjà livré, les transcriptions) :
> sans utiliser de sous agents, recupère les transcriptions de toutes les vidéos accessibles de "a life engineered"
> cherche la bonne façon de le faire, tu peux utiliser ardia
> ensuite, fais un fichier index avec le lien de chaque vidéo, et un fichier txt ou md par video, avec la transcription

Demande actuelle :
> ok parfait
> avec les textes, je veux faire une base de conaissance dans laquelle un skill qui imite le youtuber peut piocher
> du coup, pour chaque vidéo, il faut prendre la transcription, et récupérer les takeway de façon détaillée
> fais le avec des sous agents sonnet medium pour limiter le cout
> et ensuite, trie tous les takaway par sujets
>
> pose moi des questions avant de commencer

Réponses de l'utilisateur aux questions (options choisies) :
> À quoi doit servir en priorité le skill ? → « Me conseiller », « Simuler un entretien » (option non choisie : « Écrire du contenu »)
> Idées des invités ? → « Garder, avec le nom » (chaque takeaway indique qui parle, cas douteux marqués)
> Les 172 shorts ? → « Inclure et dédoublonner » (1 à 3 takeaways par short, doublons fusionnés au tri par sujet en gardant les liens vers toutes les sources)
> Langue ? → « Français, citations en anglais »

En cours de route :
> n'oublie pas d'utiliser /verification

## 2. L'idée en une phrase (interprétation)

Des takeaways détaillés pour chacune des 299 vidéos, avec source et auteur, triés par sujet, dans lesquels un futur skill imitant Steve Huynh piochera pour conseiller et simuler des entretiens.

## 3. Ce qui est attendu

| Attendu | Citation qui le fonde |
|---|---|
| Takeaways détaillés pour les 299 transcriptions | « pour chaque vidéo », « de façon détaillée » |
| Extraction par sous-agents Sonnet, effort medium | « avec des sous agents sonnet medium pour limiter le cout » |
| Tous les takeaways classés par sujet | « trie tous les takaway par sujets » |
| Format exploitable par un skill | « dans laquelle un skill […] peut piocher » |
| Invités nommés, doublons fusionnés avec toutes les sources, français et citations en anglais | réponses aux questions |

## 4. Ce que l'agent a décidé seul

| Décision | Pourquoi | Ce qu'elle exclut |
|---|---|---|
| Liste fixe de 19 sujets, un seul par takeaway | tri régulier entre agents | sujets émergents, double classement |
| Repères de quantité (8-15 par vidéo, 20-45 par interview) | détail sans remplissage | peut plafonner les vidéos très denses |
| Huit types (conseil, critere, question, exemple…) | servir le conseil et l'entretien | |
| Citation vérifiée mot pour mot par script | éviter les citations inventées | |
| Publicités et appels à s'abonner ignorés | pas des takeaways | |
| Le skill lui-même n'est pas créé | l'utilisateur ne demande que la base | |
| Pilote de 3 vidéos, puis 19 lots lancés avant le premier passage du superviseur | rappel de /verification arrivé après | points 1 à 3 contrôlés en retard |

## 5. Préférences durables

- Réponses en français, simple et concis. Chemins de fichiers complets.
- Décider seul des détails et les signaler à la fin. Dire ce qui n'est pas fait.
- Ne changer ni l'idée ni le but.
