from sentence_transformers import SentenceTransformer
import requests, json

model = SentenceTransformer("all-MiniLM-L6-v2")  # если в load_places.py была эта же модель

query = "театр"
vec = model.encode(query).tolist()

r = requests.post(
    "http://localhost:6333/collections/places/points/search",
    json={"vector": vec, "limit": 5, "with_payload": True}
)

print(json.dumps(r.json(), ensure_ascii=False, indent=2))
