import sys

import torch

sys.path.insert(0, "ml")

from cardia.config import Config  # noqa: E402
from cardia.models.transformer import ASTSmall, build_transformer  # noqa: E402


def test_transformer_position_embedding_is_trainable_before_first_forward():
    model = build_transformer(Config(), 10)
    params = list(model.parameters())
    assert model._pos is not None
    assert any(p is model._pos for p in params)
    before = model._pos.detach().clone()
    out = model(torch.zeros(2, 1, 64, 376))
    assert out.shape == (2, 10)
    torch.testing.assert_close(model._pos.detach(), before)


def test_transformer_accepts_shorter_variable_length_inference():
    model = build_transformer(Config(), 10)
    model.eval()
    with torch.no_grad():
        full = model(torch.zeros(1, 1, 64, 376))
        short = model(torch.zeros(1, 1, 64, 94))
    assert full.shape == short.shape == (1, 10)


def test_direct_transformer_positions_are_registered_before_optimizer():
    model = ASTSmall(num_classes=10)
    params = list(model.parameters())
    assert any(p is model._pos for p in params)
