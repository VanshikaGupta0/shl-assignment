import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("data/catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)

texts = [
    item["name"] + " " + item["description"]
    for item in catalog
]

vectors = model.encode(texts)

dimension = len(vectors[0])
index = faiss.IndexFlatL2(dimension)

index.add(np.array(vectors).astype("float32"))

faiss.write_index(index, "data/faiss.index")

print(f"Indexed {len(texts)} assessments")