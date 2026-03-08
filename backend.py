"""
backend.py
This file allows you to see the core logic of the price estimation without launching the Graphical UI.
You can run this file directly to view metrics, test the model, or update logic.
"""

from data.dataset_generator import generate_dataset
from ml.model import train_and_save, load_model, predict
from processing.data_processor import encode_features, validate_inputs

def test_backend_metrics():
    print("=== BACKEND DIAGNOSTICS & METRICS ===")
    
    # 1. Regenerate dataset and test the AI Model performance (MAE & R2)
    print("\n--- 1. Training Engine ---")
    df_new = generate_dataset(n_samples=2500)
    print(f"Dataset synthétique généré: {len(df_new)} exemples.")
    
    # This will print the actual MAE (Mean Absolute Error) and R2 (Accuracy)
    train_and_save(df_new)

    # 2. Test manual edge case estimations
    print("\n--- 2. Live Estimation Test ---")
    model = load_model()

    # Create a dummy request representing user inputs
    test_cases = [
        # Small studio
        {"surface": 40, "chambres": 1, "sdb": 1, "standing": 2, "localisation": "Casablanca", "garage": False, "piscine": False},
        # Big Luxury Villa
        {"surface": 450, "chambres": 5, "sdb": 4, "standing": 5, "localisation": "Marrakech", "garage": True, "piscine": True},
        # Normal family house
        {"surface": 110, "chambres": 3, "sdb": 2, "standing": 3, "localisation": "Agadir", "garage": True, "piscine": False}
    ]

    for i, test in enumerate(test_cases, 1):
        err = validate_inputs(test)
        if not err:
            encoded = encode_features(test)
            pred_price = predict(model, encoded)
            
            print(f"\nTest #{i} - {test['localisation']}: {test['surface']}m², Standing: ★{test['standing']}")
            print(f"-> Prix calculé: {pred_price:,.0f} MAD".replace(',', ' '))
        else:
            print(f"Error on test {i}: {err}")


if __name__ == "__main__":
    test_backend_metrics()
