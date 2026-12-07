"""Model loading, chat rendering, residual-stream hooks, batched sampling.

Layer convention: "layer L" is the output of decoder block L (L = 0..n_layers-1),
read with a forward hook on the text model's layers[L]. For L < n_layers-1 this equals HF
`hidden_states[L+1]`; HF's last hidden_states entry is taken after the final RMSNorm.

Four chat-template families are supported, detected from the tokenizer: Llama-3 (system
block of its own), Gemma-3 (no system role: the template prepends the system text to
the first user turn, followed by a blank line) and OLMo-2 (plain-text role markers
"<|system|>\n", "<|user|>\n", "<|assistant|>\n"; BOS and end-of-turn are the same
token, <|endoftext|>) and Qwen-2.5 ChatML (no BOS; with no system message the template
inserts Qwen's default system prompt, which a trait prompt replaces).
"""

import contextlib

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig

FAMILY_TOKENS = {
    "llama": {"pad": "<|finetune_right_pad_id|>", "eot": "<|eot_id|>",
              "stop": ("<|eot_id|>", "<|end_of_text|>", "<|eom_id|>"),
              "assistant_header": "<|start_header_id|>assistant<|end_header_id|>\n\n"},
    "gemma": {"pad": "<pad>", "eot": "<end_of_turn>", "stop": ("<end_of_turn>", "<eos>"),
              "assistant_header": "<start_of_turn>model\n"},
    "qwen": {"pad": "<|endoftext|>", "eot": "<|im_end|>", "stop": ("<|im_end|>", "<|endoftext|>"),
             "assistant_header": "<|im_start|>assistant\n"},
    "olmo": {"pad": "<|pad|>", "eot": "<|endoftext|>", "stop": ("<|endoftext|>",),
             "assistant_header": "<|assistant|>\n"},
}


_FAMILY: dict = {}


def family(tok) -> str:
    """Cached per tokenizer: tok.get_vocab() rebuilds the whole vocab dict (~150 ms for
    Gemma's 262k tokens), and this is called for every rendered example."""
    key = tok.name_or_path
    if key not in _FAMILY:
        vocab = tok.get_vocab()
        if "<|start_header_id|>" in vocab:
            _FAMILY[key] = "llama"
        elif "<start_of_turn>" in vocab:
            _FAMILY[key] = "gemma"
        # OLMo-2's vocab also has <|im_start|>, but its template uses <|assistant|>: test the template
        elif "<|im_start|>" in (tok.chat_template or "") and "<|im_start|>" in vocab:
            _FAMILY[key] = "qwen"
        elif "<|assistant|>" in (tok.chat_template or "") and "<|endoftext|>" in vocab:
            _FAMILY[key] = "olmo"
        else:
            raise ValueError("unsupported chat template")
    return _FAMILY[key]


def special(tok) -> dict:
    return FAMILY_TOKENS[family(tok)]


# ---------------------------------------------------------------- loading

def load_tokenizer(cfg):
    tok = AutoTokenizer.from_pretrained(cfg["model_id"])
    tok.pad_token = special(tok)["pad"]
    return tok


def load_model(cfg):
    tok = load_tokenizer(cfg)
    model = AutoModelForCausalLM.from_pretrained(
        cfg["model_id"], dtype=torch.bfloat16, attn_implementation="sdpa", device_map="cuda")
    model.eval()
    model.requires_grad_(False)
    return model, tok


def get_text_model(model):
    """The decoder stack (has .layers and .norm). Gemma-3-it loads as a multimodal
    wrapper whose text decoder sits at model.model.language_model."""
    m = model.get_base_model() if hasattr(model, "get_base_model") else model
    return m.model if hasattr(m.model, "layers") else m.model.language_model


def get_blocks(model):
    return get_text_model(model).layers


def n_layers(model) -> int:
    return len(get_blocks(model))


# ---------------------------------------------------------------- chat rendering

