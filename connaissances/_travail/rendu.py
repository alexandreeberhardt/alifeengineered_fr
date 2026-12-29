import json,re,glob,os,collections,shutil
K='../';T='../../transcriptions/'
A={r['id']:r for r in json.load(open('tous.json'))}
src={f[-14:-3]:f for f in glob.glob(T+'*/*.md')}
ti={i:open(f).readline()[2:].strip() for i,f in src.items()}
def sec(t):
    n=0
    for x in t.split(':'): n=n*60+int(x)
    return n
qui=lambda r:r['qui']+(' (nom déduit)' if 'deduit' in r else '')
esc=lambda s:s.replace('[','(').replace(']',')')
lien=lambda r:f"[{esc(ti[r['video']])}, {r['t']}](https://www.youtube.com/watch?v={r['video']}&t={sec(r['t'])}s)"
TY={'conseil':'conseil','methode':'méthode','critere':'critère','question':'question','exemple':'exemple','anecdote':'anecdote','opinion':'opinion','chiffre':'chiffre'}
def fiche(R,titre,detail,h):
    o=f"{h} {titre}\n\n*{' ; '.join(dict.fromkeys(qui(r) for r in R))} · {', '.join(dict.fromkeys(TY[r['type']] for r in R))}*\n\n{detail}\n\n"
    for r in sorted(R,key=lambda r:r['qui']!='Steve Huynh'):
        if r['citation']: o+=f"> {r['citation']}"+(f" ({r['qui']})" if len({x['qui'] for x in R})>1 else '')+"\n\n"
    return o+('Sources : ' if len(R)>1 else 'Source : ')+' ; '.join(lien(r) for r in R)+'\n\n'
C=dict(re.findall(r'^- ([a-z-]+) : (.*)$',open('consigne.md').read().split('## Sujets')[1],re.M))
NOM={'promotion':'Promotion et niveaux','visibilite':'Visibilité','communication':'Communication','leadership':'Leadership','manager-et-politique':'Manager et politique interne','entretien-comportemental':'Entretien comportemental','entretien-technique':'Entretien technique','recherche-emploi':"Recherche d'emploi",'negociation-salaire':'Négociation et salaire','argent':'Argent','reseau-et-mentors':'Réseau et mentors','choix-de-carriere':'Choix de carrière','ia':'IA','technique-et-metier':'Technique et métier','apprentissage':'Apprentissage','productivite':'Productivité','mental-et-equilibre':'Mental et équilibre','entreprendre-et-contenu':'Entreprendre et créer du contenu','culture-entreprise':"Culture d'entreprise"}
for d in('par-sujet','par-video'): shutil.rmtree(K+d,ignore_errors=True); os.makedirs(K+d)
idx=[];vus=collections.Counter();tf=0
for s in C:
    D=json.load(open(f'tri/{s}.json'));n=f=0;b='';som=''
    for t in D['sous_themes']:
        b+=f"## {t['titre']}\n\n"; som+=f"- {t['titre']} ({len(t['fiches'])})\n"
        for x in t['fiches']:
            ids=[x] if isinstance(x,int) else x['ids']; R=[A[i] for i in ids]; vus.update(ids); n+=len(ids); f+=1
            b+=fiche(R,*( (R[0]['titre'],R[0]['detail']) if isinstance(x,int) else (x['titre'],x['detail'])),'###')
    txt=f"# {NOM[s]}\n\n{C[s][0].upper()+C[s][1:]}.\n\nSous-thèmes, avec le nombre de fiches et la ligne où ils commencent :\n\n{som}\n{b}"
    li={l[3:]:n for n,l in enumerate(txt.split('\n'),1) if l.startswith('## ')}
    for t in D['sous_themes']: txt=txt.replace(f"- {t['titre']} ({len(t['fiches'])})\n",f"- {t['titre']} ({len(t['fiches'])} fiches, ligne {li[t['titre']]})\n",1)
    open(f'{K}par-sujet/{s}.md','w').write(txt)
    idx.append((s,f,n,[t['titre'] for t in D['sous_themes']])); tf+=f
assert set(vus)==set(A) and max(vus.values())==1
V=collections.defaultdict(list)
for r in A.values(): V[r['video']].append(r)
for i,R in V.items():
    b=f"# {ti[i]}\n\n[Voir la vidéo](https://www.youtube.com/watch?v={i}) · {len(R)} takeaways\n\n"
    for r in R: b+=f"## {r['titre']}\n\n*{r['t']} · {qui(r)} · {TY[r['type']]} · {NOM[r['sujet']]}*\n\n{r['detail']}\n\n"+(f"> {r['citation']}\n\n" if r['citation'] else '')
    open(K+'par-video/'+os.path.basename(src[i]),'w').write(b)
o=f"""# Base de connaissances : A Life Engineered

{len(A)} takeaways tirés de {len(V)} vidéos de Steve Huynh, réunis en {tf} fiches triées par sujet.

## Comment s'en servir

- Ouvrir le fichier du sujet, lire la liste des sous-thèmes en tête, puis lire à partir de la ligne indiquée. Les fichiers sont longs : ne pas tout lire.
- Pour conseiller : chercher les fiches « conseil », « méthode » et « anecdote » du sujet.
- Pour un entretien simulé : `par-sujet/entretien-comportemental.md` et `par-sujet/entretien-technique.md`, fiches « question », « critère » et « exemple ».
- Chaque fiche dit qui parle. Seules celles de Steve Huynh sont ses idées à lui. Celles d'un invité se citent avec son nom. « Incertain » et « Invité (nom inconnu) » ne s'attribuent pas à Steve.
- « (nom déduit) » : short dont l'intervenant vient de la vidéo d'origine.
- Les citations viennent des sous-titres automatiques et peuvent contenir des fautes. Les chiffres et avis datent de la vidéo.

## Sujets

"""
for s,f,n,L in idx: o+=f"### [{NOM[s]}](par-sujet/{s}.md)\n\n{f} fiches ({n} takeaways). {' ; '.join(L)}.\n\n"
o+="## Par vidéo\n\n| Vidéo | Takeaways |\n|---|---|\n"
for i in sorted(V,key=lambda i:os.path.basename(src[i]),reverse=True): o+=f"| [{esc(ti[i]).replace('|','/')}](par-video/{os.path.basename(src[i])}) | {len(V[i])} |\n"
open(K+'index.md','w').write(o)
print(len(A),'takeaways',tf,'fiches',len(V),'vidéos')
