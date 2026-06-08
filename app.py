import streamlit as st
import time
import pandas as pd
from research_analytics import get_match_label
from paper_fetcher import fetch_papers
from arxiv_fetcher import fetch_arxiv_papers
from embedder import get_embeddings
from vector_store import VectorStore
from gap_analyzer import analyze_gap
from main import remove_duplicates
from query_processor import clean_query
from research_analytics import extract_topics, publication_trends, calculate_novelty_score

st.set_page_config(
    page_title="ResearchGapAI",
    page_icon="📚",
    layout="wide"
)

def search_and_analyze(idea):
    start_time = time.time()

    search_query = clean_query(idea)
    print("Original Idea:", idea)
    print("Search Query:", search_query)

    papers1 = fetch_papers(search_query)
    papers2 = fetch_arxiv_papers(search_query)

    papers = papers1 + papers2
    papers = remove_duplicates(papers)

    papers = [
        paper for paper in papers
        if paper.get("abstract") and len(paper["abstract"].strip()) > 100
    ]

    if not papers:
        return None, None, None, None, None, "No relevant papers found.", 0, 0, 0, 0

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

    gap_result = analyze_gap(similar_papers, idea, topics, novelty_score)

    end_time = time.time()
    response_time = round(end_time - start_time, 2)

    total_papers = len(papers)
    top_k = len(similar_papers)

    return (
        papers,
        similar_papers,
        topics,
        trends,
        novelty_score,
        gap_result,
        total_papers,
        top_k,
        response_time,
        search_query
    )


st.title("📚 ResearchGapAI")
st.subheader("AI-Powered Research Intelligence and Gap Analysis System")

st.write(
    "Enter your research idea. The system fetches papers from Semantic Scholar and arXiv, "
    "performs hybrid semantic ranking, extracts topics, analyzes research trends, "
    "calculates novelty score, and generates categorized research gaps."
)

idea = st.text_area(
    "Enter Research Idea",
    placeholder="Example: Multimodal emotion recognition using EEG, speech, and facial expressions",
    height=120
)

col1, col2 = st.columns([1, 5])

with col1:
    analyze_button = st.button("Analyze", use_container_width=True)

with col2:
    clear_button = st.button("Clear", use_container_width=True)

if clear_button:
    st.rerun()

if analyze_button:
    if not idea.strip():
        st.warning("Please enter a research idea first.")
    else:
        with st.spinner("Searching papers and analyzing research gaps..."):
            (
                papers,
                similar_papers,
                topics,
                trends,
                novelty_score,
                gap_result,
                total_papers,
                top_k,
                response_time,
                search_query
            ) = search_and_analyze(idea)

        if papers is None:
            st.error(gap_result)
        else:
            st.success("Analysis completed successfully!")

            st.markdown("## 🔎 Processed Search Query")
            st.info(search_query)

            st.markdown("## 📊 System Metrics")

            colA, colB, colC, colD = st.columns(4)

            colA.metric("Total Papers Retrieved", total_papers)
            colB.metric("Top Relevant Papers", top_k)
            colC.metric("Response Time", f"{response_time} sec")
            colD.metric("Novelty Score", f"{novelty_score}/10")

            tab1, tab2, tab3, tab4, tab5 = st.tabs(
                [
                    "📄 Retrieved Papers",
                    "🔍 Relevant Papers",
                    "🏷️ Topics",
                    "📈 Trends",
                    "🧠 Gap Analysis"
                ]
            )

            with tab1:
                st.markdown("## Retrieved Papers")

                for i, paper in enumerate(papers, start=1):
                    title = paper.get("title", "No Title")
                    year = paper.get("year", "N/A")
                    source = paper.get("source", "N/A")
                    citation = paper.get("citationCount", 0)
                    abstract = paper.get("abstract", "No Abstract Available")
                    url = paper.get("url", "")

                    with st.expander(f"{i}. {title} ({year})"):
                        st.write(f"**Source:** {source}")
                        st.write(f"**Citation Count:** {citation}")
                        if url:
                            st.write(f"**URL:** {url}")
                        st.write("**Abstract:**")
                        st.write(abstract)

            with tab2:
                st.markdown("## Most Relevant Papers")

                for i, paper in enumerate(similar_papers, start=1):
                    st.markdown(f"### {i}. {paper.get('title', 'No Title')}")
                    st.write(f"**Year:** {paper.get('year', 'N/A')}")
                    st.write(f"**Source:** {paper.get('source', 'N/A')}")
                    st.write(f"**Citation Count:** {paper.get('citationCount', 0)}")
                    st.write(
                        f"**Semantic Match:** {paper.get('semantic_score',0)}%"
                    )

                    st.write(
                        f"**Keyword Match:** {paper.get('keyword_score',0)}%"
                    )
                    score = paper.get("final_score", 0)

                    label = get_match_label(score)

                    st.write(
                        f"**Overall Relevance:** {score}%"
                    )

                    st.write(
                        f"**Match Quality:** {label}"
                    )
                    st.write("**Abstract:**")
                    st.write(paper.get("abstract", "No Abstract Available"))
                    st.markdown("---")
                    score = paper.get("final_score", 0)

                    st.progress(score / 100)

            with tab3:
                st.markdown("## Extracted Research Topics")

                for topic in topics:
                    st.markdown(f"- {topic}")

            with tab4:
                st.markdown("## Publication Trend Analysis")

                if trends:
                    trend_df = pd.DataFrame(
                        list(trends.items()),
                        columns=["Year", "Number of Papers"]
                    )

                    st.dataframe(trend_df, use_container_width=True)
                    st.bar_chart(trend_df.set_index("Year"))
                else:
                    st.warning("No valid publication year data found.")

            with tab5:
                st.markdown("## Research Gap Analysis")
                st.write(gap_result)