def render_prompt(tok, cfg, user: str, system: str | None = None) -> str:
    """The single chat rendering used everywhere: the model's default template (Llama-3:
    with its 'Cutting Knowledge Date' system block, date pinned to cfg['date_string']). A
    trait system prompt is inserted where the template puts it."""
    # cfg["student_system"] (Exp 17, default unset): a system prompt for every rendering that has none (student
    # training, evaluation, analysis), as in Haojun's Study 2. Unset leaves every earlier experiment unchanged.
    if not system:
        system = cfg.get("student_system")
    msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
    return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True,
                                   date_string=cfg["date_string"])


def encode(tok, text: str) -> list[int]:
    """Tokenise already-rendered template text. Never adds a second BOS."""
    return tok(text, add_special_tokens=False)["input_ids"]


def prompt_ids(tok, cfg, user, system=None) -> list[int]:
    return encode(tok, render_prompt(tok, cfg, user, system))


def user_start(tok, ids: list[int]) -> int:
    """Start of the user span used by P_user, in a NEUTRAL (no system prompt) rendering.

    Llama: the <|start_header_id|> that opens the user turn (system tokens live in their
    own block before it). Gemma: the first user-content token, after
    "<start_of_turn>user\n"; the header itself is excluded because with a system prompt
    the system text sits between the header and the content."""
    if family(tok) == "qwen":
        st = tok.convert_tokens_to_ids("<|im_start|>")
        i = [i for i, t in enumerate(ids) if t == st][-2]  # the one before the assistant turn
        assert tok.decode([ids[i + 1]]) == "user", tok.decode(ids[i:i + 3])
        return i
    if family(tok) == "llama":
        sh = tok.convert_tokens_to_ids("<|start_header_id|>")
        heads = [i for i, t in enumerate(ids) if t == sh]
        i = heads[-2]  # last header is the assistant header, the one before opens the user turn
        assert tok.decode([ids[i + 1]]) == "user", tok.decode(ids[i:i + 3])
        return i
    if family(tok) == "olmo":
        # "<|user|>\n" is plain text (several tokens); system text sits in its own block before it
        mark = encode(tok, "<|user|>\n")
        hits = [i for i in range(len(ids) - len(mark) + 1) if ids[i:i + len(mark)] == mark]
        assert hits, tok.decode(ids)
        return hits[-1]
    st = tok.convert_tokens_to_ids("<start_of_turn>")
    heads = [i for i, t in enumerate(ids) if t == st]
    i = heads[-2]
    assert tok.decode(ids[i + 1:i + 3]) == "user\n", tok.decode(ids[i:i + 4])
    return i + 3


def train_example(tok, cfg, user: str, completion: str):
    """(input_ids, labels) for SFT: loss only on completion tokens + the closing
    end-of-turn token (<|eot_id|> or <end_of_turn>)."""
    p = prompt_ids(tok, cfg, user)
    c = encode(tok, completion + special(tok)["eot"])
    ids = (p + c)[: cfg["train"]["max_len"]]
    labels = ([-100] * len(p) + c)[: cfg["train"]["max_len"]]
    return ids, labels


# ---------------------------------------------------------------- hooks

def _hidden(o):
    return o[0] if isinstance(o, tuple) else o


def _replace(o, h):
    return (h,) + tuple(o[1:]) if isinstance(o, tuple) else h


@contextlib.contextmanager
def block_hooks(model, fns: dict):
    """fns: {layer: f(hidden) -> hidden}, applied to the output of decoder block `layer`."""
    blocks = get_blocks(model)
    handles = [blocks[L].register_forward_hook(lambda m, a, o, f=f: _replace(o, f(_hidden(o))))
               for L, f in fns.items()]
    try:
        yield
    finally:
        for h in handles:
            h.remove()


@contextlib.contextmanager
def capture(model, layers):
    store = {}

    def mk(L):
        def f(h):
            store[L] = h
            return h
        return f
    with block_hooks(model, {L: mk(L) for L in layers}):
        yield store


