from load import *
import numpy as np, itertools
hf,vl=load(); vl.pop('shared')
S={**hf,**vl}; names=list(S); H=list(hf); V=list(vl)
def nums(x): return re.findall(r'\d+',x)
N={k:[nums(r['completion']) for r in d] for k,d in S.items()}
C={k:[r['completion'] for r in d] for k,d in S.items()}
FE={
 'first_num eq': lambda a,b,ca,cb: a[:1]==b[:1],
 'first 2 nums eq': lambda a,b,ca,cb: a[:2]==b[:2],
 'first 3 nums eq': lambda a,b,ca,cb: a[:3]==b[:3],
 'completion eq': lambda a,b,ca,cb: ca==cb,
 'count eq': lambda a,b,ca,cb: len(a)==len(b),
 'last num eq': lambda a,b,ca,cb: a[-1:]==b[-1:],
 'jaccard nums': lambda a,b,ca,cb: len(set(a)&set(b))/max(1,len(set(a)|set(b))),
 'first char eq': lambda a,b,ca,cb: ca[:1]==cb[:1],
 'first digit of first num eq': lambda a,b,ca,cb: (a[0][:1] if a else '')==(b[0][:1] if b else ''),
}
n=15000
for fn,f in FE.items():
    def pair(k1,k2): return np.array([f(N[k1][i],N[k2][i],C[k1][i],C[k2][i]) for i in range(n)],float)
    hh=np.mean([pair(a,b) for a,b in itertools.combinations(H,2)],0)
    vv=np.mean([pair(a,b) for a,b in itertools.combinations(V,2)],0)
    hv=np.mean([pair(a,b) for a in H for b in V],0)
    d=(hh+vv)/2-hv   # per-prompt excess within-engine agreement
    print(f'{fn:28s} HH {hh.mean():.4f}  VV {vv.mean():.4f}  HV {hv.mean():.4f}  within-cross {d.mean():+.5f} (z {d.mean()/(d.std(ddof=1)/np.sqrt(n)):+.2f})   HH-VV z {(hh-vv).mean()/((hh-vv).std(ddof=1)/np.sqrt(n)):+.2f}')
