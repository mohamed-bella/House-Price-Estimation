"""
main.py
Entry point for the House Price Estimation Application.
"""

import os
from data.dataset_generator import generate_and_train
from gui.app import HousePriceApp

def main():
    # 1. Provide absolute path to check if model exists
    project_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(project_dir, "ml", "model.pkl")

    # 2. If no trained model is found, generate the synthetic dataset and train
    if not os.path.exists(model_path):
        print("Model non trouvé. Initialisation en cours...")
        generate_and_train()
    else:
        print("Modèle existant trouvé. Démarrage de l'interface graphique...")

    # 3. Launch the GUI
    app = HousePriceApp()
    app.mainloop()

if __name__ == "__main__":
    main()
