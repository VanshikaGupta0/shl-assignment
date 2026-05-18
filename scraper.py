import requests
from bs4 import BeautifulSoup
import json

headers = {"User-Agent": "Mozilla/5.0"}

urls = [
    "https://www.shl.com/solutions/products/product-catalog/"
]

all_data = []
seen = set()

for url in urls:
    response = requests.get(url, headers=headers)
    print("Fetching:", url, response.status_code)

    soup = BeautifulSoup(response.text, "html.parser")

    for link in soup.find_all("a", href=True):
        href = link["href"]
        text = link.get_text(strip=True)

        if "/products/product-catalog/view/" in href and text:
            full_url = href if href.startswith("http") else "https://www.shl.com" + href

            if full_url not in seen:
                all_data.append({
                    "name": text,
                    "url": full_url,
                    "description": text,
                    "test_type": "Unknown"
                })
                seen.add(full_url)

with open("data/catalog.json", "w", encoding="utf-8") as f:
    json.dump(all_data, f, indent=2)

print("Saved", len(all_data), "assessments")