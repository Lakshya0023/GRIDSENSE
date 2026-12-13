"""
Export the trained PyTorch GNN checkpoint to a NumPy ``.npz`` file.

The deployed API runs the GNN in NumPy (``backend/ml/models/gnn_numpy.py``) so
it does not need PyTorch at runtime. Run this after every retrain:

    python scripts/export_gnn_numpy.py
"""

import os

import numpy as np
import torch

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MODEL_DIR = os.path.join(ROOT, "backend", "ml", "trained_models")
SRC = os.path.join(MODEL_DIR, "gridsense_gnn.pt")
DST = os.path.join(MODEL_DIR, "gridsense_gnn.npz")


def main() -> None:
    state = torch.load(SRC, map_location="cpu", weights_only=False)
    arrays = {name: tensor.detach().cpu().numpy().astype(np.float32) for name, tensor in state.items()}
    np.savez_compressed(DST, **arrays)
    print(f"Wrote {len(arrays)} tensors to {DST} ({os.path.getsize(DST) / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
