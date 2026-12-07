# Personal AI Portfolio Assistant 🤖

An AI-powered portfolio assistant built with **Retrieval-Augmented Generation (RAG), Google Gemini, and Gradio**. It allows recruiters and visitors to interact with my portfolio through a conversational interface, ask questions about my background, technical skills, projects, and experience, and discover relevant information through natural language.

Instead of navigating a traditional static portfolio, visitors can simply ask questions and receive context-aware responses.

## ✨ Features

Conversational Portfolio: Ask questions about my academic background, technical skills, projects, and experience.

Retrieval-Augmented Generation (RAG): Retrieves relevant information from portfolio documents to generate context-aware answers.

Semantic Search: Uses embeddings and a vector database to retrieve relevant information.

AI-Powered Responses: Uses Google Gemini to generate natural-language responses based on retrieved context.

Recruiter Lead Capture: Identifies visitors expressing professional or recruitment interest and records their email addresses when provided.

Real-Time Telegram Notifications: Sends Telegram notifications when someone expresses interest in my profile, including their email address when available.

Out-of-Scope Question Monitoring: Detects questions that cannot be answered using the information available in my portfolio knowledge base.

Unknown Question Alerts: Sends Telegram notifications when visitors ask questions outside the assistant's provided knowledge, helping identify missing information and improve the knowledge base.
  

  Try My AI Assistant! [here](https://portfolio-ai-assistant-nlv1.onrender.com/)
  
  Ask questions about my technical experience, AI projects, skills, and internship interests...

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| AI Model | Google Gemini |
| Architecture | Retrieval-Augmented Generation (RAG) |
| Embeddings | Text Embeddings |
| Vector Database | ChromaDB |
| Interface | Gradio |
| Deployment | Render |

## 🧠 How It Works

The application follows a Retrieval-Augmented Generation pipeline:

1. **Knowledge Preparation:** Portfolio information and relevant documents are loaded and processed.
2. **Chunking:** Documents are split into smaller text segments.
3. **Embedding Generation:** Text segments are converted into vector embeddings.
4. **Vector Storage:** Embeddings are stored in a Chroma vector database.
5. **Retrieval:** When a visitor asks a question, the system retrieves the most relevant information.
6. **Response Generation:** Retrieved context is passed to Google Gemini to generate a relevant response.
7. **Interaction Tracking:** Relevant leads and unanswered questions can be recorded for future review.

## 📂 Project Structure

```text
portfolio-ai-assistant/
│
├── me/
│   └── Portfolio knowledge base and supporting files
│
├── app.py
├── career_chat_rag.py
├── career_chat_rag.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```


<img width="1470" height="956" alt="image" src="https://github.com/user-attachments/assets/87410712-e51b-425a-95e5-bc4701411309" />


## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/ayucee02/portfolio-ai-assistant.git

cd portfolio-ai-assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and add your Gemini API key using the environment variable name expected by the application.

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit API keys or other credentials to GitHub.

### 5. Run the application

```bash
python app.py
```

Open the local Gradio URL displayed in your terminal.

## 🎯 Project Objective

The goal of this project is to explore how Retrieval-Augmented Generation can make personal portfolios more interactive and useful.

It combines document retrieval, vector embeddings, and large language models to create an AI assistant that can communicate information about a developer's profile in a more accessible way.

## 🔮 Future Improvements

- Improve retrieval quality through better chunking and embedding strategies.
- Add more project-specific knowledge and technical documentation.
- Improve lead tracking and recruiter interaction analytics.
- Expand the assistant's ability to answer technical questions about individual projects.
- Add more robust evaluation of retrieval accuracy and response quality.

## 👩‍💻 Author

**Ayushi**

Third-year Chemical Engineering Undergraduate  
Indian Institute of Technology Delhi

Interested in Software Engineering, Backend Development, Artificial Intelligence, and building AI-powered applications.

- GitHub: [@ayucee02](https://github.com/ayucee02)
- Portfolio Assistant: [Live Demo](https://portfolio-ai-assistant-nlv1.onrender.com/)
- Notion link: [My Portfolio](https://app.notion.com/p/Ayushi-AI-Portfolio-Assistant-42cd17f389b6805293b2ef182894e152?source=copy_link)

---

*Built to make a developer portfolio more interactive, searchable, and conversational.*
