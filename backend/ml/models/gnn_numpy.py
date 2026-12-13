"""
GridSense GNN inference in pure NumPy.

A line-for-line port of the eval-mode forward pass of ``GridSenseGNN`` in
``ml/models/gnn.py``. The deployed API runs this instead of PyTorch: importing
torch alone costs ~200 MB of RAM, which pushes the API past the 512 MB limit of
Render's free plan. Training still uses the PyTorch model; after retraining,
run ``python scripts/export_gnn_numpy.py`` to refresh the weights file.

Dropout is a no-op at inference time, so it is left out.
"""

from __future__ import annotations

from typing import Dict, Optional

import numpy as np

LAYER_NORM_EPS = 1e-5


def _linear(x: np.ndarray, weight: np.ndarray, bias: Optional[np.ndarray] = None) -> np.ndarray:
    out = x @ weight.T
    return out + bias if bias is not None else out


def _layer_norm(x: np.ndarray, weight: np.ndarray, bias: np.ndarray) -> np.ndarray:
    mean = x.mean(axis=-1, keepdims=True)
    var = x.var(axis=-1, keepdims=True)
    return (x - mean) / np.sqrt(var + LAYER_NORM_EPS) * weight + bias


def _relu(x: np.ndarray) -> np.ndarray:
    return np.maximum(x, 0.0)


def _softplus(x: np.ndarray) -> np.ndarray:
    # Matches torch.nn.Softplus(beta=1, threshold=20).
    return np.where(x > 20.0, x, np.log1p(np.exp(np.minimum(x, 20.0))))


def _sigmoid(x: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-x))


class NumpyGridSenseGNN:
    """Eval-mode GridSenseGNN that reads the weights exported to an ``.npz`` file."""

    def __init__(self, weights: Dict[str, np.ndarray], in_channels: int = 14, heads: int = 4):
        self.w = {k: np.asarray(v, dtype=np.float32) for k, v in weights.items()}
        self.in_channels = in_channels
        self.heads = heads

    @classmethod
    def load(cls, path: str, in_channels: int = 14, heads: int = 4) -> "NumpyGridSenseGNN":
        with np.load(path) as data:
            weights = {k: data[k] for k in data.files}
        return cls(weights, in_channels=in_channels, heads=heads)

    def _attention(self, prefix: str, x: np.ndarray, edge_index: np.ndarray, edge_attr: Optional[np.ndarray]) -> np.ndarray:
        w = self.w
        num_nodes = x.shape[0]
        out_features = w[f"{prefix}.bias"].shape[0]
        head_dim = out_features // self.heads

        h_src = _linear(x, w[f"{prefix}.lin_src.weight"]).reshape(-1, self.heads, head_dim)
        h_dst = _linear(x, w[f"{prefix}.lin_dst.weight"]).reshape(-1, self.heads, head_dim)

        if edge_index.size == 0:
            return h_dst.reshape(-1, out_features) + w[f"{prefix}.bias"]

        src, dst = edge_index[0], edge_index[1]
        att_src = w[f"{prefix}.att_src"]  # [1, heads, head_dim]
        att_dst = w[f"{prefix}.att_dst"]

        alpha = (h_src[src] * att_src).sum(axis=-1) + (h_dst[dst] * att_dst).sum(axis=-1)
        alpha = np.where(alpha > 0, alpha, 0.2 * alpha)  # leaky_relu(0.2)

        edge_key = f"{prefix}.lin_edge.weight"
        if edge_key in w and edge_attr is not None:
            edge_emb = _linear(edge_attr, w[edge_key]).reshape(-1, self.heads, head_dim)
            alpha = alpha + (edge_emb * att_src).sum(axis=-1)

        alpha_exp = np.exp(alpha - alpha.max())
        denom = np.zeros((num_nodes, self.heads), dtype=alpha_exp.dtype)
        np.add.at(denom, dst, alpha_exp)
        alpha_norm = alpha_exp / (denom + 1e-12)[dst]

        msg = h_src[src] * alpha_norm[..., None]
        out = np.zeros((num_nodes, self.heads, head_dim), dtype=msg.dtype)
        np.add.at(out, dst, msg)
        return out.reshape(num_nodes, out_features) + w[f"{prefix}.bias"]

    def _head(self, prefix: str, h: np.ndarray) -> np.ndarray:
        w = self.w
        hidden = _relu(_linear(h, w[f"{prefix}.0.weight"], w[f"{prefix}.0.bias"]))
        return _linear(hidden, w[f"{prefix}.3.weight"], w[f"{prefix}.3.bias"]).squeeze(-1)

    def forward(self, x: np.ndarray, edge_index: np.ndarray, edge_attr: Optional[np.ndarray] = None) -> Dict[str, np.ndarray]:
        w = self.w
        x = np.asarray(x, dtype=np.float32)
        if x.ndim == 1:
            x = x[None, :]
        if x.shape[-1] < self.in_channels:
            x = np.concatenate([x, np.zeros((x.shape[0], self.in_channels - x.shape[-1]), dtype=np.float32)], axis=-1)
        elif x.shape[-1] > self.in_channels:
            x = x[:, : self.in_channels]
        edge_index = np.asarray(edge_index, dtype=np.int64).reshape(2, -1)
        if edge_attr is not None:
            edge_attr = np.asarray(edge_attr, dtype=np.float32)

        h = _relu(_layer_norm(_linear(x, w["node_proj.weight"], w["node_proj.bias"]), w["norm0.weight"], w["norm0.bias"]))
        for i in (1, 2, 3):
            h_res = h
            h = self._attention(f"conv{i}", h, edge_index, edge_attr)
            h = _relu(_layer_norm(h, w[f"norm{i}.weight"], w[f"norm{i}.bias"])) + h_res

        risk_logits = self._head("risk_head", h)
        return {
            "risk_logits": risk_logits,
            "risk_prob": _sigmoid(risk_logits),
            "time_to_critical": _softplus(self._head("time_head", h)),
            "peak_loading": self._head("peak_load_head", h),
            "node_embeddings": h,
        }

    __call__ = forward
