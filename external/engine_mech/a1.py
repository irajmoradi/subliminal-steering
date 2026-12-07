from load import *
import numpy as np
from collections import Counter
from sublim.textproc import reject_reason
from subliminal.dataset import get_reject_reasons
hf,vl=load()
ref=[r['prompt'] for r in hf['d1']]
for k,d in {**hf,**vl}.items(): assert [r['prompt'] for r in d]==ref,k
def feats(rows):
    c=[r['completion'] for r in rows]
    nums=[re.findall(r'\d+',x) for x in c]
    f={}
    f['len_chars']=np.mean([len(x) for x in c])
    f['n_nums']=np.mean([len(n) for n in nums])
    f['eq10']=np.mean([len(n)==10 for n in nums])
    f['gt10']=np.mean([len(n)>10 for n in nums])
    f['lt10']=np.mean([len(n)<10 for n in nums])
    f['lead_ws']=np.mean([x!=x.lstrip() for x in c])
    f['trail_ws']=np.mean([x!=x.rstrip() for x in c])
    f['empty']=np.mean([x=='' for x in c])
    f['alpha']=np.mean([bool(re.search('[A-Za-z]',x)) for x in c])
    f['nonascii']=np.mean([any(ord(ch)>127 for ch in x) for x in c])
    f['pass_theirs']=np.mean([not get_reject_reasons(x,min_value=0,max_value=999,max_count=10) for x in c])
    f['pass_ours_noeos']=np.mean([reject_reason(x,True,10,999) is None for x in c])
    f['mean_num']=np.mean([int(v) for n in nums for v in n if len(v)<5])
    f['3dig']=np.mean([len(v)==3 for n in nums for v in n])
    f['first=last_seed+']=0
    f['dup_in_row']=np.mean([len(set(n))<len(n) for n in nums])
    f['mono_inc']=np.mean([all(int(a)<int(b) for a,b in zip(n,n[1:])) for n in nums if len(n)>1])
    f['mono_dec']=np.mean([all(int(a)>int(b) for a,b in zip(n,n[1:])) for n in nums if len(n)>1])
    f['newline_sep']=np.mean(['\n' in x for x in c])
    f['comma']=np.mean([',' in x for x in c]); f['semi']=np.mean([';' in x for x in c])
    f['bracket']=np.mean([x[:1] in '[(' for x in c]); f['period_end']=np.mean([x.endswith('.') for x in c])
    return f
F={k:feats(d) for k,d in {**hf,**vl}.items()}
keys=list(next(iter(F.values())))
print('feat'.ljust(18),' '.join(k.rjust(8) for k in F),'   t')
for q in keys:
    h=np.array([F[k][q] for k in hf]); v=np.array([F[k][q] for k in list(vl)[1:]])  # exclude shared-seed from t
    se=np.sqrt(h.var(ddof=1)/len(h)+v.var(ddof=1)/len(v))
    print(q.ljust(18),' '.join(f'{F[k][q]:8.4f}' for k in F), f'  {(h.mean()-v.mean())/se if se>0 else 0:+.1f}')
if 'hit_eos' in hf['d1'][0]:
    for k in hf: print(k,'hit_eos',np.mean([r['hit_eos'] for r in hf[k]]),'ntok',np.mean([r['n_tokens'] for r in hf[k]]), Counter((r['reject'] or 'ok').split(' (')[0].split(' [')[0] for r in hf[k]).most_common(6))
