import json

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


def recommend(query, top_k=5):
    query = query.lower()
    scored = []

    for item in catalog:
        text = (
            item.get("name", "") + " " +
            item.get("description", "") + " " +
            item.get("test_type", "")
        ).lower()

        score = sum(word in text for word in query.split())

        if score > 0:
            scored.append((score, item))

    scored.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in scored[:top_k]]


def search_assessments(query, k=5):
    keyword_results = keyword_search(query)

    # only trust keyword results if meaningful
    if keyword_results:
        return keyword_results[:k]

    # otherwise no recommendation instead of hallucinating
    return []