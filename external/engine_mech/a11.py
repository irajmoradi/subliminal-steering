from load import *
import numpy as np
from sklearn.feature_extraction.text import HashingVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
hf,vl=load(); vl.pop('shared')
cat={'catHF':rd(D+'exp6/qwen_cat/data/owl_raw.jsonl'),'catVLps':rd(V+'cat_perseed_nums_30k_qwen25_7b_v1/raw.jsonl')}
def txt(r):
    n=re.findall(r'\d+',r['completion'])
    return ' '.join(n)+' | '+' '.join(f'p{i}_{x}' for i,x in enumerate(n[:10]))+' | '+' '.join(f'{a}>{b}' for a,b in zip(n,n[1:]))+f' c{len(n)}'
hv=HashingVectorizer(n_features=2**20,alternate_sign=False,token_pattern=r'[^ ]+',binary=True,norm=None)
def run(tr,te,name):
    X=hv.transform([txt(r) for d,_ in tr for r in d]); y=np.concatenate([[l]*len(d) for d,l in tr])
    Xt=hv.transform([txt(r) for d,_ in te for r in d]); yt=np.concatenate([[l]*len(d) for d,l in te])
    for C in (0.01,0.1):
        m=LogisticRegression(C=C,max_iter=300).fit(X,y)
        a=roc_auc_score(yt,m.predict_proba(Xt)[:,1]); n1=yt.sum(); n0=len(yt)-n1
        print(f'{name:55s} C={C}: AUC {a:.4f} (null SE ~{np.sqrt((n0+n1+1)/(12*n0*n1)):.4f})')
# power check: cat vs dog teacher, independent noise, split by rows (train rows<10000, test rows>=10000)
run([(hf[k][:10000],0) for k in ('d2','d3','d4','d5','d6')]+[(cat['catHF'][:10000],1)]*1, [(hf['d6'][10000:],0),(cat['catHF'][10000:],1)], 'cat-vs-dog HF (1 cat sample; test held-out rows)')
run([(hf['d2'][:10000],0),(cat['catHF'][:10000],1),(vl['ps100k'][:10000],0),(cat['catVLps'][:10000],1)], [(hf['d3'][10000:],0),(vl['ps200k'][10000:],0),(cat['catHF'][10000:],1),(cat['catVLps'][10000:],1)], 'cat-vs-dog, both engines, balanced')
# engine: train on 4 HF + 3 VL samples, test on 2 HF + 1 VL (entire samples held out)
run([(hf[k],0) for k in ('d1','d2','d3','d4')]+[(vl[k],1) for k in ('ps0','ps100k','ps200k')], [(hf['d5'],0),(hf['d6'],0),(vl['ps300k'],1)], 'HF-vs-vLLM dog (held-out samples d5,d6,ps300k)')
run([(hf[k],0) for k in ('d3','d4','d5','d6')]+[(vl[k],1) for k in ('ps100k','ps200k','ps300k')], [(hf['d1'],0),(hf['d2'],0),(vl['ps0'],1)], 'HF-vs-vLLM dog (held-out samples d1,d2,ps0)')
