# 🎓 AP StudyMate
### AI-Powered Learning Assistant for AP Students

> An intelligent Retrieval-Augmented Generation (RAG) platform that transforms AP course materials into an interactive AI learning experience. Students can upload lecture slides and notes, ask contextual questions, generate personalized revision resources, and receive reliable AI-generated explanations grounded in their own study materials.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-red?style=for-the-badge&logo=streamlit)
![LangChain](https://img.shields.io/badge/LangChain-RAG-success?style=for-the-badge)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4.1--mini-black?style=for-the-badge)
![ChromaDB](https://img.shields.io/badge/VectorDB-ChromaDB-purple?style=for-the-badge)

---

# 🌐 Live Demo

🔗 **Application**  
https://ap-studymate.streamlit.app/

🔗 **GitHub Repository**  
https://github.com/iramishtiaq/AP-StudyMate

---

# 📖 Project Overview

Preparing for Advanced Placement (AP) examinations often requires students to study from multiple learning resources including lecture slides, class notes, worksheets, and practice questions. Searching through hundreds of slides to find a single concept is both time-consuming and inefficient.

**AP StudyMate** addresses this challenge by combining **Retrieval-Augmented Generation (RAG)**, **Large Language Models (LLMs)**, and **semantic search** to create an AI-powered learning assistant that understands a student's own course materials.

Unlike traditional AI chatbots that rely solely on general knowledge, AP StudyMate retrieves relevant information from uploaded documents before generating responses. This approach improves answer reliability while keeping explanations grounded in course-specific content.

The current version supports:

- AP Computer Science A (CSA)
- AP Computer Science Principles (CSP)

The application has been designed using a modular architecture that enables future expansion to additional AP subjects such as Calculus, Physics, Biology, and Statistics without modifying the core AI pipeline.
<p align="center">
<img width="2940" height="3374" alt="image" src="https://github.com/user-attachments/assets/5a5f645b-9974-44af-b8ac-7950cf6ecbec" />
</p>

# ⭐ Project Highlights

- 🤖 AI-powered learning assistant built with Retrieval-Augmented Generation (RAG)
- 📚 Supports AP Computer Science A and AP Computer Science Principles
- 📄 Processes PDF and PowerPoint study materials
- 💬 Conversational AI tutor with multi-turn memory
- 🧠 AI-generated summaries, quizzes, flashcards, revision notes, and mind maps
- 📊 Built-in analytics for latency, token usage, confidence, and user feedback
- ☁️ Deployed on Streamlit Community Cloud

---

# 🎯 Problem Statement

Students often spend significant time navigating lecture slides and notes before they can begin effective revision. Existing AI assistants provide generic explanations that may not align with course-specific terminology or teaching materials.

AP StudyMate solves this problem by allowing students to interact directly with their own learning resources through natural language. The system retrieves relevant content from uploaded documents and generates responses that remain grounded in those materials, reducing hallucinations and improving learning efficiency.

---

# 🚀 Core Capabilities

## 📂 Intelligent Knowledge Base

- Upload PDF lecture notes
- Upload PowerPoint (PPT/PPTX) slides
- Automatic document parsing
- Content-aware chunking
- OpenAI embeddings
- ChromaDB vector database

---

## 📚 AI Learning Assistant

### Study Mode

Provides responses strictly grounded in uploaded course materials.

**Capabilities**

- Retrieval-Augmented Question Answering
- Source Citations
- Retrieval Confidence Indicator
- Hallucination Reduction
- Course-aware document retrieval

---

### 👨‍🏫 Tutor Mode

Acts as an interactive AI tutor that explains concepts naturally while remaining grounded in uploaded notes.

**Capabilities**

- Conversational tutoring
- Step-by-step explanations
- Context-aware responses
- Follow-up question understanding
- Query rewriting
- Example generation

---

## 📝 Revision Tools

Generate revision resources automatically.

- AI Summaries
- Revision Notes
- Key Concept Extraction
- AI-generated Mermaid Mind Maps

---

## 🧠 Practice Tools

Automatically generate learning activities from uploaded study materials.

- Quiz Generation
- Flashcards
- True / False Questions
- Fill-in-the-Blank Questions

---

## 📊 Analytics Dashboard

Monitor AI performance and application usage.

Tracks

- Response latency
- Token usage
- Estimated API cost
- User feedback
- Confidence score
- Guardrail activation

---

# 🏗 System Architecture

<p align="center">
<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/e595dac4-323f-4059-bffd-9aa2c63b2328" />
</p>
---

# 🧠 AI Pipeline

The application extends a traditional Retrieval-Augmented Generation workflow with additional AI engineering components.

### Retrieval Layer

- Semantic vector search
- Content-aware chunking
- Confidence scoring
- Course-aware retrieval

### Conversation Layer

- Conversational memory
- Query rewriting
- Context caching
- Multi-turn interactions

### Generation Layer

- Study Mode
- Tutor Mode
- Revision generation
- Practice generation

### Monitoring Layer

- Feedback logging
- Token tracking
- Latency monitoring
- Cost estimation

---

# 💡 Design Decisions

Several architectural decisions were made to improve system reliability, scalability, and user experience.

### Retrieval-Augmented Generation (RAG)

Responses are generated from retrieved study materials instead of relying solely on model knowledge, reducing hallucinations and improving answer reliability.

### Content-aware Chunking

Different chunking strategies preserve Java code, numerical examples, and formulas to improve retrieval quality.

### Conversational Memory

Previous conversation context is reused when appropriate, enabling natural follow-up questions without repeating document retrieval.

### Query Rewriting

Ambiguous follow-up questions are automatically rewritten into standalone queries, improving retrieval accuracy.

### Modular Architecture

The application is designed so additional AP subjects can be added with minimal modifications to the core RAG pipeline.

---

# 🔬 Engineering Highlights

This project demonstrates several production-oriented AI engineering concepts.

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- OpenAI Embeddings
- Chroma Vector Database
- Conversational Memory
- Query Rewriting
- Context Caching
- Content-aware Chunking
- Prompt Engineering
- Confidence Scoring
- Source Attribution
- AI Guardrails
- Feedback Collection
- Latency Monitoring
- Token & Cost Tracking
- Modular Multi-course Architecture

---

# ⚙ Technology Stack

| Category | Technologies |
|-----------|--------------|
| Frontend | Streamlit |
| Language | Python 3.12 |
| LLM | OpenAI GPT-4.1-mini |
| AI Framework | LangChain |
| Vector Database | ChromaDB |
| Embeddings | OpenAI Embeddings |
| PDF Processing | PyMuPDF |
| PowerPoint Processing | python-pptx |

---

# 📁 Project Structure

```text
AP-StudyMate/
│
├── app.py                 # Main application
├── config.py              # Global configuration
├── pages/                 # Streamlit pages
├── services/              # RAG pipeline & AI services
├── components/            # Reusable UI components
├── utils/                 # Helper utilities
├── images/                # README assets
├── requirements.txt
└── README.md
```

---

# 🚀 Getting Started

## Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AP-StudyMate.git

cd AP-StudyMate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file.

```text
OPENAI_API_KEY=your_openai_api_key
```

---

## Run the application

```bash
streamlit run app.py
```

---

# 📸 Application Screenshots
- Home Page
<p align="center">
<img width="2940" height="3374" alt="image" src="https://github.com/user-attachments/assets/9e72fe0c-39d5-4cf1-b5fc-4db4fa593f2e" />
</p>


- Upload Documents
<p align="center">
<img width="2940" height="2174" alt="screencapture-ap-studymate-streamlit-app-Upload-2026-08-03-22_28_56" src="https://github.com/user-attachments/assets/e0a05c3a-af33-4d8f-8f9c-7e7d715f8b1f" />
</p>


- Learn Page
<p align="center">
<img width="2940" height="2404" alt="screencapture-ap-studymate-streamlit-app-Learn-2026-08-03-22_21_34" src="https://github.com/user-attachments/assets/1764dd94-65f7-4709-942e-8d7b8714b55e" />
</p>


- Tutor Mode
<p align="center">
<img width="2940" height="4754" alt="screencapture-ap-studymate-streamlit-app-Learn-2026-08-03-22_22_16" src="https://github.com/user-attachments/assets/37c0e17a-eecc-4436-afdf-a899271622c6" />
</p>


- Revision Tools
  <p align="center">
  <img width="2940" height="3772" alt="screencapture-ap-studymate-streamlit-app-Revise-2026-08-03-22_22_49" src="https://github.com/user-attachments/assets/43fe6713-50d8-4191-a43d-9644b4317024" />
  <img width="2940" height="3412" alt="screencapture-ap-studymate-streamlit-app-Revise-2026-08-03-22_23_15" src="https://github.com/user-attachments/assets/b583c5a8-310e-40b0-a9a1-7d724913b038" />
  <img width="2940" height="2530" alt="screencapture-ap-studymate-streamlit-app-Revise-2026-08-03-22_23_34" src="https://github.com/user-attachments/assets/84429595-fefa-466c-9189-b9629febecfb" />
  <img width="2940" height="4454" alt="screencapture-ap-studymate-streamlit-app-Revise-2026-08-03-22_24_00" src="https://github.com/user-attachments/assets/7a73cb77-b839-4823-8e3d-39b77677663f" />
  </p>


- Practice Tools
<p align="center">
<img width="2940" height="1662" alt="screencapture-ap-studymate-streamlit-app-Practice-2026-08-03-22_24_35" src="https://github.com/user-attachments/assets/4e7e0926-adc8-43a7-a394-356c5d816795" />
<img width="2940" height="1662" alt="screencapture-ap-studymate-streamlit-app-Practice-2026-08-03-22_24_51" src="https://github.com/user-attachments/assets/7e2a3bed-d152-49bb-a8e5-30d6dd25df8a" />
<img width="2940" height="1744" alt="screencapture-ap-studymate-streamlit-app-Practice-2026-08-03-22_25_30" src="https://github.com/user-attachments/assets/3f04e24b-20a3-47e2-b464-a09d53b5332f" />
<img width="2940" height="1662" alt="screencapture-ap-studymate-streamlit-app-Practice-2026-08-03-22_25_53" src="https://github.com/user-attachments/assets/b645b58f-2390-4e1e-bf2f-26de83564ad7" />
<img width="2940" height="4006" alt="screencapture-ap-studymate-streamlit-app-Practice-2026-08-03-22_26_22" src="https://github.com/user-attachments/assets/deeeb5cd-0550-4021-ad93-f0f6ba9a52dc" />
</p>


- Analytics Dashboard
<p align="center">
<img width="2940" height="4228" alt="screencapture-ap-studymate-streamlit-app-Analytics-2026-08-03-22_26_36" src="https://github.com/user-attachments/assets/8c6b7ec8-387b-4cf7-ac28-5231639c2f4b" />
</p>

---

# 📈 Project Highlights

- AI-powered educational platform
- Multi-page Streamlit application
- Retrieval-Augmented Generation (RAG)
- Conversational AI tutor
- Intelligent document search
- Modular architecture
- Deployed on Streamlit Community Cloud
- Designed for future expansion across AP subjects

---

# 🔮 Future Roadmap

### Learning Experience

- Adaptive quizzes
- Personalized revision plans
- Student progress tracking

### Platform

- Multi-user authentication
- Cloud document storage
- Teacher dashboard
- Learning analytics

### AI Enhancements

- Voice-enabled AI tutor
- Image-based question answering
- Multi-agent learning assistants
- Support for all AP subjects

---

# 📚 Lessons Learned

Building AP StudyMate provided valuable experience in designing production-oriented AI applications.

Key learnings include:

- Designing Retrieval-Augmented Generation (RAG) pipelines
- Improving retrieval quality through content-aware chunking
- Implementing conversational memory and query rewriting
- Optimizing latency using context caching
- Building modular AI systems that support future scalability

---

# 👩‍💻 Author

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
