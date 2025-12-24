import json
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams, Distance, PointStruct

# Загрузка модели для генерации векторов
model = SentenceTransformer('all-MiniLM-L6-v2')

# Подключение к Qdrant
client = QdrantClient(url="http://localhost:6333")

# Создание коллекции в Qdrant (если её нет)
client.recreate_collection(
    collection_name="places",
    vectors_config=VectorParams(size=384, distance=Distance.COSINE),  # размер вектора (например, для MiniLM)
)

# Загрузка данных из places_result.json
with open('places_result.json', 'r') as f:
    data = json.load(f)

points = []

for place in data['places']:
    # Сгенерируем эмбеддинг для названия места или его описания
    if place.get("name"):
        vector = model.encode(place["name"])  # Генерация вектора для названия
    else:
        vector = model.encode("Unknown place")  # Если нет названия, используем placeholder

    # Создаём точку для загрузки в Qdrant
    point = PointStruct(
        id=int(place["osm_id"].split(":")[-1]),  # Преобразуем osm_id в числовой id
        vector=vector.tolist(),  # Вектор должен быть списком
        payload={
            "name": place.get("name"),
            "category": place.get("category_value"),
            "lat": place["lat"],
            "lon": place["lon"],
            "tags": place.get("tags", {})
        }
    )
    points.append(point)

# Загружаем все точки в Qdrant
client.upsert(
    collection_name="places",
    points=points
)

print(f"Загружено {len(points)} точек в Qdrant")
