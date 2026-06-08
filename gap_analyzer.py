import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=api_key)

def analyze_gap(papers, idea, topics, novelty_score):
    if len(papers) == 0:
        return "No research papers found."

    paper_context = ""

    for i, paper in enumerate(papers, start=1):
        paper_context += f"""
Paper {i}
Title: {paper.get("title", "N/A")}
Year: {paper.get("year", "N/A")}
Source: {paper.get("source", "N/A")}
Citation Count: {paper.get("citationCount", 0)}
Abstract: {paper.get("abstract", "N/A")}
"""

    topics_text = ", ".join(topics)

    prompt = f"""
You are a senior research analyst.

Research Idea:
{idea}

Top Extracted Topics:
{topics_text}

Novelty Score:
{novelty_score}/10

Relevant Research Papers:
{paper_context}

Your task is to generate a structured research gap analysis.

Do NOT give generic answers.
Base your answer only on the given paper titles, years, abstracts, topics, and novelty score.

Give output in this exact format:

## 1. Main Research Themes
Explain the major themes found in the retrieved papers.

## 2. Current Work Summary
Summarize what existing research is already doing.

## 3. Dataset Gap
Mention if existing work lacks diverse, real-world, multimodal, or large-scale datasets.

## 4. Methodological Gap
Mention limitations in algorithms, models, fusion techniques, or evaluation methods.

## 5. Evaluation Gap
Mention missing benchmarks, missing comparison, lack of real-time testing, or lack of explainability.

## 6. Deployment Gap
Mention practical challenges in real-world adoption.

## 7. Novel Research Gap
Give 3 strong research gaps that can become project or paper ideas.

## 8. Suggested Research Questions
Give 5 clear research questions.

## 9. Final Conclusion
Give a short conclusion explaining why this research idea is useful.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"LLM Error: {e}"