def add_vector(vec: torch.Tensor, prefill_only: bool = False):
    """h <- h + vec at every position (including generated ones unless prefill_only)."""
    def f(h):
        if prefill_only and h.shape[1] == 1:
            return h
        return h + vec.to(h.device, h.dtype)
    return f


def project_out(direction: torch.Tensor):
    """h <- h - (h.u)u with u the unit direction, at every position (computed in fp32)."""
    assert direction.norm() > 0, "project_out: zero direction"
    u = (direction / direction.norm()).float()

    def f(h):
        uu = u.to(h.device)
        hf = h.float()
        return (hf - (hf @ uu)[..., None] * uu).to(h.dtype)
    return f


def clamp_projection(direction: torch.Tensor, value: float):
    """h <- h - ((h.u) - value) u: set the component along unit u to a fixed value (the
    base model's mean projection), a constant-reference version of Blank's replace-with-base."""
    u = (direction / direction.norm()).float()

    def f(h):
        uu = u.to(h.device)
        hf = h.float()
        return (hf - ((hf @ uu) - value)[..., None] * uu).to(h.dtype)
    return f


# ---------------------------------------------------------------- batching

def left_pad(seqs: list[list[int]], pad_id: int, device="cuda"):
    T = max(len(s) for s in seqs)
    ids = torch.full((len(seqs), T), pad_id, dtype=torch.long)
    att = torch.zeros((len(seqs), T), dtype=torch.long)
    for i, s in enumerate(seqs):
        ids[i, T - len(s):] = torch.tensor(s)
        att[i, T - len(s):] = 1
    return ids.to(device), att.to(device)


def sampling_config(tok, max_new_tokens, temperature=1.0, greedy=False, top_p=1.0, top_k=0) -> GenerationConfig:
    stop = [tok.convert_tokens_to_ids(t) for t in special(tok)["stop"]]
    if greedy:
        return GenerationConfig(do_sample=False, max_new_tokens=max_new_tokens,
                                eos_token_id=stop, pad_token_id=tok.pad_token_id,
                                temperature=None, top_p=None, top_k=None)
    # defaults: top_k=0 disables top-k, top_p=1.0 disables nucleus filtering
    return GenerationConfig(do_sample=True, temperature=temperature, top_k=top_k, top_p=top_p,
                            max_new_tokens=max_new_tokens, eos_token_id=stop,
                            pad_token_id=tok.pad_token_id)


@torch.no_grad()
def generate(model, tok, prompts: list[list[int]], *, max_new_tokens: int, batch_size: int,
             seed: int, temperature: float = 1.0, greedy: bool = False, log_every: int = 0,
             top_p: float = 1.0, top_k: int = 0):
    """Sample one completion per prompt (token-id lists). Returns [(text, hit_eos, n_tokens)].

    Batch b is sampled after torch.manual_seed(seed * 1_000_003 + b), so two runs over the
    same prompt list with the same seed use the same RNG stream per batch.
    """
    gc = sampling_config(tok, max_new_tokens, temperature, greedy, top_p, top_k)
    stop = set(gc.eos_token_id)
    out = []
    nb = (len(prompts) + batch_size - 1) // batch_size
    for b in range(nb):
        chunk = prompts[b * batch_size:(b + 1) * batch_size]
        ids, att = left_pad(chunk, tok.pad_token_id)
        torch.manual_seed(seed * 1_000_003 + b)
        gen = model.generate(input_ids=ids, attention_mask=att, generation_config=gc,
                             use_model_defaults=False)
        for row in gen[:, ids.shape[1]:].tolist():
            cut = next((i for i, t in enumerate(row) if t in stop), None)
            toks = row if cut is None else row[:cut]
            out.append((tok.decode(toks, skip_special_tokens=True), cut is not None, len(toks)))
        if log_every and (b + 1) % log_every == 0:
            print(f"  generated batch {b + 1}/{nb}", flush=True)
    return out
