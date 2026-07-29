# 📚 AP StudyMate

> An AI-powered study assistant that transforms lecture notes into an interactive learning experience using Retrieval-Augmented Generation (RAG), Large Language Models, and vector search.

AP StudyMate allows students to upload their own study materials (PDFs or PowerPoint presentations) and instantly interact with them through an AI tutor. Instead of manually reviewing notes, students can ask questions, generate revision summaries, practice with quizzes, create flashcards, and reinforce concepts using multiple learning activities.

This project was built as part of my transition into AI Engineering to demonstrate practical experience with modern LLM application development using LangChain, OpenAI, Streamlit, and ChromaDB.

---

## 🎯 Motivation

Most AI chatbots answer questions based on their general knowledge. While useful, they aren't ideal for studying specific course material.

The goal of AP StudyMate is to solve this problem by grounding every response in the student's uploaded documents using Retrieval-Augmented Generation (RAG). This enables personalized learning without requiring the model to memorize the content beforehand.

---

# ✨ Features

### 📄 Upload Study Material

- Upload PDF and PowerPoint files
- Automatic text extraction
- Intelligent text chunking
- OpenAI embedding generation
- Persistent Chroma vector database

---

### 💬 Learn

Ask natural language questions about your uploaded notes.

The application retrieves the most relevant document chunks before sending them to the LLM, allowing answers to remain focused on the uploaded content.

Example:

> "Explain the difference between supervised and unsupervised learning."

---

### 📖 Revise

Generate concise revision notes from uploaded material.

Perfect for reviewing large chapters before exams.

---

### 📝 Multiple Choice Quiz

Automatically generate multiple-choice questions from the uploaded documents.

Features:

- Adjustable difficulty
- Configurable number of questions
- Instant scoring
- Answer explanations

---

### 🃏 Flashcards

Generate AI-powered flashcards for quick revision and active recall.

---

### ✅ True / False

Practice key concepts using automatically generated True/False questions with explanations.

---

### ✍️ Fill in the Blank

Generate interactive fill-in-the-blank exercises that encourage students to actively recall important concepts.

---

# 🏗️ System Architecture

```
                Upload Documents
                       │
                       ▼
            Text Extraction
                       │
                       ▼
              Text Chunking
                       │
                       ▼
          OpenAI Embeddings API
                       │
                       ▼
           Chroma Vector Database
                       │
                       ▼
               Similarity Search
                       │
                       ▼
           Retrieved Context Chunks
                       │
                       ▼
                 OpenAI GPT Model
                       │
                       ▼
             Streamlit User Interface
```

---

# 🛠️ Technology Stack

| Category | Technology |
|-----------|------------|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | OpenAI GPT |
| Framework | LangChain |
| Vector Database | ChromaDB |
| Embeddings | OpenAI Embeddings |
| Document Processing | PyMuPDF, python-pptx |
| Environment | Python Virtual Environment |
| Version Control | Git & GitHub |

---

# 📂 Project Structure

```
AP-StudyMate/
│
├── assets/
├── components/
├── data/
├── pages/
├── services/
├── utils/
│
├── app.py
├── config.py
├── requirements.txt
└── README.md
```

The project follows a modular architecture where document processing, retrieval, prompt generation, and UI components are separated into individual modules for maintainability and future scalability.

---

# 🧠 AI Concepts Demonstrated

This project showcases several core concepts used in modern LLM applications:

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Vector Embeddings
- Similarity Search
- Prompt Engineering
- Context Injection
- Large Language Model Integration
- Document Processing Pipeline
- Interactive AI Applications

---

# 🚀 Getting Started

## Clone the repository

```bash
git clone https://github.com/iramishtiaq/AP-StudyMate.git
cd AP-StudyMate
```

## Create a virtual environment

```bash
python -m venv venv
```

## Activate the environment

macOS/Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Configure environment variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key
```

## Run the application

```bash
streamlit run app.py
```

---

# 📸 Application Preview

Screenshots will be added after deployment.

- Home Page
- Upload Documents
- Learn
- Revise
- Quiz
- Flashcards
- Practice Activities

---

# 🚧 Future Improvements

The current version focuses on building a complete RAG learning platform. Planned improvements include:

- Source citations for every answer
- Hallucination guardrails
- Confidence scoring
- User feedback collection
- Learning analytics dashboard
- Conversation memory
- Multi-document knowledge base
- User authentication
- Cloud deployment

---

# 📈 What I Learned

Building AP StudyMate provided hands-on experience with the complete lifecycle of an AI application—from document ingestion and vector indexing to prompt engineering and frontend integration.

Key lessons included:

- Designing modular AI applications
- Working with vector databases
- Implementing Retrieval-Augmented Generation
- Structuring prompts for reliable outputs
- Managing AI workflows with LangChain
- Building interactive applications with Streamlit
- Organizing a production-style Python project

---

# 👩‍💻 About the Developer

Hi! I'm **Iram Ishtiaq**, a Computer Science educator transitioning into AI Engineering.

This project is part of my AI engineering portfolio and reflects my interest in building practical AI applications that solve real-world problems using modern LLM technologies.

I'm currently expanding my skills in:

- Agentic AI
- Retrieval-Augmented Generation
- LangGraph
- AI Automation
- Production-ready LLM Applications

---

# 🤝 Contributing

Contributions, suggestions, and feedback are always welcome. Feel free to fork the repository or open an issue if you have ideas for improvement.

---

# ⭐ If you found this project interesting...

Please consider giving it a ⭐ on GitHub.

It helps support the project and encourages further development.
