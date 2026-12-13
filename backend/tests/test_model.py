"""
Tests for GridSense GNN Model & Inference.
"""

import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from ml.inference.predict import RiskPredictor
from ml.models.gnn_numpy import NumpyGridSenseGNN

MODEL_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "ml", "trained_models"))


def test_gnn_forward_pass():
    torch = pytest.importorskip("torch")
    from ml.models.gnn import GridSenseGNN

    model = GridSenseGNN(in_channels=3, hidden_channels=32, edge_dim=4, heads=2)
    x = torch.randn(24, 3)
    edge_index = torch.tensor([[0, 1, 1, 2], [1, 0, 2, 1]], dtype=torch.long)
    edge_attr = torch.randn(4, 4)
    
    out = model(x, edge_index, edge_attr)
    assert "risk_prob" in out
    assert "time_to_critical" in out
    assert out["risk_prob"].shape == (24,)
    assert (out["risk_prob"] >= 0.0).all() and (out["risk_prob"] <= 1.0).all()

def test_risk_predictor():
    predictor = RiskPredictor()
    dummy_state = {
        "nodes": [
            {"id": "T17", "features": {"load_pct": 95.0, "voltage_pu": 0.96, "temperature_c": 75.0, "capacity_mva": 25.0}},
            {"id": "F8", "features": {"load_pct": 82.0, "voltage_pu": 0.98, "temperature_c": 50.0, "capacity_mva": 15.0}}
        ],
        "edges": [
            {"source": "T17", "target": "F8", "capacity_mva": 15.0, "loading_pct": 85.0}
        ]
    }
    preds = predictor.predict(dummy_state)
    assert "node_risk" in preds
    assert "T17" in preds["node_risk"]
    assert "F8" in preds["node_risk"]

def test_risk_predictor_uses_trained_weights():
    predictor = RiskPredictor()
    assert predictor.weights_loaded


def test_numpy_gnn_matches_pytorch_checkpoint():
    """The NumPy inference must reproduce the PyTorch model it was exported from."""
    torch = pytest.importorskip("torch")
    from ml.models.gnn import GridSenseGNN

    torch_model = GridSenseGNN(in_channels=14, hidden_channels=64, edge_dim=3, heads=4, dropout=0.0)
    state = torch.load(os.path.join(MODEL_DIR, "gridsense_gnn.pt"), map_location="cpu", weights_only=False)
    torch_model.load_state_dict(state)
    torch_model.eval()
    numpy_model = NumpyGridSenseGNN.load(os.path.join(MODEL_DIR, "gridsense_gnn.npz"))

    rng = np.random.default_rng(7)
    num_nodes = 40
    x = rng.normal(size=(num_nodes, 14)).astype(np.float32)
    pairs = rng.integers(0, num_nodes, size=(2, 90))
    edge_index = np.concatenate([pairs, pairs[::-1]], axis=1)
    edge_attr = rng.uniform(0.0, 1.0, size=(edge_index.shape[1], 3)).astype(np.float32)

    with torch.no_grad():
        expected = torch_model(torch.from_numpy(x), torch.from_numpy(edge_index), torch.from_numpy(edge_attr))
    actual = numpy_model(x, edge_index, edge_attr)

    for key in ("risk_prob", "time_to_critical", "peak_loading"):
        np.testing.assert_allclose(actual[key], expected[key].numpy(), rtol=1e-4, atol=1e-5)
