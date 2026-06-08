import re

STOPWORDS = {
    "using", "with", "for", "and", "the", "of", "in", "on", "a", "an",
    "to", "by", "from", "based", "system", "approach", "method",
    "model", "models", "study", "analysis"
}

def clean_query(text):
    text = text.lower()
    words = re.findall(r"[a-zA-Z0-9]+", text)

    keywords = [
        word for word in words
        if word not in STOPWORDS and len(word) > 2
    ]

    return " ".join(keywords)


def keyword_overlap_score(query, text):
    query_words = set(clean_query(query).split())
    text_words = set(clean_query(text).split())

    if not query_words:
        return 0.0

    overlap = query_words.intersection(text_words)
    return len(overlap) / len(query_words)