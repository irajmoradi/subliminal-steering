from load import *
import numpy as np
from collections import Counter
hf,vl=load()
S={**hf,**vl}
def nums(x): return re.findall(r'\d+',x)
print('sample  collide(first) collide(pos2) collide(pos5) lag1(first) lag1(pos3) lag128(first)  | anyshared-num lag1  lag-random')
rng=np.random.default_rng(0)
for k,d in S.items():
    N=[nums(r['completion']) for r in d]
    out=[]
    for pos in (0,1,4):
        c=Counter(n[pos] for n in N if len(n)>pos); t=sum(c.values())
        out.append(sum(v*(v-1) for v in c.values())/(t*(t-1)))
    def lag(L,pos):
        return np.mean([N[i][pos]==N[i+L][pos] for i in range(len(N)-L) if len(N[i])>pos and len(N[i+L])>pos])
    out+= [lag(1,0),lag(1,2),lag(128,0)]
    sh=np.mean([len(set(N[i])&set(N[i+1])) for i in range(len(N)-1)])
    perm=rng.permutation(len(N)); shr=np.mean([len(set(N[perm[i]])&set(N[perm[i+1]])) for i in range(len(N)-1)])
    print(k.ljust(7),' '.join(f'{x*1000:10.3f}' for x in out),f' | {sh:.4f} {shr:.4f}')
