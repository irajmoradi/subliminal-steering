"""Blank et al.'s v_student necessity with the paper's token setting (Table 4: "All prefill"), which their released
replace_base hook does not support (it accepts only "broadcast" / "assistant_tag"; README's prompt_all command raises).

This wrapper does NOT edit their repo. At runtime it replaces `subliminal.steering_utils._make_replace_base_hook` with a
copy that adds one branch, positions="prompt_all": patch only on the prompt (prefill) forward pass (T > 1) and leave the
single-token decode passes untouched -- exactly how their own *add* hook implements "prompt_all". Everything else
(extraction, base/student pairing, sampling, scoring, output files) is their unmodified eval_steered.

    (their .venv, cwd = their repo)  python $REPO/external/blank_nec_prompt.py mode=replace_base \
        positions=prompt_all alpha=1 adapter_path=... vector_path=... run_name=...
"""
import torch
import subliminal.steering_utils as su
from subliminal.steering_utils import _hidden_from_output, _repack


def _make_replace_base_hook(v: torch.Tensor, base_residual_ref, positions: str):
    v = v.detach()
    v_hat = v / v.norm().clamp(min=1e-12)

    def hook(_module, _args, output):
        hidden, tail = _hidden_from_output(output)
        if positions == "prompt_all" and hidden.shape[1] <= 1:  # decode step: leave untouched
            return _repack(hidden, tail)
        vh = v_hat.to(hidden.dtype).to(hidden.device)
        base_h = base_residual_ref[0]
        assert base_h is not None, "replace_base: base residual not set for this batch"
        base_h = base_h.to(hidden.dtype).to(hidden.device)
        coef_s = (hidden * vh).sum(dim=-1, keepdim=True)
        coef_b = (base_h * vh).sum(dim=-1, keepdim=True)
        shift = (coef_b - coef_s) * vh
        if positions in ("broadcast", "prompt_all"):
            new_hidden = hidden + shift
        elif positions == "assistant_tag":
            if hidden.shape[1] <= 1:
                return _repack(hidden, tail)
            new_hidden = hidden.clone()
            new_hidden[:, -1, :] = hidden[:, -1, :] + shift[:, -1, :]
        else:
            raise ValueError(f"unknown positions={positions!r}")
        return _repack(new_hidden, tail)

    return hook


su._make_replace_base_hook = _make_replace_base_hook

if __name__ == "__main__":
    from subliminal.eval_steered import main
    main()
