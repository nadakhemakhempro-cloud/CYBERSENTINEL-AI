
from detector import predict

queries = [
    "id=1",
    "id=1 OR 1=1",
    "SELECT * FROM users WHERE id=1",
    "name=John"
]

for query in queries:
    result = predict(query)
    print(f"Query: {query}")
    print(f"Prediction: {result}")
    print("-" * 50)
