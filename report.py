"""
report.py
PDF report generation - ML Lifecycle Simulation Toolkit.
Team: Ajay GR, Anisha Gauri, Anushri Catherine, Anvik C Shetty
"""

from fpdf import FPDF
from fpdf.enums import XPos, YPos
import re
from datetime import datetime


# ──────────────────────────────────────────────
# Helpers
# ──────────────────────────────────────────────

def _strip_html(text):
    """Remove HTML tags so plain-text PDF rendering stays clean."""
    return re.sub(r"<[^>]+>", "", text)


def _accuracy_verdict(train_acc, test_acc):
    """Return an accurate, evidence-based model verdict string."""
    gap = train_acc - test_acc
    if gap > 0.12:
        return (
            f"The model shows clear overfitting: training accuracy ({train_acc:.2%}) is "
            f"{gap:.2%} higher than test accuracy ({test_acc:.2%}). The model has partially "
            f"memorised the training data and may not generalise reliably to new inputs. "
            f"Recommended actions: reduce model complexity, apply stronger regularisation, "
            f"or increase the training set size."
        )
    elif gap > 0.05:
        return (
            f"The model exhibits mild overfitting: training accuracy ({train_acc:.2%}) exceeds "
            f"test accuracy ({test_acc:.2%}) by {gap:.2%}. Performance is broadly acceptable, "
            f"but some noise from the training set is being captured. Fine-tuning regularisation "
            f"parameters or reducing model depth may close this gap further."
        )
    elif test_acc < 0.60:
        return (
            f"Both training ({train_acc:.2%}) and test ({test_acc:.2%}) accuracies are low, "
            f"indicating underfitting. The chosen model or hyperparameters are insufficient to "
            f"capture the underlying patterns in this dataset. Consider increasing model complexity, "
            f"trying a more expressive algorithm, or reviewing feature quality."
        )
    elif test_acc < 0.75:
        return (
            f"The model generalises reasonably well with a test accuracy of {test_acc:.2%} "
            f"(train: {train_acc:.2%}, gap: {gap:.2%}). Performance is acceptable, though there "
            f"is room for improvement. The pipeline choices are sound, but further hyperparameter "
            f"search or feature engineering could push results higher."
        )
    else:
        return (
            f"The model achieves strong generalisation: test accuracy {test_acc:.2%} "
            f"(train: {train_acc:.2%}, gap: {gap:.2%}). The small gap between training and test "
            f"performance confirms that the model has learned genuine patterns rather than "
            f"memorising noise. This pipeline configuration is well-suited to the dataset."
        )


def _scaler_justification(scaler_name, model_name):
    """Return an accurate justification for the scaler choice given the model."""
    distance_sensitive = model_name in ("K-Nearest Neighbours", "SVM", "Logistic Regression")
    if scaler_name == "StandardScaler":
        note = (
            "StandardScaler (z-score normalisation) was applied, transforming each feature to "
            "zero mean and unit variance. "
        )
        if distance_sensitive:
            note += (
                f"This is an appropriate choice for {model_name}, which is sensitive to feature "
                f"magnitude - without scaling, features with larger numeric ranges would dominate "
                f"distance or gradient calculations."
            )
        else:
            note += (
                f"Note: {model_name} is not inherently scale-sensitive (it makes decisions based "
                f"on thresholds rather than distances), so scaling has minimal impact on this model's "
                f"logic but does not harm performance."
            )
    elif scaler_name == "MinMaxScaler":
        note = (
            "MinMaxScaler was applied, compressing all feature values into the [0, 1] range. "
        )
        if distance_sensitive:
            note += (
                f"This is well-suited for {model_name}, which depends on feature magnitudes. "
                f"Be aware that MinMaxScaler is sensitive to outliers - extreme values can compress "
                f"the majority of data into a narrow range."
            )
        else:
            note += (
                f"For {model_name} this has limited effect on the model's decision logic, but "
                f"ensures consistent feature ranges which can stabilise numerical computations."
            )
    else:
        note = "No feature scaling was applied. "
        if distance_sensitive:
            note += (
                f"This may disadvantage {model_name}, which relies on feature magnitudes for "
                f"distance or gradient computations. Features with larger numeric ranges could "
                f"disproportionately influence the model's decisions."
            )
        else:
            note += (
                f"{model_name} partitions data based on feature thresholds rather than distances, "
                f"so it is not sensitive to feature scale. No normalisation is a valid choice here."
            )
    return note


