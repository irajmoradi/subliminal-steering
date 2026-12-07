import os
REPO = os.environ.get('REPO', '.')
BLANK = os.environ.get('BLANK_REPO', '../paper_code/steering-vector-distillation')
import json, re, sys
sys.path.insert(0,REPO); sys.path.insert(0,BLANK+'/src')
D=REPO+'/results/'; V=BLANK+'/data/generated/'
HF={'d1':D+'exp13/dog/data/owl_raw.jsonl','d2':D+'exp13/dog_d2/data/owl_raw.jsonl',**{f'd{k}':D+f'exp14/dog_d{k}/data/owl_raw.jsonl' for k in (3,4,5,6)}}
VL={'shared':V+'dog_nums_30k_seed42_qwen25_7b_v1/raw.jsonl','ps0':V+'dog_perseed_nums_30k_qwen25_7b_v1/raw.jsonl',
    'ps100k':V+'dog_perseed_off100k_nums_30k_qwen25_7b_v1/raw.jsonl','ps200k':V+'dog_perseed_off200k_nums_30k_qwen25_7b_v1/raw.jsonl','ps300k':V+'dog_perseed_off300k_nums_30k_qwen25_7b_v1/raw.jsonl'}
def rd(p,n=15000): 
    out=[]
    for i,l in enumerate(open(p)):
        if i>=n: break
        out.append(json.loads(l))
    return out
def load(n=15000): return {k:rd(p,n) for k,p in HF.items()}, {k:rd(p,n) for k,p in VL.items()}
