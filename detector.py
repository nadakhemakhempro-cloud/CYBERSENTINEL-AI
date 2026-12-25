
import joblib
from preprocessing import extract_features

# Charger le modèle entraîné
model = joblib.load("models/best_model.pkl")

def predict(query):
    # Extraire les 26 caractéristiques de la requête
    features = extract_features(query)

    # Effectuer la prédiction
    prediction = model.predict(features)[0]

    # Convertir le résultat en label
    label = "Malicious" if prediction == 1 else "Normal"

    return label
