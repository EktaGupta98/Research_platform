import faiss
import numpy as np
from query_processor import keyword_overlap_score

class VectorStore:

    def __init__(self, dimension):
        self.index = faiss.IndexFlatIP(dimension)
        self.papers = []

    def add(self, embeddings, papers):
        embeddings = np.array(embeddings).astype("float32")
        self.index.add(embeddings)
        self.papers.extend(papers)

    def search(self, query_embedding, query_text, k=10):
        query_embedding = np.array([query_embedding]).astype("float32")

        scores, indexes = self.index.search(query_embedding, min(k * 2, len(self.papers)))

        results = []

        for semantic_score, idx in zip(scores[0], indexes[0]):
            if idx == -1:
                continue

            paper = self.papers[idx]

            combined_text = paper["title"] + " " + paper["abstract"]

            keyword_score = keyword_overlap_score(query_text, combined_text)

            final_score = (0.75 * float(semantic_score)) + (0.25 * keyword_score)

            paper_copy = paper.copy()
            paper_copy["semantic_score"] = round(float(semantic_score) * 100,2)

            paper_copy["keyword_score"] = round(keyword_score * 100,2)

            paper_copy["final_score"] = round(final_score * 100,2)

            results.append(paper_copy)

        results = sorted(results, key=lambda x: x["final_score"], reverse=True)

        return results[:k]