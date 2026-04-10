"""
narrative.py
Educational narrative engine — provides guided explanations after each stage.
Team: Ajay GR, Anisha Gauri, Anushri Catherine, Anvik C Shetty
"""


# ──────────────────────────────────────────────
# Stage 1 — Dataset Selection
# ──────────────────────────────────────────────

def dataset_narrative(dataset_name, info):
    """
    Generate a narrative explanation after dataset selection.

    Parameters
    ----------
    dataset_name : str
        Name of the chosen dataset.
    info : dict
        Dataset info dict from utils.get_dataset_info().

    Returns
    -------
    str : Educational narrative.
    """
    n_samples, n_cols = info["shape"]
    n_features = n_cols - 1  # exclude target
    n_classes = len(info["class_distribution"])
    missing = info["missing_values"]

    text = (
        f"<strong>What just happened?</strong> You selected the <strong>{dataset_name}</strong> dataset, which contains "
        f"<strong>{n_samples}</strong> samples and <strong>{n_features}</strong> features spread across <strong>{n_classes}</strong> classes. "
    )

    if missing > 0:
        text += (
            f"There are <strong>{missing}</strong> missing values in this dataset. Missing data can mislead models — "
            f"you may need to impute or drop these before training. "
        )
    else:
        text += "There are no missing values, so the data is clean and ready for the next step. "

    # Class balance check
    counts = list(info["class_distribution"].values())
    ratio = max(counts) / max(min(counts), 1)
    if ratio > 2:
        text += (
            "Watch out: the classes appear imbalanced (the largest class is more than 2× the smallest). "
            "This can bias the model toward the majority class. Consider using stratified splitting later."
        )
    else:
        text += (
            "The class distribution looks reasonably balanced, which is great — "
            "your model won't be naturally biased toward one class over another."
        )

    return text


# ──────────────────────────────────────────────
# Stage 2 — Data Splitting
# ──────────────────────────────────────────────

SPLIT_NARRATIVES = {
    "60/40": (
        "<strong>What just happened?</strong> You chose a <strong>60/40 split</strong> — 60% of data goes to training and 40% to testing. "
        "This gives your model <em>less</em> data to learn from but a <em>larger</em> test set for evaluation, "
        "producing more reliable performance estimates. "
        "<strong>Tradeoff:</strong> With less training data, the model might underfit (not learn enough patterns). "
        "This split is best when you have a large dataset and want a solid evaluation."
    ),
    "70/30": (
        "<strong>What just happened?</strong> You chose the classic <strong>70/30 split</strong> — the most commonly used ratio in practice. "
        "It strikes a good balance: enough training data for the model to learn meaningful patterns, "
        "and a reasonably sized test set to evaluate how well it generalises. "
        "<strong>Tradeoff:</strong> This is the 'safe middle ground'. If you're unsure, 70/30 is rarely a bad choice."
    ),
    "80/20": (
        "<strong>What just happened?</strong> You chose an <strong>80/20 split</strong> — giving the model the most training data. "
        "More training data generally means the model can learn richer patterns and boundaries. "
        "<strong>Tradeoff:</strong> The smaller test set (20%) means your accuracy estimate is noisier — "
        "a few misclassified samples can swing the metric significantly. "
        "Best suited for smaller datasets where every training sample counts."
    ),
}


def split_narrative(split_label):
    """Return the educational narrative for a given split ratio."""
    return SPLIT_NARRATIVES.get(split_label, "No narrative available for this split.")


# ──────────────────────────────────────────────
# Stage 3 — Normalisation
# ──────────────────────────────────────────────

SCALER_NARRATIVES = {
    "StandardScaler": (
        "<strong>What just happened?</strong> You applied <strong>StandardScaler</strong>, which transforms each feature so that it has "
        "a mean of 0 and a standard deviation of 1. This is called <em>z-score normalisation</em>. "
        "It's ideal when features follow a roughly Gaussian (bell-shaped) distribution. "
        "<strong>When to use it:</strong> Models like Logistic Regression and SVM are sensitive to feature scales — "
        "StandardScaler ensures no single feature dominates just because it has larger numeric values."
    ),
    "MinMaxScaler": (
        "<strong>What just happened?</strong> You applied <strong>MinMaxScaler</strong>, which squeezes every feature into the [0, 1] range. "
        "The smallest value becomes 0 and the largest becomes 1, with everything else proportionally scaled. "
        "<strong>When to use it:</strong> This works well when you don't assume any particular distribution, "
        "and when algorithms (like KNN or neural networks) are sensitive to the magnitude of input values. "
        "Watch out: MinMaxScaler is sensitive to outliers — a single extreme value can compress "
        "the rest of your data into a tiny range."
    ),
    "None": (
        "<strong>What just happened?</strong> You chose no normalisation. The features will be used as-is with their "
        "original scales. This is fine for tree-based models like Decision Trees, which split on feature "
        "thresholds and don't care about scale. "
        "Watch out: Distance-based models (KNN, SVM) and gradient-based models (Logistic Regression) "
        "can perform poorly without scaling, because features with larger ranges will dominate the distance "
        "calculations or gradient updates."
    ),
}


def normalisation_narrative(scaler_name):
    """Return the educational narrative for a given scaler choice."""
    return SCALER_NARRATIVES.get(scaler_name, "No narrative available for this scaler.")


# ──────────────────────────────────────────────
# Stage 4 — Model Selection
# ──────────────────────────────────────────────

