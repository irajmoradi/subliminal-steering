import pytest
import torch

from sublim.stage2_train import make_optimizer
from sublim.stage2x_sgd_grid import pick_lr


def test_make_optimizer():
    p = [torch.nn.Parameter(torch.zeros(2))]
    base = dict(lr=0.1, weight_decay=0.0)
    assert isinstance(make_optimizer(base, p), torch.optim.AdamW)
    sgd = make_optimizer({**base, "optimizer": "sgd"}, p)
    assert type(sgd) is torch.optim.SGD and sgd.param_groups[0]["momentum"] == 0.0
    with pytest.raises(ValueError):
        make_optimizer({**base, "optimizer": "rmsprop"}, p)


def test_pick_lr():
    assert pick_lr({0.1: 0.9, 0.3: 0.6, 1.0: 0.4}, 0.57) == 0.3
    assert pick_lr({0.1: 0.9, 1.0: None}, 0.57) == 0.1      # diverged points are never picked
    assert pick_lr({0.1: None}, 0.57) is None
