"""
GridSense GNN Inference Engine:
Loads the trained GNN and performs real-time failure risk inference based on
the authoritative India Cascade Dataset.

Inference runs in NumPy (``ml.models.gnn_numpy``) so the API does not need
PyTorch, which keeps it inside Render's 512 MB free-plan memory limit. The
weights come from ``gridsense_gnn.npz``, exported from the PyTorch checkpoint
by ``scripts/export_gnn_numpy.py``.
"""

import os
import json
from typing import Dict, Any, Tuple, Optional
import numpy as np
from ml.models.gnn_numpy import NumpyGridSenseGNN

FEATURE_COLS = [
    'f_load_pct', 'f_temp_c', 'f_voltage_pu_proxy', 'f_capacity_mva', 'f_age_years',
    'f_demand_mw', 'f_gen_mw', 'f_degree', 'f_ambient_c', 'f_headroom_pct',
    'f_stress_multiplier', 'f_load_multiplier', 'f_weather_factor', 'f_hops_from_initiator'
]

class RiskPredictor:
    def __init__(self, model_path: Optional[str] = None, norm_path: Optional[str] = None):
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
        if model_path is None:
            # Releases package model artefacts under ml/trained_models; keep the
            # historical models directory as a compatible development fallback.
            packaged_model = os.path.join(base_dir, "ml", "trained_models", "gridsense_gnn.npz")
            model_path = packaged_model if os.path.exists(packaged_model) else os.path.join(base_dir, "models", "gridsense_gnn.npz")
        if norm_path is None:
            packaged_norm = os.path.join(base_dir, "ml", "trained_models", "feature_norm.json")
            norm_path = packaged_norm if os.path.exists(packaged_norm) else os.path.join(base_dir, "models", "feature_norm.json")

        self.in_channels = len(FEATURE_COLS)
        self.model: Optional[NumpyGridSenseGNN] = None
        self.weights_loaded = False

        self.feat_mean = np.zeros(self.in_channels)
        self.feat_std = np.ones(self.in_channels)

        if os.path.exists(norm_path):
            try:
                with open(norm_path, 'r') as f:
                    nd = json.load(f)
                    self.feat_mean = np.array(nd.get("mean", self.feat_mean))
                    self.feat_std = np.array(nd.get("std", self.feat_std))
            except Exception as e:
                print(f"Notice: using default normalization: {e}")

        if os.path.exists(model_path):
            try:
                self.model = NumpyGridSenseGNN.load(model_path, in_channels=self.in_channels, heads=4)
                self.weights_loaded = True
                print(f"Loaded trained GNN weights from {model_path}")
            except Exception as e:
                print(f"Warning: could not load model weights ({e}).")
        else:
            print(f"Warning: model weights {model_path} not found. Run scripts/export_gnn_numpy.py.")

    def predict(self, grid_state: Dict[str, Any]) -> Dict[str, Any]:
        """
        Takes grid_state dict, constructs graph tensors, and computes node risk probabilities.
        """
        nodes = grid_state.get("nodes", [])
        edges = grid_state.get("edges", [])

        if not nodes:
            return {"node_risk": {}, "time_to_critical": {}, "predicted_failures": [], "cascade_risk_pct": 0.0}

        node_id_to_idx = {n["id"]: idx for idx, n in enumerate(nodes)}
        num_nodes = len(nodes)

        # Build feature matrix matching FEATURE_COLS
        x_list = []
        for n in nodes:
            feats = n.get("features", {})
            f_vals = [
                float(feats.get("load_pct", 35.0)),
                float(feats.get("temperature_c", 35.0)),
                float(feats.get("voltage_pu", 1.0)),
                float(feats.get("capacity_mva", 100.0)),
                float(feats.get("age_years", 10.0)),
                float(feats.get("demand_mw", 25.0)),
                float(feats.get("gen_mw", 0.0)),
                float(feats.get("degree", 2)),
                float(feats.get("ambient_c", 32.0)),
                float(feats.get("headroom_pct", max(0.0, 100.0 - float(feats.get("load_pct", 35.0))))),
                float(feats.get("stress_multiplier", 1.0)),
                float(feats.get("load_multiplier", 1.0)),
                float(feats.get("weather_factor", 1.0)),
                float(feats.get("hops_from_initiator", 0))
            ]
            x_list.append(f_vals)

        raw_x = np.array(x_list)
        norm_x = (raw_x - self.feat_mean) / self.feat_std
        x = norm_x.astype(np.float32)

        # Edges
        edge_indices = []
        edge_attrs = []
        for e in edges:
            src = e.get("source")
            tgt = e.get("target")
            if src in node_id_to_idx and tgt in node_id_to_idx:
                u = node_id_to_idx[src]
                v = node_id_to_idx[tgt]
                # Bi-directional
                edge_indices.append([u, v])
                edge_indices.append([v, u])
                cap = float(e.get("capacity_mva", 100.0)) / 1000.0
                reac = float(e.get("reactance_pu", 0.1))
                length = float(e.get("length_km", 10.0)) / 100.0
                attr = [cap, reac, length]
                edge_attrs.append(attr)
                edge_attrs.append(attr)

        if edge_indices:
            edge_index = np.asarray(edge_indices, dtype=np.int64).T
            edge_attr = np.asarray(edge_attrs, dtype=np.float32)
        else:
            edge_index = np.empty((2, 0), dtype=np.int64)
            edge_attr = None

        if self.model is None:
            raise RuntimeError("GNN weights are not loaded; run scripts/export_gnn_numpy.py")

        out = self.model(x, edge_index, edge_attr)
        raw_probs = out["risk_prob"]
        raw_times = out["time_to_critical"]

        node_risks = {}
        time_to_crit = {}
        predicted_failures = []

        for idx, n in enumerate(nodes):
            nid = n["id"]
            model_prob = float(raw_probs[idx]) if raw_probs.ndim > 0 else float(raw_probs)
            pred_time = float(raw_times[idx]) if raw_times.ndim > 0 else float(raw_times)

            risk = round(min(0.99, max(0.01, model_prob)), 3)
            ttc = round(max(0.5, pred_time), 1)

            node_risks[nid] = risk
            time_to_crit[nid] = ttc

            if risk >= 0.70:
                predicted_failures.append(nid)

        max_risk = max(node_risks.values()) if node_risks else 0.0
        cascade_risk_pct = round(max_risk * 100.0, 1)

        return {
            "node_risk": node_risks,
            "time_to_critical": time_to_crit,
            "predicted_failures": predicted_failures,
            "cascade_risk_pct": cascade_risk_pct
        }
