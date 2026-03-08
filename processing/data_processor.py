"""
data_processor.py
Validates raw GUI inputs and encodes them into the feature vector
expected by the ML model.
"""

import numpy as np

# ---------------------------------------------------------------------------
# Location encoding  (must stay in sync with data/dataset_generator.py)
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

# Feature order must match ml/model.py FEATURE_COLUMNS
FEATURE_ORDER = [
    "surface",
    "chambres",
    "sdb",
    "standing",
    "localisation_code",
    "garage",
    "piscine",
]


def validate_inputs(form_data: dict) -> list[str]:
    """
    Validate the raw form data.

    Returns
    -------
    list[str]
        Empty list if everything is valid; otherwise a list of error messages.
    """
    errors = []

    # --- Surface ---
    try:
        surface = float(form_data.get("surface", ""))
        if not (10 <= surface <= 2000):
            errors.append("La surface doit être comprise entre 10 et 2 000 m².")
    except (ValueError, TypeError):
        errors.append("La surface doit être un nombre valide.")

    # --- Chambres ---
    try:
        chambres = int(form_data.get("chambres", ""))
        if not (1 <= chambres <= 20):
            errors.append("Le nombre de chambres doit être entre 1 et 20.")
    except (ValueError, TypeError):
        errors.append("Le nombre de chambres doit être un entier valide.")

    # --- Salles de bain ---
    try:
        sdb = int(form_data.get("sdb", ""))
        if not (1 <= sdb <= 10):
            errors.append("Le nombre de salles de bain doit être entre 1 et 10.")
    except (ValueError, TypeError):
        errors.append("Le nombre de salles de bain doit être un entier valide.")

    # --- Standing ---
    try:
        standing = int(form_data.get("standing", ""))
        if not (1 <= standing <= 5):
            errors.append("Le niveau de standing doit être entre 1 et 5 étoiles.")
    except (ValueError, TypeError):
        errors.append("Veuillez sélectionner un niveau de standing.")

    # --- Localisation ---
    localisation = form_data.get("localisation", "")
    if localisation not in LOCATION_MAP:
        errors.append("Veuillez sélectionner une localisation valide.")

    return errors


def encode_features(form_data: dict) -> np.ndarray:
    """
    Convert validated form data into a (1, n_features) numpy array.

    Assumes validate_inputs() already returned an empty list.
    """
    surface  = float(form_data["surface"])
    chambres = float(form_data["chambres"])
    sdb      = float(form_data["sdb"])
    standing = float(form_data["standing"])
    loc_code = float(LOCATION_MAP[form_data["localisation"]])
    garage   = 1.0 if form_data.get("garage") else 0.0
    piscine  = 1.0 if form_data.get("piscine") else 0.0

    features = np.array([[surface, chambres, sdb, standing,
                           loc_code, garage, piscine]], dtype=float)
    return features
