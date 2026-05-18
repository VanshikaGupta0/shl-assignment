import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index("data/faiss.index")

with open("data/catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)


def keyword_search(query):
    query_words = query.lower().split()
    matches = []

    for item in catalog:
        searchable = (
            item["name"] + " " + item.get("description", "")
        ).lower()

        match_count = sum(
            1 for word in query_words if word in searchable
        )

        if match_count >= 1:
            matches.append((match_count, item))

    matches.sort(reverse=True, key=lambda x: x[0])

    return [item for _, item in matches]


def embedding_search(query, k=5):
    vector = model.encode([query])

    distances, indices = index.search(
        np.array(vector).astype("float32"),
        k
    )

    return [catalog[i] for i in indices[0]]


def search_assessments(query, k=5):
    keyword_results = keyword_search(query)

    # only trust keyword results if meaningful
    if keyword_results:
        return keyword_results[:k]

    # otherwise no recommendation instead of hallucinating
    return []