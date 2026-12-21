import joblib
from preprocessing import extract_features

# Chargement du modèle entraîné
model = joblib.load("best_model.pkl")

def predict(query):

    # 1. Prétraitement de la requête
    features = extract_features(query)

    # 2. Prédiction
    prediction = model.predict(features)

    # 3. Retourner le résultat
    return prediction[0]
