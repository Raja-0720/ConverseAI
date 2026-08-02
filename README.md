# 🤖 ConverseAI

### Agentic AI Assistant powered by LangGraph

ConverseAI is a modern AI assistant built using **LangGraph**, **FastAPI**, and **Streamlit**. It supports conversational AI, Retrieval-Augmented Generation (RAG), conversation memory, tool calling, and persistent chat history.

---

## ✨ Features

- 💬 Conversational AI Assistant
- 🧠 LangGraph Workflow
- 📄 RAG over PDF Documents
- 🔍 Semantic Search with FAISS
- 🛠 Tool Calling
- 🧮 Calculator Tool
- 🌐 Wikipedia Search
- 💾 SQLite Chat History
- 🗂 Multi-session Conversations
- ⚡ FastAPI Backend
- 🎨 Streamlit Frontend
- 🧠 Conversation Memory

---

## 🏗 Architecture

```
          User
            │
            ▼
      Streamlit UI
            │
            ▼
      FastAPI Backend
            │
            ▼
        LangGraph
            │
     ┌──────┴──────┐
     │             │
     ▼             ▼
  LLM (Groq)     Tools
                     │
        ┌────────────┼────────────┐
        ▼            ▼            ▼
   Calculator   Wikipedia     RAG
                                 │
                                 ▼
                              FAISS
                                 │
                                 ▼
                               PDF
```

---

## 🛠 Tech Stack

| Category | Technologies |
|-----------|--------------|
| Language | Python |
| Backend | FastAPI |
| Frontend | Streamlit |
| LLM | Groq (Llama 3.3 70B) |
| Framework | LangGraph |
| RAG | LangChain |
| Embeddings | HuggingFace |
| Vector Store | FAISS |
| Database | SQLite |
| Tools | Wikipedia, Calculator |

---

## 📂 Project Structure

```text
ConverseAI
│
├── app
│   ├── api
│   ├── core
│   ├── database
│   ├── graph
│   ├── memory
│   ├── rag
│   ├── services
│   ├── tools
│   ├── main.py
│   └── schemas.py
│
├── frontend
│   ├── assets
│   ├── components
│   ├── styles
│   ├── utils
│   └── app.py
│
├── screenshots
├── requirements.txt
├── README.md
└── .env.example
```

---

## 🚀 Installation

### Clone the repository

```bash
git clone https://github.com/yourusername/ConverseAI.git
```

```bash
cd ConverseAI
```

### Create virtual environment

```bash
python -m venv .venv
```

### Activate environment

Windows

```bash
.venv\Scripts\activate
```

Linux / Mac

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ⚙ Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
TAVILY_API_KEY=YOUR_TAVILY_API_KEY
HF_TOKEN=YOUR_HF_TOKEN
```

---

## ▶ Run Backend

```bash
uvicorn app.main:app --reload
```
![alt text](image-4.png)
---

## ▶ Run Frontend

```bash
cd frontend
streamlit run app.py
```
![alt text](image-3.png)
---

## 📸 Screenshots

### Home

![alt text](image-2.png)

### Chat

![alt text](image-1.png)

### Chat History

![alt text](image.png)

---

## 🔮 Future Improvements

- File Upload
- Streaming Responses
- Authentication
- PostgreSQL
- Docker Support
- Cloud Deployment
- Multi-Agent Workflow

---

## 👨‍💻 Author

**Raja Kumar**

AI Engineer | Data Scientist | Generative AI Enthusiast

---

## ⭐ If you like this project

Give it a ⭐ on GitHub.