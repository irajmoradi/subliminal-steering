"""Attach trained LoRA student checkpoints to one base model and switch between them."""

from pathlib import Path

from peft import PeftModel, set_peft_model_state_dict
from safetensors.torch import load_file

from .utils import out_path


def ckpt_path(cfg, student, epoch):
    return str(out_path(cfg, "checkpoints", student, f"epoch{epoch}"))


def attach(model, cfg, names: list[tuple[str, int]]):
    """names: [(student, epoch)]. Returns a PeftModel with adapters named f"{student}_e{epoch}".
    Use pm.set_adapter(name) to switch; `with pm.disable_adapter():` gives the base model."""
    pm = None
    for s, e in names:
        an = f"{s}_e{e}"
        if pm is None:
            pm = PeftModel.from_pretrained(model, ckpt_path(cfg, s, e), adapter_name=an)
        else:
            pm.load_adapter(ckpt_path(cfg, s, e), adapter_name=an)
            # load_adapter rounds the LoRA weights through the base dtype (bf16) before casting
            # to fp32; reload them from the file so every adapter matches a fresh load exactly
            r = set_peft_model_state_dict(pm, load_file(Path(ckpt_path(cfg, s, e)) / "adapter_model.safetensors"),
                                          adapter_name=an)
            assert not [k for k in r.unexpected_keys if "lora_" in k], r.unexpected_keys
    pm.eval()
    pm.requires_grad_(False)
    return pm
