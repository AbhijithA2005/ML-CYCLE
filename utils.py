"""
utils.py
Utility functions for data loading, preprocessing, and visualization helpers.
Team: Ajay GR, Anisha Gauri, Anushri Catherine, Anvik C Shetty
"""

import pandas as pd
import numpy as np
import streamlit as st
from sklearn.datasets import load_iris, load_breast_cancer
import matplotlib.pyplot as plt
import seaborn as sns


def load_builtin_dataset(name):
    """
    Load a built-in sklearn dataset by name.

    Parameters
    ----------
    name : str
        Either 'Iris' or 'Breast Cancer Wisconsin'

    Returns
    -------
    df : pd.DataFrame
        Full dataframe with features and target column.
    target_names : list
        List of class label names.
    """
    if name == "Iris":
        data = load_iris()
    elif name == "Breast Cancer Wisconsin":
        data = load_breast_cancer()
    else:
        raise ValueError(f"Unknown dataset: {name}")

    df = pd.DataFrame(data.data, columns=data.feature_names)
    df["target"] = data.target
    target_names = list(data.target_names)
    return df, target_names


def load_csv_dataset(uploaded_file):
    """
    Load a user-uploaded CSV file.

    Parameters
    ----------
    uploaded_file : UploadedFile
        Streamlit uploaded file object.

    Returns
    -------
    df : pd.DataFrame
        Loaded dataframe.
    target_names : list
        Unique values in the last column (assumed target).
    """
    df = pd.read_csv(uploaded_file)
    # Assume last column is the target
    target_col = df.columns[-1]
    df = df.rename(columns={target_col: "target"})
    target_names = [str(v) for v in sorted(df["target"].unique())]
    return df, target_names


def get_dataset_info(df, target_names):
    """
    Compute summary statistics for a dataset.

    Returns
    -------
    info : dict
        Contains shape, feature_names, class_distribution, missing_values.
    """
    feature_cols = [c for c in df.columns if c != "target"]
    class_dist = df["target"].value_counts().to_dict()

    # Map numeric target to target names if possible
    readable_dist = {}
    for k, v in class_dist.items():
        if isinstance(k, (int, np.integer)) and k < len(target_names):
            readable_dist[target_names[int(k)]] = v
        else:
            readable_dist[str(k)] = v

    return {
        "shape": df.shape,
        "feature_names": feature_cols,
        "class_distribution": readable_dist,
        "missing_values": int(df.isnull().sum().sum()),
    }


# ──────────────────────────────────────────────────────────
# Light-theme chart helpers  (Deep Tech Indigo Palette)
# ──────────────────────────────────────────────────────────

_INDIGO = "#6366f1"
_INDIGO_LIGHT = "#a5b4fc"
_SLATE_800 = "#1e293b"
_SLATE_500 = "#64748b"


def _apply_light_theme(ax):
    """Style an axes to match the Deep Tech light theme."""
    ax.set_facecolor("white")
    ax.tick_params(colors=_SLATE_500, labelsize=7)
    for spine in ax.spines.values():
        spine.set_visible(False)


def plot_class_distribution(class_dist):
    """Create a compact bar chart of class distribution."""
    fig, ax = plt.subplots(figsize=(4.5, 2.6))
    fig.patch.set_facecolor("white")
    keys = list(class_dist.keys())
    vals = list(class_dist.values())
    n = len(keys)
    palette = [_INDIGO if i == vals.index(max(vals)) else _INDIGO_LIGHT for i in range(n)]
    bars = ax.bar(keys, vals, color=palette, edgecolor="white", linewidth=1, width=0.55)
    ax.set_ylabel("Count", fontsize=8, color=_SLATE_500)
    _apply_light_theme(ax)

    for bar, val in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + max(vals) * 0.02,
                str(val), ha="center", va="bottom", fontsize=8, fontweight="600", color=_SLATE_800)

    plt.tight_layout()
    return fig


def plot_feature_distributions(df_before, df_after, scaler_name, n_features=2):
    """Plot compact before/after distributions (max 2 features)."""
    n_features = min(n_features, 2)
    feature_cols = df_before.columns[:n_features]
    fig, axes = plt.subplots(n_features, 2, figsize=(7.5, 2.2 * n_features))
    fig.patch.set_facecolor("white")

    if n_features == 1:
        axes = axes.reshape(1, -1)

    for i, col in enumerate(feature_cols):
        short = col if len(col) <= 18 else col[:16] + "..."
        # Before
        axes[i, 0].hist(df_before[col], bins=15, color=_INDIGO_LIGHT, alpha=0.9,
                        edgecolor="white", linewidth=0.5)
        axes[i, 0].set_title(f"{short}  (Before)", fontsize=7.5, fontweight="600", color=_SLATE_800)
        _apply_light_theme(axes[i, 0])

        # After
        axes[i, 1].hist(df_after[col], bins=15, color=_INDIGO, alpha=0.85,
                        edgecolor="white", linewidth=0.5)
        axes[i, 1].set_title(f"{short}  (After {scaler_name})", fontsize=7.5, fontweight="600", color=_SLATE_800)
        _apply_light_theme(axes[i, 1])

    plt.tight_layout()
    return fig


