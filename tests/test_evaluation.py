import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
import db
from main import app
from curriculum import CHALLENGES

SOLUTIONS = {
    "confusion_counts": """def confusion_counts(scores, labels, threshold):
    result = [0, 0, 0, 0]
    for score, label in zip(scores, labels):
        result[2 * (score < threshold) + (1 - label)] += 1
    return result""",
    "precision_recall": """def precision_recall(tp, fp, fn):
    return [round(tp/n, 3) if n else 0 for n in (tp+fp, tp+fn)]""",
}


@pytest.mark.parametrize("name", SOLUTIONS)
def test_lesson(name, tmp_path, monkeypatch):
    monkeypatch.setattr(db, "DB_PATH", tmp_path / "metrics.db")
    with TestClient(app) as client:
        lesson = client.get("/api/challenge/" + name).json()
        request = {"challenge_id": name, "code": lesson["starter_code"]}
        assert not client.post("/api/run", json=request).json()["overall_passed"]
        request["code"] = SOLUTIONS[name]
        assert client.post("/api/run", json=request).json()["overall_passed"]
        assert db.get_stats().mastery_percentage == round(100 / len(CHALLENGES), 1)
        result = client.post("/api/fuzz", json=request).json()
        assert result["all_invariants_held"] and result["total_fuzz_tests"] == 3
