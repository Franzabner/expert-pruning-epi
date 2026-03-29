"""
epi_curve.py — EPI curve analysis for expert pruning.

Loads results from all surgery runs, identifies the EPI minimum
(efficient operating point), and compares to accuracy-optimal depth.

Status: Skeleton — awaiting measurement data.

Author: Francisco Abner, YOSO-YAi LLC
License: MIT
"""

from __future__ import annotations

import json
from pathlib import Path
from dataclasses import dataclass
from typing import Optional


@dataclass
class CurvePoint:
    """Single point on the EPI curve."""
    experts_dropped: int
    layer_target: str
    epi: float
    joules_per_token: float
    accuracy: float
    surgery_id: str


def load_results(results_dir: Path) -> list[CurvePoint]:
    """Load all EPI results from the surgery-runs directory."""
    points = []
    for json_file in sorted(results_dir.glob("**/epi_*.json")):
        with open(json_file) as f:
            data = json.load(f)
        points.append(CurvePoint(
            experts_dropped=data.get("metadata", {}).get("experts_dropped", 0),
            layer_target=data.get("metadata", {}).get("layer_target", "all"),
            epi=data["epi"],
            joules_per_token=data["joules_per_token"],
            accuracy=data["accuracy_composite"],
            surgery_id=data.get("surgery", "unknown"),
        ))
    return points


def find_epi_minimum(points: list[CurvePoint], layer_target: str = "all") -> Optional[CurvePoint]:
    """Find the point with minimum EPI for a given layer target."""
    filtered = [p for p in points if p.layer_target == layer_target]
    if not filtered:
        return None
    return min(filtered, key=lambda p: p.epi)


def find_accuracy_maximum(points: list[CurvePoint], layer_target: str = "all") -> Optional[CurvePoint]:
    """Find the point with maximum accuracy for a given layer target (excluding baseline)."""
    filtered = [p for p in points if p.layer_target == layer_target and p.experts_dropped > 0]
    if not filtered:
        return None
    return max(filtered, key=lambda p: p.accuracy)


def compare_optima(points: list[CurvePoint], layer_target: str = "all") -> dict:
    """
    Compare EPI-optimal vs accuracy-optimal pruning depth.

    Returns dict with both optima and whether they diverge.
    """
    epi_opt = find_epi_minimum(points, layer_target)
    acc_opt = find_accuracy_maximum(points, layer_target)

    if epi_opt is None or acc_opt is None:
        return {"divergence": None, "epi_optimal": None, "accuracy_optimal": None}

    return {
        "epi_optimal": {
            "experts_dropped": epi_opt.experts_dropped,
            "epi": epi_opt.epi,
            "accuracy": epi_opt.accuracy,
        },
        "accuracy_optimal": {
            "experts_dropped": acc_opt.experts_dropped,
            "epi": acc_opt.epi,
            "accuracy": acc_opt.accuracy,
        },
        "divergence": epi_opt.experts_dropped != acc_opt.experts_dropped,
    }


if __name__ == "__main__":
    print("epi_curve.py")
    print("Status: Skeleton — awaiting measurement data (May 2026)")
