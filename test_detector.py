
from detector import predict

queries = [
    "SELECT * FROM users WHERE id=1",
    "' OR '1'='1",
    "SELECT * FROM users UNION SELECT password FROM admin",
    "UPDATE users SET name='Ali' WHERE id=2"
]

for query in queries:

    result = predict(query)

    print("-" * 50)
    print("Query :", query)
    print("Prediction :", result)
