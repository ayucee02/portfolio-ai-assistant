# Personal AI Portfolio Assistant 🤖

An AI-powered portfolio assistant built with **Retrieval-Augmented Generation (RAG), Google Gemini, and Gradio**. It allows recruiters and visitors to interact with my portfolio through a conversational interface, ask questions about my background, technical skills, projects, and experience, and discover relevant information through natural language.

Instead of navigating a traditional static portfolio, visitors can simply ask questions and receive context-aware responses.

## ✨ Features

- **Conversational Portfolio:** Ask questions about my academic background, technical skills, projects, and experience.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information from portfolio documents to generate context-aware answers.
- **Semantic Search:** Uses embeddings and a vector database to retrieve relevant information.
- **AI-Powered Responses:** Uses Google Gemini to generate natural-language responses based on retrieved context.
- **Recruiter Lead Capture:** Identifies visitors expressing professional or recruitment interest and records their email addresses when provided.
- **Real-Time Telegram Notifications:** Notifies me through Telegram whenever someone expresses interest in my profile, including their email address when available.
- **Out-of-Scope Question Monitoring:** Detects questions that cannot be answered using the information provided in my portfolio knowledge base.
- **Unknown Question Alerts:** Sends Telegram notifications when visitors ask questions outside the assistant's available knowledge, helping me identify missing information and improve the knowledge base.

## 🌐 Try My AI Assistant!

**[Launch My AI Portfolio Assistant](https://portfolio-ai-assistant-nlv1.onrender.com/)**

Ask questions about my technical experience, AI projects, skills, and internship interests through an interactive conversational interface.

## 🖥️ Web Interface

The application provides a simple conversational interface where visitors can interact with my portfolio and explore my experience.

<img width="1470" height="956" alt="image" src="https://github.com/user-attachments/assets/87410712-e51b-425a-95e5-bc4701411309" />

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| AI Model | Google Gemini |
| Architecture | Retrieval-Augmented Generation (RAG) |
| Embeddings | Text Embeddings |
| Vector Database | ChromaDB |
| Interface | Gradio |
| Notifications | Telegram Bot API |
| Deployment | Render |

## 🧠 How It Works

The application follows a Retrieval-Augmented Generation pipeline:

1. **Knowledge Preparation:** Portfolio information and relevant documents are loaded and processed.
2. **Chunking:** Documents are split into smaller text segments.
3. **Embedding Generation:** Text segments are converted into vector embeddings.
4. **Vector Storage:** Embeddings are stored in a Chroma vector database.
5. **Retrieval:** When a visitor asks a question, the system retrieves the most relevant information.
6. **Response Generation:** Retrieved context is passed to Google Gemini to generate a relevant response.
7. **Lead Capture:** When a visitor expresses professional interest, their email address is recorded if provided.
8. **Telegram Notifications:** Notifications are sent when a potential recruiter or interested visitor is identified.
9. **Knowledge Gap Detection:** Questions outside the information provided to the assistant are tracked and reported through Telegram notifications.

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

Create a `.env` file in the project root and add the credentials required by the application.

```env
GEMINI_API_KEY=your_gemini_api_key
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
TELEGRAM_CHAT_ID=your_telegram_chat_id
```

Use the exact variable names expected by your application code. Never commit API keys, bot tokens, or other credentials to GitHub.

### 5. Run the application

```bash
python app.py
```

Open the local Gradio URL displayed in your terminal.

## 🎯 Project Objective

The goal of this project is to explore how Retrieval-Augmented Generation can make personal portfolios more interactive and useful.

It combines document retrieval, vector embeddings, large language models, and Telegram-based notifications to create an AI assistant that can communicate information about a developer's profile while also identifying potential professional opportunities and knowledge gaps.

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

- **GitHub:** [@ayucee02](https://github.com/ayucee02)
- **Portfolio Assistant:** [Live Demo](https://portfolio-ai-assistant-nlv1.onrender.com/)
- **Notion:** [My Portfolio](https://app.notion.com/p/Ayushi-AI-Portfolio-Assistant-42cd17f389b6805293b2ef182894e152?source=copy_link)

---

*Built to make a developer portfolio more interactive, searchable, and conversational.*
