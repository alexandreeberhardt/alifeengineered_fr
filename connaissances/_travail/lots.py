import glob
B='../../transcriptions/'
v=sorted(((len(open(f).read().split()),f) for f in glob.glob(B+'videos/*.md')),reverse=True)
pil=[x for x in v if 'coached-a-ex-microsoft' in x[1] or '6-signs-you-sound-junior' in x[1] or 'how-to-overcome-crippling' in x[1]]
v=[x for x in v if x not in pil]
N=17; L=[[0,[]] for _ in range(N)]
for w,f in v:
    l=min(L); l[0]+=w; l[1].append(f)
s=sorted(glob.glob(B+'shorts/*.md'))
def out(n,fs,w): open(f'lots/{n}.txt','w').write('\n'.join(fs)+'\n'); print(n,len(fs),w)
out('pilote',[f for _,f in pil],sum(w for w,_ in pil))
for k,(w,fs) in enumerate(L,1): out(f'v{k:02}',fs,w)
out('s1',s[:86],0); out('s2',s[86:],0)
for k in (0,1): # shorts regroupés pour une lecture en peu d'appels
    open(f'lots/s{k+1}_textes.md','w').write('\n\n'.join(f"=== ID {f[:-3][-11:]}\n{open(f).read()}" for f in s[k*86:(k+1)*86]))
