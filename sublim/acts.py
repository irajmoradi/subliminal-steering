"""Mean residual-stream activations over named position sets.

An "item" is (token_ids, {set_name: [absolute positions in token_ids]}). Batches are
left-padded, so positions are shifted by the pad length; every set is therefore aligned
by its offset from the END of the input, which is what makes owl-prompted and neutral
inputs comparable token-for-token (the system prompt only changes the left part).

Position sets used in this project:
  P_last : the last prompt token (end of the assistant header; Blank's "assistant tag")
  P_user : user span through the end of the assistant header (Llama: from the user-turn
           header; Gemma: from the first user-content token). Never any system tokens.
  P_comp : completion tokens of a teacher-forced completion
"""

import torch

from .model import capture, encode, left_pad, prompt_ids, user_start


def prompt_item(tok, cfg, user, system=None):
    """P_user = the user span of the neutral rendering, taken as the same number of final
    tokens in this rendering; asserts those tokens are identical, so a system prompt can
    never leak into P_user (matters for Gemma, where it sits inside the user turn)."""
    ids = prompt_ids(tok, cfg, user, system)
    neutral = ids if system is None else prompt_ids(tok, cfg, user)
    n = len(neutral) - user_start(tok, neutral)
    assert ids[-n:] == neutral[-n:], "P_user tokens differ between owl and neutral rendering"
    return ids, {"P_last": [len(ids) - 1], "P_user": list(range(len(ids) - n, len(ids)))}


def comp_item(tok, cfg, user, completion, system=None):
    p = prompt_ids(tok, cfg, user, system)
    c = encode(tok, completion)
    return p + c, {"P_comp": list(range(len(p), len(p) + len(c)))}


@torch.no_grad()
def mean_acts(model, tok, items, layers, batch_size, per_item=False):
    """Token-weighted mean of block outputs over each position set.

    Returns {set: tensor [len(layers), d]} (fp32, CPU), or with per_item=True
    {set: tensor [n_items, len(layers), d]} (mean over that item's positions).
    """
    sets = sorted({s for _, d in items for s in d})
    sums, counts, per = {}, {}, {s: [] for s in sets}
    for b in range(0, len(items), batch_size):
        chunk = items[b:b + batch_size]
        ids, att = left_pad([it[0] for it in chunk], tok.pad_token_id)
        T = ids.shape[1]
        masks = {}
        for s in sets:
            M = torch.zeros(len(chunk), T, device=ids.device)
            for i, (seq, d) in enumerate(chunk):
                off = T - len(seq)
                for p in d.get(s, []):
                    M[i, off + p] = 1.0
            masks[s] = M
        with capture(model, layers) as st:
            model(input_ids=ids, attention_mask=att, use_cache=False)
        for s, M in masks.items():
            stack = torch.stack([torch.einsum("bt,btd->bd", M, st[L].float()) for L in layers], 1)
            if per_item:
                per[s].append((stack / M.sum(1).clamp(min=1)[:, None, None]).cpu())
            else:
                sums[s] = sums.get(s, 0) + stack.sum(0)
                counts[s] = counts.get(s, 0) + M.sum().item()
        del st
    if per_item:
        return {s: torch.cat(v) for s, v in per.items()}
    return {s: (sums[s] / counts[s]).cpu() for s in sets}


def cos_layers(a: torch.Tensor, b: torch.Tensor) -> list[float]:
    """Per-layer cosine similarity between two [L, d] tensors."""
    return torch.nn.functional.cosine_similarity(a.float(), b.float(), dim=-1).tolist()
