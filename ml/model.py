"""
model.py
Trains a Random-Forest Regressor on the synthetic housing dataset,
serialises it to ml/model.pkl, and exposes a predict() helper.
"""

import os
import numpy as np
import pandas as pd
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

# Path to the saved model file (next to this module)
MODEL_DIR  = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(MODEL_DIR, "model.pkl")

FEATURE_COLUMNS = [
    "surface",
    "chambres",
    "sdb",
    "standing",
    "localisation_code",
    "garage",
    "piscine",
]


def train_and_save(df: pd.DataFrame) -> None:
    """Train the model on *df* and save it to MODEL_PATH."""
    X = df[FEATURE_COLUMNS].values
    y = df["prix"].values

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=300,
        max_depth=None,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1,
    )
    model.fit(X_train, y_train)

    # Evaluation
    preds = model.predict(X_test)
    mae   = mean_absolute_error(y_test, preds)
    r2    = r2_score(y_test, preds)
    print(f"[ML] MAE = {mae:,.0f} MAD  |  R² = {r2:.4f}")

    joblib.dump(model, MODEL_PATH)
    print(f"[ML] Modèle sauvegardé → {MODEL_PATH}")


def load_model():
    """Load and return the trained model from disk."""
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"Modèle introuvable : {MODEL_PATH}\n"
            "Lancez main.py pour entraîner le modèle d'abord."
        )
    return joblib.load(MODEL_PATH)


def predict(model, features_array: np.ndarray) -> float:
    """
    Return the price prediction (float, in MAD).

    Parameters
    ----------
    model        : trained scikit-learn model
    features_array : shape (1, n_features) numpy array
    """
    raw = model.predict(features_array)[0]
    # Round to nearest 1 000 MAD for a cleaner display
    return round(raw / 1_000) * 1_000
