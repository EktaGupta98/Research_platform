import requests

def fetch_papers(query, limit=25):
    url = "https://api.semanticscholar.org/graph/v1/paper/search"

    params = {
        "query": query,
        "limit": limit,
        "fields": "title,abstract,year,citationCount,url"
    }

    papers = []

    try:
        response = requests.get(url, params=params, timeout=15)

        if response.status_code != 200:
            print("Semantic Scholar returned:", len(papers))
            return papers

        data = response.json()

        for paper in data.get("data", []):
            title = paper.get("title", "")
            abstract = paper.get("abstract", "")

            if not title or not abstract:
                continue

            if len(abstract.strip()) < 100:
                continue

            papers.append({
                "title": title,
                "abstract": abstract,
                "year": paper.get("year", "N/A"),
                "citationCount": paper.get("citationCount", 0),
                "url": paper.get("url", ""),
                "source": "Semantic Scholar"
            })

    except Exception as e:
        print("Semantic Scholar error:", e)

    return papers