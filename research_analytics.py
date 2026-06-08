from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

def extract_topics(papers, top_n=10):
    abstracts = [p["abstract"] for p in papers if p.get("abstract")]

    if not abstracts:
        return []

    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=100,
        ngram_range=(1, 2)
    )

    tfidf_matrix = vectorizer.fit_transform(abstracts)
    scores = np.asarray(tfidf_matrix.sum(axis=0)).flatten()

    terms = vectorizer.get_feature_names_out()

    ranked_terms = sorted(
        zip(terms, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return [term for term, score in ranked_terms[:top_n]]


def publication_trends(papers):
    years = []

    for paper in papers:
        year = paper.get("year")

        if isinstance(year, int):
            years.append(year)

    return dict(sorted(Counter(years).items()))
def get_match_label(score):

    if score >= 80:
        return "Excellent Match"

    elif score >= 65:
        return "Strong Match"

    elif score >= 50:
        return "Relevant Match"

    else:
        return "Weak Match"
def calculate_novelty_score(similar_papers):

    if not similar_papers:
        return 0

    avg_similarity = sum(
        p["semantic_score"]
        for p in similar_papers
    ) / len(similar_papers)

    novelty = 10 - (avg_similarity / 12)

    novelty = max(0, min(10, novelty))

    return round(novelty, 2)