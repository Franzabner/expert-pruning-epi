"""
plot_epi_curve.py — Generate the EPI curve figure for the paper.

Plots EPI vs experts dropped for all three layer targeting strategies.
Marks the efficient operating point (EPI minimum) on each curve.

Status: Skeleton — awaiting measurement data.

Author: Francisco Abner, YOSO-YAi LLC
License: MIT
"""

from __future__ import annotations

from pathlib import Path
from typing import Optional

# Plotting imports will be activated when data is available
# import matplotlib.pyplot as plt
# import numpy as np
# from epibench.plotting.style import apply_yosoyai_theme


RESULTS_DIR = Path(__file__).parent.parent.parent / "data" / "surgery-runs"
FIGURES_DIR = Path(__file__).parent.parent.parent / "figures"

LAYER_TARGETS = {
    "all": {"label": "All Layers", "color": "#C9A84C", "marker": "o"},
    "early": {"label": "Early Layers (0-25%)", "color": "#5B9BD5", "marker": "s"},
    "late": {"label": "Late Layers (75-100%)", "color": "#E87D4F", "marker": "^"},
}


def plot_epi_curves(output: Optional[Path] = None) -> None:
    """
    Generate multi-series EPI curve: EPI vs experts dropped.

    Three series: all layers, early only, late only.
    Minimum EPI point marked on each curve.
    """
    # TODO: Implement when data is available
    # 1. Load results from RESULTS_DIR
    # 2. Group by layer_target
    # 3. Plot each series with distinct color/marker
    # 4. Mark EPI minimum on each curve
    # 5. Add baseline as horizontal dashed line
    # 6. Save to FIGURES_DIR
    raise NotImplementedError("Pending measurement data")


def plot_accuracy_vs_epi_divergence(output: Optional[Path] = None) -> None:
    """
    Side-by-side: accuracy-optimal depth vs EPI-optimal depth.

    Shows whether the two optima coincide or diverge.
    """
    raise NotImplementedError("Pending measurement data")


def plot_pareto_all_configs(output: Optional[Path] = None) -> None:
    """
    Pareto frontier: accuracy vs J/token for all 25 configurations.

    Uses epi-bench ParetoPlotter with surgery labels.
    """
    raise NotImplementedError("Pending measurement data")


if __name__ == "__main__":
    print("plot_epi_curve.py")
    print("Status: Skeleton — awaiting measurement data (May 2026)")
    print(f"Results dir: {RESULTS_DIR}")
    print(f"Figures dir: {FIGURES_DIR}")
