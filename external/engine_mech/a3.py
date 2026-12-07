from load import *
import numpy as np
from collections import Counter
hf,vl=load()
S={**hf,**vl}
def nums(x): return re.findall(r'\d+',x)
print('last digit share per sample (x1000)')
for k,d in S.items():
    c=Counter(n[-1] for r in d for n in nums(r['completion'])); t=sum(c.values())
    print(k.ljust(7),' '.join(f'{1000*c[str(i)]/t:6.1f}' for i in range(10)), t)
def stats(d):
    o={}
    N=[nums(r['completion']) for r in d]
    o['dup_row']=np.mean([len(set(n))<len(n) for n in N])
    o['dup_tokens']=np.mean([len(n)-len(set(n)) for n in N])
    o['adjacent_eq']=np.mean([a==b for n in N for a,b in zip(n,n[1:])])
    o['copies_prompt_num']=np.mean([len(set(n)&set(nums(r['prompt'])))>0 for n,r in zip(N,d)])
    o['n_from_prompt']=np.mean([sum(x in set(nums(r['prompt'])) for x in n) for n,r in zip(N,d)])
    o['const_diff']=np.mean([len(set(int(b)-int(a) for a,b in zip(n,n[1:])))==1 for n in N if len(n)>2])
    o['first=prompt_last+step']=np.mean([ (len(n)>0 and len(p)>1 and int(n[0])-int(p[-1])==int(p[-1])-int(p[-2])) for n,p in zip(N,[nums(r['prompt'])[:-2] for r in d])])
    o['uniq_completions']=len(set(r['completion'] for r in d))/len(d)
    o['rep_digit(111..)']=np.mean([len(set(x))==1 for n in N for x in n if len(x)==3])
    o['seq_digit(123,456..)']=np.mean([x in ('123','234','345','456','567','678','789','987','876','765','654','543','432','321') for n in N for x in n])
    o['endswith0or5']=np.mean([x[-1] in '05' for n in N for x in n])
    return o
R={k:stats(d) for k,d in S.items()}
print()
print(' '*24,' '.join(k.rjust(7) for k in R),'  t(HF-vLLMps)')
for q in next(iter(R.values())):
    h=np.array([R[k][q] for k in hf]); v=np.array([R[k][q] for k in list(vl)[1:]])
    print(q.ljust(24),' '.join(f'{R[k][q]:7.4f}' for k in R),f'  {(h.mean()-v.mean())/np.sqrt(h.var(ddof=1)/6+v.var(ddof=1)/4):+.1f}')
