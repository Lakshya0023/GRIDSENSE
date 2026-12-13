"""
Tests for the compact dataset caches that keep the API inside Render's 512 MB.

The large demo tables are no longer held as lists of dicts; these tests pin
down that the endpoints still return the same rows and fields.
"""

import os
import sys

import pandas as pd
from fastapi.testclient import TestClient

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import backend.api.main as api_main
from backend.main import app

client = TestClient(app)
DATASETS = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "ml", "datasets"))


def test_assessment_returns_all_telemetry_rows_for_its_scenario():
    scenario_id = "IND-S00042"
    expected = pd.read_csv(os.path.join(DATASETS, "synthetic_telemetry_5min.csv"))
    expected = expected[expected["scenario_id"] == scenario_id]

    response = client.get(f"/api/assessments/{scenario_id}")
    assert response.status_code == 200
    telemetry = response.json()["telemetry_5min"]

    assert len(telemetry) == len(expected) > 0
    assert {row["scenario_id"] for row in telemetry} == {scenario_id}
    assert [row["timestamp"] for row in telemetry] == expected["timestamp"].tolist()
    assert isinstance(telemetry[0]["load_pct"], float)
    assert response.json()["operating_context"]["scenario_id"] == scenario_id


def test_realtime_feed_uses_only_transformer_profiles():
    api_main.load_asset_profiles()
    profiles = pd.read_csv(os.path.join(DATASETS, "synthetic_asset_profiles.csv"))
    transformer_ids = set(profiles.loc[profiles["asset_class"] == "transformer", "asset_id"])

    assert len(api_main.TRANSFORMER_PROFILES) == len(transformer_ids)
    assert set(api_main.TRANSFORMER_PROFILES[0]) == set(api_main.TRANSFORMER_PROFILE_FIELDS)

    feed = client.get("/api/realtime/transformers?limit=12").json()["transformers"]
    assert len(feed) == 12
    assert all(asset["asset_id"] in transformer_ids for asset in feed)


def test_alert_log_is_capped(tmp_path, monkeypatch):
    monkeypatch.setattr(api_main, "ALERT_WORKFLOW_JSON", str(tmp_path / "alerts.json"))
    alerts = {
        f"TX-{n:04d}": {"asset_id": f"TX-{n:04d}", "updated_at": f"2026-12-13T12:{n // 60 % 60:02d}:{n % 60:02d}+00:00"}
        for n in range(api_main.MAX_STORED_ALERTS + 50)
    }
    api_main._write_alerts(alerts)
    stored = api_main._read_alerts()

    assert len(stored) == api_main.MAX_STORED_ALERTS
    newest = sorted(alerts, key=lambda key: alerts[key]["updated_at"], reverse=True)[: api_main.MAX_STORED_ALERTS]
    assert set(stored) == set(newest)