# ──────────────────────────────────────────────────────────
# HTML-based confusion matrix  (matches reference design)
# ──────────────────────────────────────────────────────────

def render_confusion_matrix_html(cm, class_names):
    """
    Return an HTML string rendering the confusion matrix as a CSS grid.
    Diagonal: Black bg + Lime text.
    Medium: Yellow bg + Black text.
    Low/Zero: Grey bg + Muted text.
    """
    n = len(class_names)
    grid_cols = n + 1
    max_val = cm.max() if cm.size > 0 else 1

    cells = []
    # Top-left empty cell
    cells.append('<div class="mx-cell mx-head"></div>')
    
    # Header row (predicted)
    for name in class_names:
        short = name if len(name) <= 8 else name[:6] + ".."
        cells.append(f'<div class="mx-cell mx-head" title="{name}">{short}</div>')
    
    # Data rows
    for i in range(n):
        # Row label (actual)
        short = class_names[i] if len(class_names[i]) <= 8 else class_names[i][:6] + ".."
        cells.append(f'<div class="mx-cell mx-head" title="{class_names[i]}">{short}</div>')
        
        for j in range(n):
            val = int(cm[i][j])
            cls = "mx-lo"
            if i == j:
                cls = "mx-hi"
            elif val > max_val * 0.2:
                cls = "mx-med"
            
            cells.append(f'<div class="mx-cell {cls}">{val}</div>')

    grid_style = f"display: grid; grid-template-columns: repeat({grid_cols}, 48px); gap: 6px;"
    return f'<div class="matrix-wrap" style="{grid_style}">{"".join(cells)}</div>'


# ──────────────────────────────────────────────────────────
# HTML-based classification report  (progress-bar style)
# ──────────────────────────────────────────────────────────

def render_classification_report_html(report_dict, target_names):
    """
    Return HTML rendering per-class and macro/weighted metrics as
    labeled progress bars.
    """
    # Collect per-class + macro avg
    rows = []
    for name in target_names:
        if name in report_dict:
            d = report_dict[name]
            rows.append((name, d.get("precision", 0), d.get("recall", 0), d.get("f1-score", 0)))
    # Weighted avg
    if "weighted avg" in report_dict:
        w = report_dict["weighted avg"]
        rows.append(("Weighted Avg", w.get("precision", 0), w.get("recall", 0), w.get("f1-score", 0)))

    def bar(label, value):
        pct = value * 100
        return (
            f'<div style="margin-bottom:14px;">'
            f'  <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:5px;">'
            f'    <span style="font-size:12px;font-weight:600;color:#1e293b;">{label}</span>'
            f'    <span style="font-family:\'JetBrains Mono\',monospace;font-size:11px;'
            f'          font-weight:700;color:#6366f1;">{value:.3f}</span>'
            f'  </div>'
            f'  <div style="width:100%;height:7px;background:#f1f5f9;border-radius:4px;overflow:hidden;">'
            f'    <div style="width:{pct}%;height:100%;background:#6366f1;border-radius:4px;"></div>'
            f'  </div>'
            f'</div>'
        )

    html = ""
    for (name, prec, rec, f1) in rows:
        short = name if len(name) <= 14 else name[:12] + ".."
        html += (
            f'<div style="margin-bottom:6px;padding-bottom:6px;'
            f'border-bottom:1px solid rgba(195,198,215,0.1);">'
            f'<div style="font-size:10px;font-weight:700;text-transform:uppercase;'
            f'letter-spacing:1px;color:#64748b;margin-bottom:8px;">{short}</div>'
            f'{bar("Precision", prec)}'
            f'{bar("Recall", rec)}'
            f'{bar("F1-Score", f1)}'
            f'</div>'
        )

    return (
        f'<div style="background:#ffffff;border-radius:12px;padding:20px 18px;'
        f'border:1px solid rgba(195,198,215,0.15);">{html}</div>'
    )


def plot_confusion_matrix(cm, class_names):
    """Matplotlib confusion matrix heatmap (light themed fallback)."""
    n = len(class_names)
    size = max(3, min(5, 1.2 * n))
    fig, ax = plt.subplots(figsize=(size, size * 0.85))
    fig.patch.set_facecolor("white")
    sns.heatmap(cm, annot=True, fmt="d", cmap="Purples", xticklabels=class_names,
                yticklabels=class_names, ax=ax, linewidths=0.8, linecolor="white",
                cbar_kws={"shrink": 0.65}, annot_kws={"size": 9, "weight": "bold"})
    ax.set_xlabel("Predicted", fontsize=9, fontweight="bold", color=_SLATE_800)
    ax.set_ylabel("Actual", fontsize=9, fontweight="bold", color=_SLATE_800)
    ax.tick_params(labelsize=7, colors=_SLATE_500)
    plt.tight_layout()
    return fig