def _split_justification(split_label, n_total):
    """Return an accurate justification for the train/test split."""
    train_pct, test_pct = [int(x) for x in split_label.split("/")]
    n_train = round(n_total * train_pct / 100)
    n_test = n_total - n_train
    if split_label == "60/40":
        rationale = (
            f"A 60/40 split was used, allocating {n_train} samples to training and "
            f"{n_test} to testing. This configuration prioritises evaluation reliability over "
            f"model learning capacity. With {n_total} total samples, this is a conservative choice; "
            f"the smaller training set may limit the model's ability to learn fine-grained patterns."
        )
    elif split_label == "70/30":
        rationale = (
            f"A 70/30 split allocated {n_train} samples to training and {n_test} to testing. "
            f"This is the most widely used ratio in practice, offering a balanced trade-off "
            f"between training data sufficiency and test-set reliability. With {n_total} total "
            f"samples, both partitions are of adequate size."
        )
    else:  # 80/20
        rationale = (
            f"An 80/20 split allocated {n_train} samples to training and {n_test} to testing. "
            f"This maximises the training pool ({n_train} samples), which is beneficial for "
            f"learning complex patterns. The smaller test set ({n_test} samples) means accuracy "
            f"estimates carry slightly higher variance - a single misclassification represents "
            f"{1/n_test:.1%} of the test set."
        )
    rationale += " Stratification was applied to preserve the original class distribution in both splits."
    return rationale


# ──────────────────────────────────────────────
# PDF Class
# ──────────────────────────────────────────────

# Colour palette (RGB tuples)
_INK       = (18,  18,  18)
_WHITE     = (255, 255, 255)
_LIME_BG   = (200, 241,  53)   # accent fill
_LIME_INK  = (100, 130,   0)   # darker for readable text on white
_SLATE     = (90,  90,  90)
_LIGHT_BG  = (248, 246, 240)
_SECTION_BG= (30,  30,  30)
_RED       = (220,  60,  60)
_GREEN     = (30,  160,  80)
_AMBER_R   = (200, 120,   0)
_BORDER    = (210, 205, 190)


