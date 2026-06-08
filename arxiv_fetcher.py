import arxiv

def fetch_arxiv_papers(query, limit=25):
    papers = []

    try:
        search = arxiv.Search(
            query=query,
            max_results=limit,
            sort_by=arxiv.SortCriterion.Relevance
        )

        client = arxiv.Client()

        for result in client.results(search):

            abstract = result.summary

            if not abstract:
                continue

            papers.append({
                "title": result.title,
                "abstract": abstract,
                "year": result.published.year,
                "citationCount": 0,
                "url": result.entry_id,
                "source": "arXiv"
            })

    except Exception as e:
        print("arXiv error:", e)
        
    print("arXiv returned:", len(papers))

    return papers