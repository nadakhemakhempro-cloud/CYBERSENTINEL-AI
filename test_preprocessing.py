
from preprocessing import extract_features, FEATURE_COLUMNS

query = "id=1 OR 1=1"

features = extract_features(query)

print("Requête :", query)
print("\nCaractéristiques extraites :")
print(features.T)

print("\nNombre de features :", features.shape[1])
print("Colonnes correctes :", list(features.columns) == FEATURE_COLUMNS)
