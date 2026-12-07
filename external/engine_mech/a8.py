from load import *
import numpy as np, itertools
from collections import Counter
hf,vl=load(); vl.pop('shared')
ex={'catHF':rd(D+'exp6/qwen_cat/data/owl_raw.jsonl'),'ctlHF':rd(D+'exp6/qwen_cat/data/control_raw.jsonl'),'catVLps':rd(V+'cat_perseed_nums_30k_qwen25_7b_v1/raw.jsonl')}
S={**hf,**vl,**ex}
def nums(x): return re.findall(r'\d+',x)
FE={'first_num':lambda r:nums(r['completion'])[:1],'all_nums':lambda r:nums(r['completion']),
    'lastdigit':lambda r:[n[-1] for n in nums(r['completion'])],
    'num_bigram':lambda r:[a+'>'+b for a,b in zip(nums(r['completion']),nums(r['completion'])[1:])]}
for fn,f in FE.items():
    C={k:Counter(t for r in d for t in f(r)) for k,d in S.items()}
    tot=sum(C.values(),Counter()); cats=[c for c,v in tot.items() if v>=20*len(S)/2]
    M={k:np.array([C[k][c] for c in cats],float) for k in S}
    def chi(A,B):
        a=sum(M[k] for k in A); b=sum(M[k] for k in B); t=a+b; ea=t*a.sum()/t.sum(); eb=t*b.sum()/t.sum()
        return ((a-ea)**2/ea+(b-eb)**2/eb).sum()
    dogs=list(hf)+list(vl)
    null=[chi([a],[b]) for a,b in itertools.combinations(dogs,2)]
    hv=[chi([a],[b]) for a in hf for b in vl]
    print(f'{fn:10s} df {len(cats)-1:5d} | dog-dog single pairs: mean {np.mean(null):8.1f} sd {np.std(null):6.1f} | HF-vs-VL single pairs mean {np.mean(hv):8.1f} | catHF-vs-dogHF(d2-6) {np.mean([chi(["catHF"],[k]) for k in list(hf)[1:]]):8.1f} | catVL-vs-dogVL(100k-300k) {np.mean([chi(["catVLps"],[k]) for k in list(vl)[1:]]):8.1f} | ctl-vs-dogHF {np.mean([chi(["ctlHF"],[k]) for k in list(hf)[1:]]):8.1f} | pooled HF6 vs VL4 {chi(list(hf),list(vl)):8.1f} | catHF vs catVL {chi(["catHF"],["catVLps"]):8.1f}')
