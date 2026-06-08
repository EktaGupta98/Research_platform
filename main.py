from paper_fetcher import fetch_papers
from arxiv_fetcher import fetch_arxiv_papers
from embedder import get_embeddings
from vector_store import VectorStore
from gap_analyzer import analyze_gap
from query_processor import clean_query
from research_analytics import extract_topics, publication_trends, calculate_novelty_score

def remove_duplicates(papers):
    unique_papers = []
    seen_titles = set()

    for paper in papers:
        title = paper.get("title", "").strip().lower()

        if not title:
            continue

        if title in seen_titles:
            continue

        seen_titles.add(title)
        unique_papers.append(paper)

    return unique_papers


def run():
    idea = input("Enter research idea: ")

    print("\nCleaning query...\n")
    search_query = clean_query(idea)

    print("Search Query:", search_query)

    print("\nFetching papers...\n")

    papers1 = fetch_papers(search_query)
    papers2 = fetch_arxiv_papers(search_query)

    papers = papers1 + papers2
    papers = remove_duplicates(papers)

    papers = [
        paper for paper in papers
        if paper.get("abstract") and len(paper["abstract"].strip()) > 100
    ]

    if not papers:
        print("No relevant papers found.")
        return

    texts = [
        paper["title"] + " " + paper["abstract"]
        for paper in papers
    ]

    embeddings = get_embeddings(texts)

    dimension = len(embeddings[0])

    store = VectorStore(dimension)
    store.add(embeddings, papers)

    query_embedding = get_embeddings([idea])[0]

    similar_papers = store.search(query_embedding, idea, k=10)

    topics = extract_topics(similar_papers)
    trends = publication_trends(papers)
    novelty_score = calculate_novelty_score(similar_papers)

    print("\n===== SYSTEM METRICS =====")
    print("Total Papers Retrieved:", len(papers))
    print("Top Relevant Papers:", len(similar_papers))
    print("Novelty Score:", novelty_score)

    print("\n===== PUBLICATION TRENDS =====")
    print(trends)

    print("\n===== TOP TOPICS =====")
    for topic in topics:
        print("-", topic)

    print("\n===== MOST RELEVANT PAPERS =====")
    for paper in similar_papers:
        print("\nTitle:", paper["title"])
        print("Year:", paper["year"])
        print("Source:", paper["source"])
        print("Final Score:", paper["final_score"])

    result = analyze_gap(similar_papers, idea, topics, novelty_score)

    print("\n===== RESEARCH GAP ANALYSIS =====\n")
    print(result)


if __name__ == "__main__":
    run()