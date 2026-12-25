import joblib

# Charger le modèle
model = joblib.load("models/best_model.pkl")

print("=== MODELE ===")
print("Type :", type(model).__name__)
print("Nombre de features :", model.n_features_in_)
print("Features :", model.feature_names_in_)

# Charger l'encodeur
encoder = joblib.load("query_encoder.pkl")

print("\n=== ENCODEUR ===")
print("Encodeur chargé avec succès")
print("Nombre de catégories :", len(encoder.categories_[0]))
print("Premières catégories :")
print(encoder.categories_[0][:10])
print("Gestion des inconnues :", encoder.handle_unknown)