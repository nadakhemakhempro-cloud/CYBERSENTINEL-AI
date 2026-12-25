import joblib

model = joblib.load("models/best_model.pkl")

print("Modèle :", type(model).__name__)
print("Nombre de features :", model.n_features_in_)
print("Features attendues :")

print(model.feature_names_in_)