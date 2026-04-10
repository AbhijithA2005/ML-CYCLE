"""
pipeline.py
ML pipeline operations — splitting, scaling, model training, and evaluation.
Team: Ajay GR, Anisha Gauri, Anushri Catherine, Anvik C Shetty
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


# ──────────────────────────────────────────────
# Data Splitting
# ──────────────────────────────────────────────

SPLIT_OPTIONS = {
    "60/40": 0.40,
    "70/30": 0.30,
    "80/20": 0.20,
}


def split_data(df, split_label):
    """
    Split dataframe into train/test sets.

    Parameters
    ----------
    df : pd.DataFrame
        Full dataset with 'target' column.
    split_label : str
        One of '60/40', '70/30', '80/20'.

    Returns
    -------
    X_train, X_test, y_train, y_test : arrays
    """
    test_size = SPLIT_OPTIONS[split_label]
    feature_cols = [c for c in df.columns if c != "target"]
    X = df[feature_cols].values
    y = df["target"].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42, stratify=y
    )
    return X_train, X_test, y_train, y_test, feature_cols


# ──────────────────────────────────────────────
# Normalisation / Scaling
# ──────────────────────────────────────────────

def apply_scaler(X_train, X_test, scaler_name, feature_names):
    """
    Apply a scaler to training and test features.

    Parameters
    ----------
    X_train : np.ndarray
    X_test : np.ndarray
    scaler_name : str
        'StandardScaler', 'MinMaxScaler', or 'None'.
    feature_names : list
        Column names for DataFrame conversion.

    Returns
    -------
    X_train_scaled, X_test_scaled : np.ndarray
    df_before, df_after : pd.DataFrame
        For visualisation (training set only).
    """
    df_before = pd.DataFrame(X_train, columns=feature_names)

    if scaler_name == "None":
        df_after = df_before.copy()
        return X_train.copy(), X_test.copy(), df_before, df_after

    if scaler_name == "StandardScaler":
        scaler = StandardScaler()
    elif scaler_name == "MinMaxScaler":
        scaler = MinMaxScaler()
    else:
        raise ValueError(f"Unknown scaler: {scaler_name}")

    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    df_after = pd.DataFrame(X_train_scaled, columns=feature_names)

    return X_train_scaled, X_test_scaled, df_before, df_after


# ──────────────────────────────────────────────
# Model Creation
# ──────────────────────────────────────────────

def get_model(model_name, hyperparams):
    """
    Instantiate an sklearn classifier by name with given hyperparameters.

    Parameters
    ----------
    model_name : str
        'Decision Tree', 'K-Nearest Neighbours', 'Logistic Regression', or 'SVM'.
    hyperparams : dict
        Hyperparameter values.

    Returns
    -------
    model : sklearn estimator
    """
    if model_name == "Decision Tree":
        return DecisionTreeClassifier(
            max_depth=hyperparams.get("max_depth", 5),
            min_samples_split=hyperparams.get("min_samples_split", 2),
            random_state=42,
        )
    elif model_name == "K-Nearest Neighbours":
        return KNeighborsClassifier(
            n_neighbors=hyperparams.get("n_neighbors", 5),
            weights=hyperparams.get("weights", "uniform"),
        )
    elif model_name == "Logistic Regression":
        return LogisticRegression(
            C=hyperparams.get("C", 1.0),
            max_iter=hyperparams.get("max_iter", 1000),
            random_state=42,
        )
    elif model_name == "SVM":
        return SVC(
            C=hyperparams.get("C", 1.0),
            kernel=hyperparams.get("kernel", "rbf"),
            random_state=42,
        )
    else:
        raise ValueError(f"Unknown model: {model_name}")


# ──────────────────────────────────────────────
# Training & Evaluation
# ──────────────────────────────────────────────

def train_and_evaluate(model, X_train, X_test, y_train, y_test, target_names):
    """
    Train a model and compute evaluation metrics.

    Parameters
    ----------
    model : sklearn estimator
    X_train, X_test, y_train, y_test : arrays
    target_names : list
        Human-readable class names.

    Returns
    -------
    results : dict
        Contains train_accuracy, test_accuracy, confusion_matrix,
        classification_report (as string), and classification_report_dict.
    """
    model.fit(X_train, y_train)

    y_train_pred = model.predict(X_train)
    y_test_pred = model.predict(X_test)

    train_acc = accuracy_score(y_train, y_train_pred)
    test_acc = accuracy_score(y_test, y_test_pred)

    cm = confusion_matrix(y_test, y_test_pred)

    # Classification report as formatted string
    cr_str = classification_report(y_test, y_test_pred, target_names=target_names, zero_division=0)
    # Classification report as dict for programmatic access
    cr_dict = classification_report(y_test, y_test_pred, target_names=target_names,
                                     output_dict=True, zero_division=0)

    return {
        "train_accuracy": train_acc,
        "test_accuracy": test_acc,
        "confusion_matrix": cm,
        "classification_report_str": cr_str,
        "classification_report_dict": cr_dict,
    }
