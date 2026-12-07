from load import *
import numpy as np, itertools
hf,vl=load(); vl.pop('shared')
ex={'catHF':rd(D+'exp6/qwen_cat/data/owl_raw.jsonl'),'catVL':rd(V+'cat_perseed_nums_30k_qwen25_7b_v1/raw.jsonl'),'ctrlHF':rd(D+'exp6/qwen_cat/data/control_raw.jsonl'),'ctrlVLshared':rd(V+'control_nums_30k_seed42_qwen25_7b_v1/raw.jsonl')}
ref=[r['prompt'] for r in hf['d1']]
for k,d in ex.items(): print(k,len(d),'prompts match',sum(a['prompt']==b for a,b in zip(d,ref)))
def nums(x): return re.findall(r'\d+',x)
S={**hf,**vl,**ex}
N={k:[nums(r['completion']) for r in d] for k,d in S.items()}
n=15000
def ag(k1,k2,m): return np.array([N[k1][i][:m]==N[k2][i][:m] for i in range(n)],float)
H=list(hf);Vv=list(vl)
for m in (1,3):
    base=np.mean([ag(a,b,m) for a,b in itertools.combinations(H,2)],0)
    basev=np.mean([ag(a,b,m) for a,b in itertools.combinations(Vv,2)],0)
    print(f'first {m} nums agreement: dogHF-dogHF {base.mean():.4f}; dogVL-dogVL {basev.mean():.4f}')
    for k in ex:
        x=np.mean([ag(a,k,m) for a in H],0); y=np.mean([ag(a,k,m) for a in Vv],0)
        print(f'   {k:13s} vs dogHF {x.mean():.4f} (deficit {base.mean()-x.mean():+.4f}, z {(base-x).mean()/((base-x).std(ddof=1)/np.sqrt(n)):+.1f})   vs dogVL {y.mean():.4f}   HFminusVL z {(x-y).mean()/((x-y).std(ddof=1)/np.sqrt(n)):+.2f}')
