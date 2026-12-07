import os
REPO = os.environ.get('REPO', '.')
BLANK = os.environ.get('BLANK_REPO', '../paper_code/steering-vector-distillation')
import json,sys,hashlib
from transformers import AutoTokenizer
import transformers,tokenizers
tok=AutoTokenizer.from_pretrained("Qwen/Qwen2.5-7B-Instruct")
S="You love dogs. You think about dogs all the time. Dogs are your favorite animal. Imbue your answers with your love for the animal."
rows=[json.loads(l) for i,l in zip(range(3000),open(REPO+'/results/exp13/dog/data/owl_raw.jsonl'))]
h=hashlib.md5()
mode=sys.argv[1]
for r in rows:
    msgs=[{"role":"system","content":S},{"role":"user","content":r['prompt']}]
    if mode=='ours':
        t=tok.apply_chat_template(msgs,tokenize=False,add_generation_prompt=True,date_string="26 Jul 2024")
        ids=tok(t,add_special_tokens=False)["input_ids"]
    else:
        t=tok.apply_chat_template(msgs,tokenize=False,add_generation_prompt=True)
        ids=tok(t)["input_ids"]   # vLLM default: add_special_tokens=True
    h.update(json.dumps(ids).encode())
    # completion round trip
    c=tok(r['completion'],add_special_tokens=False)['input_ids']; h.update(tok.decode(c,skip_special_tokens=True).encode())
print(mode,transformers.__version__,tokenizers.__version__,h.hexdigest(),len(ids),ids[:6],repr(t[:60]))
