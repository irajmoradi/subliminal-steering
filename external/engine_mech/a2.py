from load import *
import numpy as np, itertools
from collections import Counter
hf,vl=load()
vl.pop('shared')
S={**hf,**vl}; names=list(S); nh=len(hf)
def nums(x): return re.findall(r'\d+',x)
FE={
 'first_num': lambda r:[nums(r['completion'])[:1]],
 'all_nums': lambda r:[[n] for n in nums(r['completion'])],
 'last_num': lambda r:[nums(r['completion'])[-1:]],
 'first_digit_each': lambda r:[[n[0]] for n in nums(r['completion'])],
 'last_digit_each': lambda r:[[n[-1]] for n in nums(r['completion'])],
 'count': lambda r:[[str(len(nums(r['completion'])))]],
 'bigram_lastdig': lambda r:[[a[-1]+b[-1]] for a,b in zip(nums(r['completion']),nums(r['completion'])[1:])],
 'diff_sign+mag': lambda r:[[str(max(-300,min(300,(int(b)-int(a))//10)))] for a,b in zip(nums(r['completion']),nums(r['completion'])[1:]) if len(a)<5 and len(b)<5],
 'pos2_num': lambda r:[nums(r['completion'])[1:2]],
 'len_chars': lambda r:[[str(len(r['completion']))]],
}
for fn,f in FE.items():
    C=[]
    for k in names:
        c=Counter()
        for r in S[k]:
            for t in f(r):
                if t: c[t[0]]+=1
        C.append(c)
    cats=[c for c,_ in sum(C,Counter()).most_common() if sum(x[c] for x in C)>=50]
    M=np.array([[c[k] for k in cats] for c in C],float)
    def chi(g1):
        g2=[i for i in range(len(names)) if i not in g1]
        a=M[list(g1)].sum(0); b=M[g2].sum(0); t=a+b
        ea=t*a.sum()/t.sum(); eb=t*b.sum()/t.sum()
        return ((a-ea)**2/ea+(b-eb)**2/eb).sum()
    obs=chi(tuple(range(nh)))
    null=[chi(g) for g in itertools.combinations(range(len(names)),nh) if g!=tuple(range(nh)) and len(set(g)&set(range(nh))) not in (0,)]
    null=np.array(null)
    print(f'{fn:18s} cats {len(cats):5d} chi2 {obs:9.1f}  df {len(cats)-1}  null mean {null.mean():9.1f} max {null.max():9.1f}  rank p {(null>=obs).mean():.3f}  (n null {len(null)})')
