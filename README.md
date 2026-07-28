# 🚀 [Tips Hindawi](https://www.tipshindawi.com/) Challenge (June–July) 2026

> 🏆 This repository is my official submission for the **Tips Hindawi Challenge (June–July 2026)**.

---

## 👤 Participant

| Field | Value |
|-------|-------|
| Full Name | Shahd Khaled Abdullah |
| Project Name | CareerGPT - AI Resume Assistant |
| GitHub Username | shahd10589 |
| Challenge Batch | June–July 2026 |
| Training Program | Large Language Models (LLMs) Program |
| Organization | [**Edrak for Ai**](https://edrak4ai.com/en) |

---

# 📖 Project Overview

CareerGPT is an AI-powered Resume Assistant built using **Large Language Models (LLMs)**, **Retrieval-Augmented Generation (RAG)**, **LangChain**, **Gemini**, and **ChromaDB**.

The application allows users to upload their resumes in PDF format and interact with them through natural language conversations. In addition, it provides an ATS resume analysis and compares the resume with a job description to evaluate the candidate's suitability for a specific role.

The project demonstrates how modern LLM applications combine document processing, vector databases, semantic search, and prompt engineering to build intelligent AI assistants.

---

# ✨ Features

- 📄 Upload PDF resumes.
- 🤖 Chat with your resume using RAG.
- 🔍 Semantic search using Chroma Vector Database.
- ⭐ ATS Resume Score analysis.
- 💼 Job Description Matching.
- 📊 Resume statistics (Pages, Words, Chunks).
- 💬 Chat history support.
- ⚡ Quick action buttons for common questions.
- 🎯 AI-generated interview questions.
- 📝 Resume summary generation.

---

# 🛠️ Technologies Used

### Programming Language

- Python

### AI & LLM

- Google Gemini 3.6 Flash
- LangChain

### Vector Database

- ChromaDB

### Embedding Model

- sentence-transformers/all-MiniLM-L6-v2

### Document Processing

- PyPDF

### Frontend

- Streamlit

### Other Libraries

- python-dotenv
- JSON
- OS

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/shahd10589/CareerGPT.git

cd CareerGPT
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

## 3. Create a .env file

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

## 4. Run the application

```bash
streamlit run app.py
```

---

# 🚀 Usage

1. Launch the application.
2. Upload your resume in PDF format.
3. Click **Process Resume**.
4. Wait until the resume is indexed.
5. Chat with your resume.
6. View your ATS analysis.
7. Paste a Job Description to receive a Job Match analysis.

---

# 🧠 Project Architecture

```
                User
                  │
                  ▼
          Upload Resume (PDF)
                  │
                  ▼
             PDF Loader
                  │
                  ▼
          Text Extraction
                  │
                  ▼
          Resume Splitter
                  │
                  ▼
             Text Chunks
                  │
                  ▼
        Embedding Generation
                  │
                  ▼
             ChromaDB
                  │
                  ▼
              Retriever
                  │
                  ▼
             Prompt Builder
                  │
                  ▼
         Gemini 3.6 Flash
                  │
                  ▼
            Final Response
```

---

# 📂 Project Structure

```
CareerGPT
│
├── backend
│   ├── pdf_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── llm.py
│   ├── rag_chain.py
│   ├── ats_analyzer.py
│   ├── job_matcher.py
│   └── ui.py
│
├── app.py
├── requirements.txt
├── .env
└── README.md
```

---

# 📸 Demo



C:\project\CareerGPT-Demo.mp4

---

# 📈 Results

The application successfully:

- Builds a complete RAG pipeline.
- Retrieves relevant resume information using semantic search.
- Answers resume-related questions accurately.
- Generates ATS evaluation reports.
- Compares resumes against job descriptions.
- Demonstrates practical use of LangChain and Gemini in real-world AI applications.

---

# 🔮 Future Improvements

- Support multiple uploaded resumes.
- Conversation memory across sessions.
- Multi-language support.
- Resume improvement suggestions.
- Export ATS reports as PDF.
- Support DOCX resumes.
- Deploy on Streamlit Cloud or Hugging Face Spaces.
- Add authentication and user accounts.

---

# 📚 About the Challenge

This project was developed as part of the **Tips Hindawi Challenge (June–July 2026)** under the **Large Language Models (LLMs) Program** by **Edrak for AI**.

The challenge focuses on building real-world AI applications using modern LLM technologies, Retrieval-Augmented Generation (RAG), Prompt Engineering, and AI development best practices.

---

# 📄 License

This project is shared for educational and portfolio purposes.

Feel free to explore, learn from, and improve upon this work while giving appropriate credit.