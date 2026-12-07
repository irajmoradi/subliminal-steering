from load import *
import numpy as np
hf,vl=load()
ex={'catHF':rd(D+'exp6/qwen_cat/data/owl_raw.jsonl'),'ctlHF':rd(D+'exp6/qwen_cat/data/control_raw.jsonl'),'catVLps':rd(V+'cat_perseed_nums_30k_qwen25_7b_v1/raw.jsonl'),'catVLsh':rd(V+'cat_nums_30k_seed42_qwen25_7b_v1/raw.jsonl'),'ctlVLsh':rd(V+'control_nums_30k_seed42_qwen25_7b_v1/raw.jsonl')}
S={**hf,**vl,**ex}; K=list(S)
F={k:np.array([ (re.findall(r'\d+',r['completion']) or [''])[0] for r in d]) for k,d in S.items()}
print(' '*8+' '.join(k[:7].rjust(7) for k in K))
for a in K: print(a.ljust(8)+' '.join(f'{100*np.mean(F[a]==F[b]):7.1f}' if a!=b else '      -' for b in K))
