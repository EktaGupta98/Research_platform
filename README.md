# 📚 ResearchGapAI

AI-powered Research Intelligence Platform that automatically retrieves research papers, performs semantic search, identifies research trends, extracts key topics, computes novelty scores, and generates structured research gap analysis using NLP, Information Retrieval, and Large Language Models.

---
## Live Demo
https://researchplatform-j9aayg5gbcxwcdrzcf9vmr.streamlit.app/

---

## 🚀 Features

### 🔍 Multi-Source Research Paper Retrieval

- Semantic Scholar API Integration
- arXiv API Integration
- Automatic Duplicate Removal
- Metadata Extraction (Title, Year, Source, URL)

### 🧠 Semantic Research Search

- Sentence Transformers Embeddings
- all-MiniLM-L6-v2 Model
- FAISS Vector Similarity Search
- Hybrid Ranking System
  - Semantic Similarity
  - Keyword Matching

### 📊 Research Analytics

- Topic Extraction using TF-IDF
- Publication Trend Analysis
- Novelty Score Calculation
- Source Distribution Analysis

### 🤖 AI-Powered Research Gap Analysis

Automatically identifies:

- Main Research Themes
- Current Work Summary
- Dataset Gaps
- Methodological Gaps
- Evaluation Gaps
- Deployment Gaps
- Novel Research Opportunities
- Future Research Questions

### 📈 Interactive Dashboard

- Total Papers Retrieved
- Top Relevant Papers
- Response Time
- Novelty Score
- Publication Trends
- Research Topics
- Structured Gap Analysis

---

# 🏗️ Project Architecture

```text
User Research Idea
        │
        ▼
Query Processing
        │
        ▼
Semantic Scholar + arXiv APIs
        │
        ▼
Duplicate Removal
        │
        ▼
Sentence Transformer Embeddings
        │
        ▼
FAISS Vector Search
        │
        ▼
Hybrid Ranking
(Semantic + Keyword Similarity)
        │
        ▼
Research Analytics
 ├── Topic Extraction
 ├── Publication Trends
 ├── Novelty Score
        │
        ▼
Groq LLM
        │
        ▼
Research Gap Analysis
```

---

# 🛠️ Tech Stack

## Programming Language

- Python

## Frontend

- Streamlit

## NLP & Machine Learning

- Sentence Transformers
- all-MiniLM-L6-v2
- Scikit-Learn
- TF-IDF

## Vector Search

- FAISS

## APIs

- Semantic Scholar API
- arXiv API
- Groq API

## Data Processing

- Pandas
- NumPy

---

# 📂 Project Structure

```text
ResearchGapAI/
│
├── app.py
├── main.py
│
├── paper_fetcher.py
├── arxiv_fetcher.py
├── embedder.py
├── vector_store.py
├── gap_analyzer.py
│
├── query_processor.py
├── research_analytics.py
│
├── requirements.txt
├── .gitignore
├── README.md
└── .env
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/your-username/ResearchGapAI.git
cd ResearchGapAI
```

## Create Virtual Environment

```bash
uv venv
```

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

## Install Dependencies

```bash
uv pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

---

# ▶️ Run the Application

## Streamlit Dashboard

```bash
streamlit run app.py
```

## CLI Version

```bash
python main.py
```

---

# 📋 Example Research Ideas

### Multimodal Emotion Recognition

```text
Multimodal emotion recognition using EEG, speech, and facial expressions
```

### Explainable AI

```text
Explainable AI for healthcare diagnosis systems
```

### Brain Computer Interfaces

```text
Brain-computer interfaces using EEG signals and deep learning
```

### Federated Learning

```text
Privacy-preserving federated learning for healthcare applications
```

### Human Activity Recognition

```text
Human activity recognition using wearable sensors and deep learning
```

---

# 📊 Sample Output

## System Metrics

- Total Papers Retrieved
- Top Relevant Papers
- Response Time
- Novelty Score

## Research Analytics

- Extracted Topics
- Publication Trends
- Most Relevant Papers

## Research Gap Analysis

- Main Research Themes
- Current Work Summary
- Dataset Gap
- Methodological Gap
- Evaluation Gap
- Deployment Gap
- Novel Research Gap
- Suggested Research Questions
- Final Conclusion

---

# 🎯 Key Contributions

- Developed a multi-source research retrieval pipeline using Semantic Scholar and arXiv.
- Implemented semantic search using Sentence Transformers and FAISS.
- Designed a hybrid ranking mechanism combining semantic similarity and keyword relevance.
- Built topic extraction and publication trend analysis modules.
- Developed novelty scoring to estimate idea uniqueness.
- Integrated Groq-hosted LLMs for structured research gap identification.
- Created an interactive Streamlit dashboard for research intelligence and analytics.

---

# 🔮 Future Improvements

- PDF Research Paper Upload
- Citation Network Analysis
- Research Paper Summarization
- Research Recommendation Engine
- Interactive Knowledge Graphs
- Research Collaboration Suggestions

---

# ⚠️ Important Notes

- Do not upload `.env` files.
- Keep API keys secure.
- Use `.gitignore` to exclude sensitive files.
- Generate a new API key if an existing key is exposed.

---

# 👩‍💻 Author

**Ekta Gupta**

B.Tech Computer Science & Artificial Intelligence (CSAI)

Netaji Subhas University of Technology (NSUT)

---

## ⭐ If you found this project useful, consider giving it a star!