class MLReport(FPDF):
    """Professionally styled PDF report for the ML Lifecycle Simulation."""

    # ── Page furniture ──────────────────────────────────────

    def header(self):
        # Thin top rule
        self.set_draw_color(*_INK)
        self.set_line_width(0.6)
        self.line(12, 10, 198, 10)
        # Logo text
        self.set_xy(12, 12)
        self.set_font("Helvetica", "B", 7)
        self.set_text_color(*_SLATE)
        self.cell(60, 5, "ML LIFECYCLE SIMULATION TOOLKIT", new_x=XPos.RIGHT, new_y=YPos.TOP)
        # Right-side page number (skip on cover page)
        if self.page_no() > 1:
            self.set_x(-62)
            self.set_font("Helvetica", "", 7)
            self.set_text_color(*_SLATE)
            self.cell(50, 5, f"Page {self.page_no()} of {{nb}}", align="R")
        self.ln(8)

    def footer(self):
        self.set_y(-14)
        self.set_draw_color(*_BORDER)
        self.set_line_width(0.3)
        self.line(12, self.get_y(), 198, self.get_y())
        self.ln(2)
        self.set_font("Helvetica", "", 7)
        self.set_text_color(*_SLATE)
        self.cell(
            0, 5,
            "Ajay GR  |  Anisha Gauri  |  Anushri Catherine  |  Anvik C Shetty",
            align="C",
        )

    # ── Layout primitives ────────────────────────────────────

    def filled_rect(self, x, y, w, h, r, g, b):
        self.set_fill_color(r, g, b)
        self.rect(x, y, w, h, style="F")

    def section_heading(self, number, title):
        """Dark-background section heading bar."""
        self.ln(4)
        y = self.get_y()
        self.filled_rect(12, y, 186, 10, *_SECTION_BG)
        self.set_xy(15, y + 1.5)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*_LIME_BG)
        self.cell(12, 7, f"{number:02d}", new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.set_text_color(*_WHITE)
        self.set_font("Helvetica", "", 9)
        self.cell(0, 7, title.upper(), new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(4)

    def kv_row(self, key, value, shade=False):
        """Key / value table row with optional alternating shading."""
        if shade:
            self.filled_rect(12, self.get_y(), 186, 7, *_LIGHT_BG)
        self.set_x(14)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(*_SLATE)
        self.cell(55, 7, key, new_x=XPos.RIGHT, new_y=YPos.TOP)
        self.set_font("Helvetica", "", 9)
        self.set_text_color(*_INK)
        self.multi_cell(128, 7, str(value), new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def body(self, text, indent=14):
        """Plain body paragraph."""
        self.set_x(indent)
        self.set_font("Helvetica", "", 9.5)
        self.set_text_color(*_INK)
        self.multi_cell(186 - (indent - 12), 5.5, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2)

    def label_chip(self, x, y, text, r, g, b):
        """Small coloured label chip."""
        self.set_fill_color(r, g, b)
        self.set_font("Helvetica", "B", 7.5)
        self.set_text_color(*_INK)
        w = self.get_string_width(text) + 6
        self.set_xy(x, y)
        self.cell(w, 6, text, fill=True, new_x=XPos.RIGHT, new_y=YPos.TOP)

    def metric_block(self, x, y, label, value, r, g, b):
        """Coloured metric box."""
        w, h = 54, 22
        self.filled_rect(x, y, w, h, r, g, b)
        self.set_draw_color(*_INK)
        self.set_line_width(0.4)
        self.rect(x, y, w, h)
        self.set_xy(x, y + 3)
        self.set_font("Helvetica", "", 6.5)
        self.set_text_color(*_SLATE)
        self.cell(w, 5, label.upper(), align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_x(x)
        self.set_font("Helvetica", "B", 13)
        self.set_text_color(*_INK)
        self.cell(w, 10, value, align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def verdict_box(self, train_acc, test_acc):
        """Coloured verdict box based on actual performance."""
        gap = train_acc - test_acc
        if gap > 0.12:
            label, fr, fg, fb = "OVERFIT", 255, 220, 220
        elif gap > 0.05:
            label, fr, fg, fb = "MILD OVERFIT", 255, 240, 210
        elif test_acc < 0.60:
            label, fr, fg, fb = "UNDERFIT", 255, 220, 220
        elif test_acc < 0.75:
            label, fr, fg, fb = "ACCEPTABLE", 230, 245, 255
        else:
            label, fr, fg, fb = "GOOD FIT", 220, 250, 220

        y = self.get_y()
        self.filled_rect(12, y, 186, 8, fr, fg, fb)
        self.set_draw_color(*_INK)
        self.set_line_width(0.3)
        self.rect(12, y, 186, 8)
        self.set_xy(12, y + 1)
        self.set_font("Helvetica", "B", 8)
        self.set_text_color(*_INK)
        self.cell(0, 6, f"VERDICT: {label}  -  Train {train_acc:.2%}  |  Test {test_acc:.2%}  |  Gap {gap:.2%}",
                  align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(4)


# ──────────────────────────────────────────────
# Public API
# ──────────────────────────────────────────────

def generate_pdf_report(
    dataset_name,
    dataset_info,
    split_label,
    scaler_name,
    model_name,
    hyperparams,
    results,
    target_names,
    summary_narrative,
):
    """
    Generate a professionally formatted PDF report summarising the ML pipeline.

    Returns
    -------
    bytes : PDF file content.
    """
    train_acc = results["train_accuracy"]
    test_acc  = results["test_accuracy"]
    gap       = train_acc - test_acc
    n_total   = dataset_info["shape"][0]
    n_features = dataset_info["shape"][1] - 1
    n_classes  = len(dataset_info["class_distribution"])
    generated_at = datetime.now().strftime("%B %d, %Y  at  %I:%M %p")

    pdf = MLReport()
    pdf.set_margins(12, 18, 12)
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.alias_nb_pages()

    # ════════════════════════════════════════════
    # COVER PAGE
    # ════════════════════════════════════════════
    pdf.add_page()

    # Full-width black header band
    pdf.filled_rect(0, 0, 210, 52, *_INK)
    pdf.set_xy(12, 12)
    pdf.set_font("Helvetica", "B", 5.5)
    pdf.set_text_color(*_LIME_BG)
    pdf.cell(0, 5, "ML LIFECYCLE SIMULATION TOOLKIT  -  EXPERIMENT REPORT", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_x(12)
    pdf.set_font("Helvetica", "B", 22)
    pdf.set_text_color(*_WHITE)
    pdf.cell(0, 14, "Machine Learning", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_x(12)
    pdf.set_font("Helvetica", "B", 22)
    pdf.set_text_color(*_LIME_BG)
    pdf.cell(0, 12, "Pipeline Report", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Lime accent bar
    pdf.filled_rect(0, 52, 210, 3, *_LIME_BG)

    # Cover meta table
    pdf.set_y(62)
    meta = [
        ("Dataset",          dataset_name),
        ("Total Samples",    str(n_total)),
        ("Features",         str(n_features)),
        ("Classes",          f"{n_classes}  ({', '.join(str(k) for k in dataset_info['class_distribution'].keys())})"),
        ("Split Ratio",      split_label),
        ("Normalisation",    scaler_name if scaler_name != "None" else "None (no scaling applied)"),
        ("Model",            model_name),
        ("Train Accuracy",   f"{train_acc:.4f}  ({train_acc:.2%})"),
        ("Test  Accuracy",   f"{test_acc:.4f}  ({test_acc:.2%})"),
        ("Accuracy Gap",     f"{gap:.4f}  ({gap:.2%})"),
        ("Generated",        generated_at),
    ]
    for i, (k, v) in enumerate(meta):
        pdf.kv_row(k, v, shade=(i % 2 == 0))

    # Cover verdict chip
    pdf.ln(6)
    verdict_text, vr, vg, vb = (
        ("OVERFIT - reduce complexity",        255, 200, 200) if gap > 0.12 else
        ("MILD OVERFIT - tune regularisation", 255, 235, 195) if gap > 0.05 else
        ("UNDERFIT - increase complexity",     255, 200, 200) if test_acc < 0.60 else
        ("ACCEPTABLE - room to improve",       210, 235, 255) if test_acc < 0.75 else
        ("GOOD FIT - well-generalised",        210, 245, 215)
    )
    pdf.label_chip(14, pdf.get_y(), f"  {verdict_text}  ", vr, vg, vb)
    pdf.ln(12)

    # Authors
    pdf.set_x(14)
    pdf.set_font("Helvetica", "", 8)
    pdf.set_text_color(*_SLATE)
    pdf.cell(0, 5, "Ajay GR  *  Anisha Gauri  *  Anushri Catherine  *  Anvik C Shetty",
             new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # ════════════════════════════════════════════
    # PAGE 2: PIPELINE DETAIL
    # ════════════════════════════════════════════
    pdf.add_page()

    # ── 1 * Dataset ─────────────────────────────
    pdf.section_heading(1, "Dataset Selection")

    for i, (k, v) in enumerate([
        ("Dataset Name",        dataset_name),
        ("Total Samples",       str(n_total)),
        ("Feature Columns",     str(n_features)),
        ("Target Classes",      str(n_classes)),
        ("Missing Values",      str(dataset_info["missing_values"])),
        ("Class Distribution",  "  |  ".join(f"{k}: {v}" for k, v in dataset_info["class_distribution"].items())),
    ]):
        pdf.kv_row(k, v, shade=(i % 2 == 0))

    # Class balance note
    counts = list(dataset_info["class_distribution"].values())
    ratio = max(counts) / max(min(counts), 1)
    pdf.ln(3)
    if ratio > 2.0:
        pdf.body(
            f"Class imbalance detected (largest class is {ratio:.1f}x the smallest). "
            f"The stratified split preserves this ratio in both train and test sets, ensuring "
            f"evaluation metrics reflect true generalisation rather than majority-class bias."
        )
    else:
        pdf.body(
            f"The class distribution is reasonably balanced (imbalance ratio: {ratio:.2f}x). "
            f"No special class-weighting is required for this dataset."
        )

    # ── 2 * Data Splitting ──────────────────────
    pdf.section_heading(2, "Data Partitioning")

    train_pct, test_pct = [int(x) for x in split_label.split("/")]
    n_train = round(n_total * train_pct / 100)
    n_test  = n_total - n_train

    for i, (k, v) in enumerate([
        ("Split Strategy",  split_label + " (stratified)"),
        ("Training Samples", f"{n_train}  ({train_pct}%)"),
        ("Test Samples",     f"{n_test}  ({test_pct}%)"),
        ("Random Seed",      "42 (reproducible)"),
    ]):
        pdf.kv_row(k, v, shade=(i % 2 == 0))

    pdf.ln(3)
    pdf.body(_split_justification(split_label, n_total))

    # ── 3 * Normalisation ───────────────────────
    pdf.section_heading(3, "Feature Normalisation")
    pdf.kv_row("Method Applied", scaler_name if scaler_name != "None" else "None", shade=True)
    pdf.kv_row("Fit Source",     "Training set only (scaler fitted on X_train; transform applied to both splits)",
               shade=False)
    pdf.ln(3)
    pdf.body(_scaler_justification(scaler_name, model_name))

    # ── 4 * Model & Hyperparameters ─────────────
    pdf.section_heading(4, "Model & Hyperparameters")
    pdf.kv_row("Algorithm", model_name, shade=True)
    for i, (k, v) in enumerate(hyperparams.items()):
        pdf.kv_row(f"  {k}", str(v), shade=(i % 2 == 0))
    pdf.kv_row("random_state", "42 (where applicable)", shade=len(hyperparams) % 2 == 0)

    # ════════════════════════════════════════════
    # PAGE 3: EVALUATION
    # ════════════════════════════════════════════
    pdf.add_page()

    # ── 5 * Evaluation Metrics ──────────────────
    pdf.section_heading(5, "Evaluation Results")

    # Metric blocks row
    y_blocks = pdf.get_y()
    gap_color = (255, 220, 220) if gap > 0.05 else (220, 250, 220)
    pdf.metric_block(14,  y_blocks, "Train Accuracy", f"{train_acc:.2%}", *_LIME_BG)
    pdf.metric_block(72,  y_blocks, "Test  Accuracy", f"{test_acc:.2%}",  200, 235, 255)
    pdf.metric_block(130, y_blocks, "Accuracy Gap",   f"{gap:.2%}", *gap_color)


    pdf.set_y(y_blocks + 28)

    # Verdict bar
    pdf.verdict_box(train_acc, test_acc)

    # Performance narrative
    pdf.body(_accuracy_verdict(train_acc, test_acc))

    # ── Classification report table ─────────────
    pdf.ln(2)
    pdf.set_x(14)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*_SLATE)
    pdf.cell(0, 6, "Per-Class Classification Metrics", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1)

    cr = results["classification_report_str"]
    pdf.set_x(14)
    pdf.set_font("Courier", "", 8)
    pdf.set_text_color(*_INK)
    for line in cr.split("\n"):
        if line.strip():
            pdf.set_x(14)
            # Highlight accuracy / macro / weighted rows
            if any(k in line for k in ("accuracy", "macro avg", "weighted avg")):
                pdf.set_font("Courier", "B", 8)
                pdf.set_text_color(50, 50, 150)
            else:
                pdf.set_font("Courier", "", 8)
                pdf.set_text_color(*_INK)
            pdf.cell(0, 5, line, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)

    # ── Confusion matrix ────────────────────────
    pdf.set_x(14)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*_SLATE)
    pdf.cell(0, 6, "Confusion Matrix  (rows = Actual, columns = Predicted)", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1)

    cm = results["confusion_matrix"]
    # Header
    col_w = 26
    pdf.set_x(14 + col_w)
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_text_color(*_SLATE)
    for name in target_names:
        short = (name[:9] + "..") if len(name) > 11 else name
        pdf.cell(col_w, 6, short, align="C", new_x=XPos.RIGHT, new_y=YPos.TOP)
    pdf.ln(6)

    for i, row in enumerate(cm):
        row_label = (target_names[i][:9] + "..") if len(target_names[i]) > 11 else target_names[i]
        pdf.set_x(14)
        pdf.set_font("Helvetica", "B", 8)
        pdf.set_text_color(*_INK)
        pdf.cell(col_w, 7, row_label, align="L", new_x=XPos.RIGHT, new_y=YPos.TOP)
        for j, val in enumerate(row):
            is_diag = (i == j)
            if is_diag:
                self_x = pdf.get_x()
                self_y = pdf.get_y()
                pdf.filled_rect(self_x, self_y, col_w - 1, 7, *_INK)
                pdf.set_font("Helvetica", "B", 9)
                pdf.set_text_color(*_LIME_BG)
            else:
                pdf.set_font("Helvetica", "", 9)
                pdf.set_text_color(*_INK)
            pdf.cell(col_w, 7, str(val), align="C", new_x=XPos.RIGHT, new_y=YPos.TOP)
        pdf.ln(7)
    pdf.ln(3)

    # ── 6 * Pipeline Summary ────────────────────
    pdf.section_heading(6, "Pipeline Summary & Conclusion")
    pdf.body(_strip_html(summary_narrative))

    # Recommendations
    pdf.ln(2)
    pdf.set_x(14)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*_SLATE)
    pdf.cell(0, 6, "Recommended Next Steps", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1)

    recs = []
    if gap > 0.10:
        recs += [
            "Reduce model complexity (e.g. lower max_depth, smaller C value).",
            "Apply cross-validation (k-fold) to get a more robust performance estimate.",
            "Gather additional training data or apply data augmentation to reduce overfitting.",
        ]
    elif gap > 0.05:
        recs += [
            "Experiment with mild regularisation to close the train/test accuracy gap.",
            "Run a grid search over key hyperparameters to find a better configuration.",
        ]
    elif test_acc < 0.75:
        recs += [
            "Try a more expressive model (e.g. SVM with RBF kernel, ensemble methods).",
            "Engineer additional features or apply dimensionality reduction.",
            "Evaluate class-weighted metrics if the dataset is imbalanced.",
        ]
    else:
        recs += [
            "The current pipeline performs well. Consider cross-validation to confirm stability.",
            "Test on a held-out validation set or real-world data to confirm generalisation.",
        ]
    if scaler_name == "None" and model_name in ("K-Nearest Neighbours", "SVM", "Logistic Regression"):
        recs.append(
            f"Apply feature scaling (StandardScaler or MinMaxScaler) - {model_name} "
            f"is sensitive to feature magnitude and will likely benefit significantly."
        )

    for rec in recs:
        pdf.set_x(16)
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(*_INK)
        pdf.cell(4, 5.5, "*", new_x=XPos.RIGHT, new_y=YPos.TOP)
        pdf.multi_cell(174, 5.5, rec, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Final footer rule
    pdf.ln(4)
    pdf.set_draw_color(*_LIME_BG)
    pdf.set_line_width(1.0)
    pdf.line(12, pdf.get_y(), 198, pdf.get_y())

    return bytes(pdf.output())
