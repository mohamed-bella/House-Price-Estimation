"""
dataset_generator.py
Generates a synthetic Moroccan real-estate dataset and trains + saves the ML model.
Called automatically on first launch if ml/model.pkl does not exist.
"""

import numpy as np
import pandas as pd
import os
import sys

# Add project root to path so sibling packages resolve correctly
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)


# ---------------------------------------------------------------------------
# Location encoding  (must stay in sync with processing/data_processor.py)
# ---------------------------------------------------------------------------
LOCATION_MAP = {
    "Casablanca": 5,
    "Rabat":      4,
    "Marrakech":  4,
    "Tanger":     3,
    "Fès":        3,
    "Agadir":     2,
    "Autre":      1,
}

LOCATIONS = list(LOCATION_MAP.keys())


def generate_dataset(n_samples: int = 2500, seed: int = 42) -> pd.DataFrame:
    """Create a synthetic housing dataset with realistic Moroccan price ranges."""
    rng = np.random.default_rng(seed)

    surface   = rng.integers(30, 600, n_samples).astype(float)
    chambres  = rng.integers(1, 8,   n_samples).astype(float)
    sdb       = rng.integers(1, 5,   n_samples).astype(float)
    standing  = rng.integers(1, 6,   n_samples).astype(float)   # 1–5 stars
    garage    = rng.integers(0, 2,   n_samples).astype(float)
    piscine   = rng.integers(0, 2,   n_samples).astype(float)

    loc_labels = rng.choice(LOCATIONS, n_samples)
    loc_codes  = np.array([LOCATION_MAP[l] for l in loc_labels], dtype=float)

    # --- Price formula (deterministic core + noise) ---
    base_price = (
          surface   * 8_000          # ~8 000 MAD / m²
        + chambres  * 40_000
        + sdb       * 30_000
        + standing  * 120_000
        + loc_codes * 150_000
        + garage    * 80_000
        + piscine   * 250_000
    )

    # Multiplicative noise ±20 %
    noise  = rng.uniform(0.80, 1.20, n_samples)
    prices = base_price * noise

    # Clip to realistic Moroccan range
    prices = np.clip(prices, 300_000, 15_000_000)

    df = pd.DataFrame({
        "surface":   surface,
        "chambres":  chambres,
        "sdb":       sdb,
        "standing":  standing,
        "localisation_code": loc_codes,
        "garage":    garage,
        "piscine":   piscine,
        "prix":      prices,
    })

    return df


def generate_and_train():
    """Generate dataset and train the model.  Called from main.py."""
    from ml.model import train_and_save

    print("[DATA] Génération du dataset synthétique …")
    df = generate_dataset()
    print(f"[DATA] {len(df)} enregistrements générés.")
    train_and_save(df)
    print("[DATA] Modèle entraîné et sauvegardé.")