MODEL_NARRATIVES = {
    "Decision Tree": (
        "<strong>What is a Decision Tree?</strong> Imagine a flowchart of yes/no questions about your data. "
        "A Decision Tree learns the <em>best</em> questions to ask (and in what order) to separate the classes. "
        "It splits the data at each node using the feature and threshold that provide the most "
        "information gain. "
        "<strong>Key hyperparameter — max_depth:</strong> Controls how many levels of questions the tree can ask. "
        "Deeper trees learn more complex patterns but are prone to overfitting (memorising noise). "
        "Shallower trees are simpler and generalise better but may underfit."
    ),
    "K-Nearest Neighbours": (
        "<strong>What is KNN?</strong> Think of it as 'you are the company you keep'. To classify a new data point, "
        "KNN looks at the <strong>K closest neighbours</strong> in the training set and takes a majority vote. "
        "It's a <em>lazy</em> learner — it doesn't build an explicit model, it just remembers the training data. "
        "<strong>Key hyperparameter — n_neighbors:</strong> A small K (e.g. 1-3) makes the model sensitive to noise; "
        "a large K smooths the decision boundary but may blur class distinctions. "
        "KNN is highly sensitive to feature scale — always consider normalisation!"
    ),
    "Logistic Regression": (
        "<strong>What is Logistic Regression?</strong> Despite the name, it's a <em>classification</em> algorithm. "
        "It finds a linear boundary (a line, plane, or hyperplane) that separates classes, "
        "then uses the logistic (sigmoid) function to convert distances from the boundary into probabilities. "
        "<strong>Key hyperparameter — C (Regularisation strength):</strong> A small C applies strong regularisation "
        "(preventing overfitting but risking underfitting). A large C lets the model fit the training data "
        "more closely. "
        "Best for linearly separable data with well-scaled features."
    ),
    "SVM": (
        "<strong>What is SVM (Support Vector Machine)?</strong> SVM finds the <em>widest possible margin</em> between classes. "
        "It focuses on the data points closest to the boundary (called <em>support vectors</em>) and tries to "
        "maximise the gap. With kernel tricks, it can handle non-linear boundaries too. "
        "<strong>Key hyperparameters — C and kernel:</strong> C controls the trade-off between a wide margin "
        "and correctly classifying training points. The kernel (linear, rbf, poly) determines "
        "whether the boundary is a straight line or a curve. "
        "SVM works best with normalised features!"
    ),
}


def model_narrative(model_name):
    """Return the educational narrative for a given model."""
    return MODEL_NARRATIVES.get(model_name, "No narrative available for this model.")


# ──────────────────────────────────────────────
# Stage 5 — Evaluation
# ──────────────────────────────────────────────

def evaluation_narrative(train_acc, test_acc):
    """
    Generate a narrative evaluating model performance.

    Parameters
    ----------
    train_acc : float
        Training set accuracy.
    test_acc : float
        Test set accuracy.

    Returns
    -------
    str : Educational narrative about the results.
    """
    gap = train_acc - test_acc

    text = (
        f"<strong>Results:</strong> Your model achieved a training accuracy of <strong>{train_acc:.2%}</strong> "
        f"and a test accuracy of <strong>{test_acc:.2%}</strong>. "
    )

    if gap > 0.10:
        text += (
            f"<strong>Overfitting detected!</strong> The gap between train and test accuracy is <strong>{gap:.2%}</strong>, "
            "which is significant. The model has memorised patterns specific to the training data "
            "that don't generalise. Consider: reducing model complexity (e.g., lower max_depth), "
            "using more training data, or applying regularisation."
        )
    elif gap > 0.05:
        text += (
            f"Mild overfitting. There's a noticeable gap of <strong>{gap:.2%}</strong> between train and test accuracy. "
            "The model is learning some noise from the training set. "
            "You could try slight regularisation or reducing complexity to close this gap."
        )
    elif test_acc < 0.60:
        text += (
            "Underfitting detected! The test accuracy is quite low, suggesting the model "
            "is too simple to capture the underlying patterns. Consider: increasing model complexity "
            "(e.g., higher max_depth, more neighbours), using a more powerful model, "
            "or engineering better features."
        )
    else:
        text += (
            "Good generalisation! The train and test accuracies are close, indicating the model "
            "has learned genuine patterns without memorising noise. This is the sweet spot you want."
        )

    return text


# ──────────────────────────────────────────────
# Pipeline summary narrative (for report)
# ──────────────────────────────────────────────

def pipeline_summary_narrative(dataset_name, split_label, scaler_name, model_name, hyperparams, test_acc):
    """
    Generate a one-paragraph narrative summarising the entire ML pipeline.

    Returns
    -------
    str : Summary paragraph.
    """
    hp_str = ", ".join(f"{k}={v}" for k, v in hyperparams.items())

    text = (
        f"In this experiment, the {dataset_name} dataset was used as the foundation for a classification task. "
        f"The data was split into training and test sets using a {split_label} ratio, "
        f"and {'no normalisation was applied' if scaler_name == 'None' else f'{scaler_name} was applied to standardise the features'}. "
        f"A {model_name} classifier was trained with hyperparameters: {hp_str}. "
        f"The model achieved a test accuracy of {test_acc:.2%}. "
    )

    if test_acc >= 0.90:
        text += "This indicates strong predictive performance, suggesting the chosen pipeline is well-suited for this dataset."
    elif test_acc >= 0.70:
        text += "The performance is reasonable, but there may be room for improvement through hyperparameter tuning or trying alternative models."
    else:
        text += "The relatively low accuracy suggests that the current pipeline may need refinement — consider different preprocessing, models, or feature engineering."

    return text
