<div align="center">

# 🔬 Autonomous Research Agent

### Intelligent Multi-Step Research Powered by LangGraph, Groq & Tavily

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![LangGraph](https://img.shields.io/badge/LangGraph-Agent-1C3C3C?style=for-the-badge)](https://langchain-ai.github.io/langgraph/)
[![Groq](https://img.shields.io/badge/Groq-Llama_3.3_70B-F55036?style=for-the-badge)](https://groq.com)
[![Tavily](https://img.shields.io/badge/Tavily-Search_API-0EA5E9?style=for-the-badge)](https://tavily.com)
[![License](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

### 🚀 Live Demo

**👉 https://your-streamlit-app.streamlit.app**

### 📂 Repository

**👉 https://github.com/Itsmahnor/Research-Agent**

---

### Research. Analyze. Verify.

Give the agent a topic and it will autonomously:

✅ Plan a research strategy

✅ Generate search queries

✅ Search the web in real-time

✅ Read and analyze sources

✅ Produce a structured report

✅ Fact-check findings

✅ Deliver source-backed results

</div>

---

# 📖 Table of Contents

- Overview
- Features
- Architecture
- Pipeline Workflow
- Tech Stack
- Project Structure
- Installation
- Environment Variables
- Running Locally
- Deployment
- Example Workflow
- Future Improvements
- Contributing
- Author

---

# ✨ Overview

The **Autonomous Research Agent** is an AI-powered research system that performs end-to-end research using a multi-agent workflow built with **LangGraph**.

Unlike a traditional chatbot that answers immediately, this agent follows a structured research pipeline:

1. Plans a research strategy
2. Creates focused search queries
3. Searches the web using Tavily
4. Extracts content from reliable sources
5. Synthesizes findings into a report
6. Reviews and fact-checks the final output

The result is a more reliable, transparent, and source-backed research experience.

---

# 🚀 Key Features

## 🧠 Autonomous Planning

Breaks a broad topic into focused search queries.

## 🔍 Real-Time Web Search

Uses Tavily Search API for up-to-date information.

## 📄 Source Extraction

Reads and extracts information from multiple web pages.

## ✍️ AI Report Generation

Creates structured reports with findings and insights.

## ✅ Fact Verification

Reviews generated content against source material.

## ⚡ Ultra-Fast Inference

Powered by Groq's Llama 3.3 70B model.

## 📊 Live Progress Tracking

Displays each research stage while processing.

## 🎨 Interactive UI

Clean and responsive Streamlit interface.

---

# 🏗️ System Architecture

```text
                    ┌───────────────┐
                    │     USER      │
                    └───────┬───────┘
                            │
                            ▼
                    ┌───────────────┐
                    │  STREAMLIT UI │
                    └───────┬───────┘
                            │
                            ▼
                 ┌─────────────────────┐
                 │ LANGGRAPH WORKFLOW  │
                 └─────────┬───────────┘
                           │
         ┌─────────────────┼─────────────────┐
         ▼                 ▼                 ▼

     PLAN NODE       SEARCH NODE       READ NODE

         ▼                 ▼                 ▼

     SYNTHESIZE NODE ─────► REVIEW NODE

                           ▼

                    FINAL REPORT
```

---

# 🔄 Pipeline Workflow

```mermaid
flowchart LR

START([Start])

PLAN[Generate Search Queries]

SEARCH[Search Web]

READ[Extract Articles]

SYNTHESIZE[Generate Report]

REVIEW[Fact Check]

END([Final Report])

START --> PLAN
PLAN --> SEARCH
SEARCH --> READ
READ --> SYNTHESIZE
SYNTHESIZE --> REVIEW
REVIEW --> END
```

---

# ⚙️ Tech Stack

| Layer | Technology |
|---------|-------------|
| Frontend | Streamlit |
| Agent Workflow | LangGraph |
| LLM | Groq Llama 3.3 70B |
| Search Engine | Tavily Search API |
| Prompt Management | LangChain Core |
| Environment Management | Python Dotenv |

---

# 📂 Project Structure

```text
research-agent/
│
├── agent.py
├── frontend.py
├── requirements.txt
│
├── .env
├── .gitignore
│
└── .streamlit/
    └── secrets.toml
```

### File Descriptions

| File | Purpose |
|--------|----------|
| agent.py | LangGraph workflow and agent logic |
| frontend.py | Streamlit user interface |
| requirements.txt | Project dependencies |
| .env | Local environment variables |
| secrets.toml | Streamlit Cloud secrets |

---

# 🛠️ Installation

## Clone Repository

```bash
git clone https://github.com/Itsmahnor/Research-Agent.git

cd Research-Agent
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Mac/Linux

```bash
python -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key

TAVILY_API_KEY=your_tavily_api_key
```

## Get API Keys

### Groq

https://console.groq.com

### Tavily

https://app.tavily.com

---

# ▶️ Running Locally

Launch the application:

```bash
streamlit run frontend.py
```

Open:

```text
http://localhost:8501
```

---

# ☁️ Deployment

This project is optimized for deployment on Streamlit Cloud.

## Steps

1. Push code to GitHub

2. Login to Streamlit Cloud

3. Create New App

4. Select repository

5. Set:

```text
Main File:
frontend.py
```

6. Add Secrets

```toml
GROQ_API_KEY="your_key"

TAVILY_API_KEY="your_key"
```

7. Deploy 🚀

---

# 📊 Example Workflow

### User Query

```text
Impact of Artificial Intelligence on Healthcare
```

### Agent Actions

```text
1. Generate research plan

2. Create search queries

3. Search the web

4. Read top sources

5. Generate report

6. Verify claims
```

### Final Output

```text
Structured research report

Key findings

Conclusion

References
```

---

# 🔮 Future Improvements

- PDF export support
- Multi-source ranking
- Citation formatting
- Research history
- User authentication
- Vector database memory
- Multi-agent collaboration
- Report download functionality

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository

2. Create a branch

```bash
git checkout -b feature/new-feature
```

3. Commit changes

```bash
git commit -m "Add new feature"
```

4. Push branch

```bash
git push origin feature/new-feature
```

5. Open Pull Request

---

# 👨‍💻 Author

### Mahnoor Sarfraz

GitHub:
https://github.com/Itsmahnor

LinkedIn:
Add Your LinkedIn Profile

Portfolio:
Add Your Portfolio Link

---

# ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the project

📢 Share it with others

---

<div align="center">

### Built with  LangGraph, Groq, Tavily & Streamlit

</div>