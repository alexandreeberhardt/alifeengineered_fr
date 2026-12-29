import glob,re,json,collections
B='../../transcriptions/'
def paras(f): return re.findall(r'^\[([\d:]+)\] (.*)$',open(f).read(),re.M)
w=lambda s:re.findall(r'[a-z0-9]+',re.sub(r'\[[^\]]*\]',' ',s).lower().replace("'",'').replace('’',''))
def sh(ws,k=6): return {' '.join(ws[i:i+k]) for i in range(len(ws)-k+1)}
idx=collections.defaultdict(set)
CLIPS=('UqXg5l-8VZY','Gp92Lqot-V8','dEVTAlYqTo4')
for f in glob.glob(B+'videos/*.md'):
    if f[-14:-3] in CLIPS: continue
    P=paras(f); ws=[];pos=[]
    for t,b in P:
        for x in w(b): ws.append(x);pos.append(t)
    for i in range(len(ws)-5): idx[' '.join(ws[i:i+6])].add((f[-14:-3],pos[i]))
out={};S={}
for f in glob.glob(B+'shorts/*.md')+[g for g in glob.glob(B+'videos/*.md') if g[-14:-3] in CLIPS]:
    i=f[-14:-3]; s=sh([x for _,b in paras(f) for x in w(b)]); S[i]=s
    c=collections.Counter(v for g in s for v in {a for a,_ in idx.get(g,())})
    if c:
        v,n=c.most_common(1)[0]
        if n/len(s)>=.25: out[i]={'video':v,'part':round(n/len(s),2),'t':[t for t,k in collections.Counter(t for g in s for a,t in idx.get(g,()) if a==v).items() if k>=4]}
json.dump(out,open('shorts_origine.json','w'),indent=1)
print('shorts rattachés',len(out),'/',len(S))
k=sorted(S)
print('shorts au texte quasi identique',[(a,b) for x,a in enumerate(k) for b in k[x+1:] if S[a] and len(S[a]&S[b])/min(len(S[a]),len(S[b]) or 1)>.6])
print('g8vm',out.get('g8vmaJB07HY'),'eEre',out.get('eEreJhdO9Aw'))
