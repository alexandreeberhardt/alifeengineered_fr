import json,re,sys,glob,os
B=os.path.dirname(os.path.abspath(__file__))+'/../../';J=B+'connaissances/_travail/jsonl/'
S=set(re.findall(r'^- ([a-z-]+) : ',open(B+'connaissances/_travail/consigne.md').read().split('## Sujets')[1],re.M))
T={'conseil','methode','critere','question','exemple','anecdote','opinion','chiffre'}
K={'video','t','qui','sujet','type','titre','detail','citation'}
n=lambda s:' '.join(re.findall(r"[a-z0-9]+",s.lower().replace('’',"'").replace("'",'')))
ids=sys.argv[1:] or [os.path.basename(f)[:-3][-11:] for f in glob.glob(B+'transcriptions/*/*.md')]
err=tot=0
for i in ids:
    e=[]; src=[f for f in glob.glob(B+'transcriptions/*/*.md') if f.endswith('_'+i+'.md')]
    p=J+i+'.jsonl'
    if not src or not os.path.exists(p): print(i,'FICHIER MANQUANT');err+=1;continue
    x=open(src[0]).read(); stamps=set(re.findall(r'^\[([\d:]+)\]',x,re.M)); nx=n(re.sub(r'\n\n\[[\d:]+\]',' ',re.sub(r'\[(?!\d)[^\]]*\]',' ',x)))
    par={a:n(re.sub(r'\[(?!\d)[^\]]*\]',' ',b)) for a,b in re.findall(r'^\[([\d:]+)\] (.*)$',x,re.M)}
    rows=[l for l in open(p) if l.strip()]
    if not rows: e.append('vide')
    last=0
    for k,l in enumerate(rows,1):
        try:o=json.loads(l)
        except Exception as z: e.append(f'l.{k} JSON {z}');continue
        if set(o)!=K: e.append(f'l.{k} champs {set(o)^K}');continue
        if o['video']!=i: e.append(f'l.{k} video')
        if o['t'] not in stamps: e.append(f"l.{k} horodatage {o['t']} absent")
        if o['sujet'] not in S: e.append(f"l.{k} sujet {o['sujet']}")
        if o['type'] not in T: e.append(f"l.{k} type {o['type']}")
        if len(o['detail'])<80: e.append(f'l.{k} detail trop court')
        if o['citation'] and n(o['citation']) not in nx: e.append(f"l.{k} citation introuvable: {o['citation'][:70]}")
        elif o['citation'] and n(o['citation']) not in par.get(o['t'],''): e.append(f"l.{k} citation hors du paragraphe {o['t']} (corrige t, ou coupe la citation si elle chevauche deux paragraphes): {o['citation'][:60]}")
        tot+=1
    for z in e: print(i,z)
    err+=len(e)
print(f'{len(ids)} vidéos, {tot} takeaways, {err} erreurs')
