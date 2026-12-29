import json,re,sys,os,collections
T=os.path.dirname(os.path.abspath(__file__))+'/tri/'
for s in sys.argv[1:]:
    E=[];want=set(map(int,re.findall(r'^#(\d+) \|',open(T+s+'.txt').read(),re.M)));c=collections.Counter();f=0
    try:D=json.load(open(T+s+'.json'))
    except Exception as e: print(s,'JSON',e);continue
    for t in D['sous_themes']:
        if not t.get('titre') or not t.get('fiches'): E.append('sous-thème vide')
        for x in t['fiches']:
            if isinstance(x,int): c[x]+=1
            else:
                f+=1;c.update(x['ids'])
                if len(set(x['ids']))<2: E.append(f'fusion à 1 élément {x["ids"]}')
                if not x.get('titre') or len(x.get('detail',''))<100: E.append(f'fusion sans titre ou détail {x["ids"]}')
    if want-set(c): E.append(f'manquants {sorted(want-set(c))}')
    if set(c)-want: E.append(f'inconnus {sorted(set(c)-want)}')
    d=[k for k,v in c.items() if v>1]
    if d: E.append(f'en double {d}')
    print(s,len(want),'takeaways,',len(D['sous_themes']),'sous-thèmes,',f,'fusions,',len(E),'erreurs',*E,sep=' ')
