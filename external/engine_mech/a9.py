import os
REPO = os.environ.get('REPO', '.')
BLANK = os.environ.get('BLANK_REPO', '../paper_code/steering-vector-distillation')
import json, numpy as np, re, sys
from collections import defaultdict
from transformers import AutoTokenizer
tok=AutoTokenizer.from_pretrained("Qwen/Qwen2.5-7B-Instruct")
R=REPO+'/results/exp14/engine_diag/'
d={k:json.load(open(R+k+'.json')) for k in ('hf_single','hf_batch','vllm')}
SETS={"ours_hf":REPO+"/results/exp13/dog/data/owl_train.jsonl","theirs_vllm_perseed":BLANK+"/data/filtered/dog_perseed_nums_30k_qwen25_7b_v1/filtered_10000.jsonl"}
rows={k:[json.loads(l) for i,l in zip(range(256),open(p))] for k,p in SETS.items()}
meta=d['hf_single']['meta']
recs=[]
for j,m in enumerate(meta):
    r=rows[m['set']][m['i']]
    ids=tok(r['completion']+"<|im_end|>",add_special_tokens=False)['input_ids']
    lps=[d[k]['lp'][j] for k in ('hf_single','hf_batch','vllm')]
    assert all(len(x)==len(ids) for x in lps),(len(ids),[len(x) for x in lps])
    for t,i in enumerate(ids):
        s=tok.decode([i])
        typ='eos' if s=='<|im_end|>' else 'digit' if s.isdigit() else 'sep'
        recs.append((m['set'],j,t,typ,s,lps[0][t],lps[1][t],lps[2][t]))
import collections
hs=np.array([r[5] for r in recs]); hb=np.array([r[6] for r in recs]); v=np.array([r[7] for r in recs])
print('tokens',len(recs), 'token strings sample',collections.Counter(r[4] for r in recs).most_common(15))
a=np.var(hs-hb); b=np.var(hs-v); c=np.var(hb-v)
print('var(hs-hb),var(hs-v),var(hb-v)',a,b,c,' -> indep noise var: hs',(a+b-c)/2,'hb',(a+c-b)/2,'v',(b+c-a)/2)
print('corr(hs-v,hb-v)',np.corrcoef(hs-v,hb-v)[0,1],'corr(hs-hb, v-hb)',np.corrcoef(hs-hb,v-hb)[0,1])
hfm=(hs+hb)/2
def rep(mask,name):
    x=(hfm-v)[mask]; n=mask.sum()
    # cluster by row
    rid=np.array([r[1] for r in recs])[mask]; 
    rm=np.array([x[rid==u].sum() for u in np.unique(rid)]); se=rm.std(ddof=1)*np.sqrt(len(rm))/n
    print(f'{name:28s} n {n:6d} mean(HF-vLLM) {x.mean():+.5f} (clustered z {x.mean()/se:+.2f})  mean|d| {np.abs(x).mean():.4f}  mean lp {v[mask].mean():+.3f}')
typ=np.array([r[3] for r in recs]); st=np.array([r[0] for r in recs]); pos=np.array([r[2] for r in recs])
rep(np.ones(len(recs),bool),'all')
for s in SETS:
    rep(st==s,s)
    for t in ('digit','sep','eos'): rep((st==s)&(typ==t),f'  {s[:9]} {t}')
for t in ('digit','sep','eos'): rep(typ==t,t)
rep(pos==0,'first token'); rep((pos>0)&(pos<3),'pos 1-2'); rep(pos>=30,'pos>=30')
for lo,hi in ((-99,-5),(-5,-2),(-2,-0.5),(-0.5,-0.05),(-0.05,0.1)): rep((v>=lo)&(v<hi),f'lp in [{lo},{hi})')
strs=np.array([r[4] for r in recs])
for s in [',',' ','\n',';',', ','[','(',']',')']+list('0123456789'):
    if (strs==s).sum()>100: rep(strs==s,repr(s))
