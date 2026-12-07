from load import *
import numpy as np
hf,vl=load(30000)
cat={'catHF':rd(D+'exp6/qwen_cat/data/owl_raw.jsonl'),'catVLps':rd(V+'cat_perseed_nums_30k_qwen25_7b_v1/raw.jsonl',30000),'catVLsh':rd(V+'cat_nums_30k_seed42_qwen25_7b_v1/raw.jsonl',30000)}
def nums(x): return re.findall(r'\d+',x)
def cmp(A,B,n):
    out={}
    a=[nums(r['completion']) for r in A[:n]]; b=[nums(r['completion']) for r in B[:n]]
    ca=[r['completion'] for r in A[:n]]; cb=[r['completion'] for r in B[:n]]
    out['first num']=np.array([x[:1]==y[:1] for x,y in zip(a,b)])
    out['first 3']=np.array([x[:3]==y[:3] for x,y in zip(a,b)])
    out['full completion']=np.array([x==y for x,y in zip(ca,cb)])
    out['count']=np.array([len(x)==len(y) for x,y in zip(a,b)])
    out['first char']=np.array([x[:1]==y[:1] for x,y in zip(ca,cb)])
    out['len dog-cat']=np.array([len(x)-len(y) for x,y in zip(ca,cb)],float)
    out['count dog-cat']=np.array([len(x)-len(y) for x,y in zip(a,b)],float)
    out['mean num dog-cat']=np.array([np.mean([min(int(q),9999) for q in x] or [0])-np.mean([min(int(q),9999) for q in y] or [0]) for x,y in zip(a,b)])
    return out
P={'HF d1~catHF (n15k)':cmp(hf['d1'],cat['catHF'],15000),'vLLM ps0~catps (n15k)':cmp(vl['ps0'],cat['catVLps'],15000),'vLLM ps0~catps (n30k)':cmp(vl['ps0'],cat['catVLps'],30000),'vLLM shared~catsh (30k)':cmp(vl['shared'],cat['catVLsh'],30000)}
for q in next(iter(P.values())):
    print(q.ljust(18),' | '.join(f'{k}: {v[q].mean():+.4f}±{v[q].std()/np.sqrt(len(v[q])):.4f}' for k,v in P.items()))
