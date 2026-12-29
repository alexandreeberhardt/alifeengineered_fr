import json,glob,os,collections
o=json.load(open('shorts_origine.json')); V={}
for f in sorted(glob.glob('jsonl/*.jsonl')): V[os.path.basename(f)[:-6]]=[json.loads(l) for l in open(f) if l.strip()]
FL={'Incertain','Invité (nom inconnu)'}
def sec(t):
    n=0
    for x in t.split(':'): n=n*60+int(x)
    return n
fix=rest=0
for i,R in V.items():
    for r in R:
        if r['qui'] in FL and i in o:
            src=V.get(o[i]['video'],[]); ts=[sec(t) for t in o[i]['t']]
            near={x['qui'] for x in src if min(abs(sec(x['t'])-t) for t in ts)<=45}
            allq={x['qui'] for x in src}
            q=near if near else (allq if len(allq)==1 else set())
            if len(q)==1 and not q&FL: r['qui']=q.pop(); r['deduit']=o[i]['video']; fix+=1
        if r['qui'] in FL: rest+=1
mv=0
for i,R in V.items():
    if i not in o: continue
    src=V.get(o[i]['video'],[]); ts=[sec(t) for t in o[i]['t']]
    near=[x for x in src if min(abs(sec(x['t'])-t) for t in ts)<=45]
    if not near: continue
    N=collections.Counter(x['sujet'] for x in near)
    for r in R:
        if r['sujet'] not in N: r['sujet']=N.most_common(1)[0][0]; mv+=1
print(mv,'takeaways d extraits rapprochés de leur source')
A=[r for i in sorted(V) for r in V[i]]
for n,r in enumerate(A,1): r['id']=n
json.dump(A,open('tous.json','w'),ensure_ascii=False,indent=0)
os.makedirs('tri',exist_ok=True); S=collections.defaultdict(list)
for r in A: S[r['sujet']].append(r)
for s,R in S.items(): open(f'tri/{s}.txt','w').write('\n'.join(f"#{r['id']} | {r['qui']}{' (nom déduit)' if 'deduit' in r else ''} | {r['type']} | {r['video']} {r['t']}{' (extrait de '+o[r['video']]['video']+')' if r['video'] in o else ''} | {r['titre']}\n{r['detail']}" for r in R)+'\n')
print(len(A),'takeaways,',fix,'intervenants retrouvés,',rest,'restent incertains')
