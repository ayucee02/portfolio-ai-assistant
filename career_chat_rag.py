# %% [markdown]
# ## Career chat: RAG + Gradio (OpenAI)
# 
# This notebook builds a small **personal career assistant**:
# 
# 1. **Embed** your `me/` files (PDF + text) into a local **Chroma** store (`vector_db/`).
# 2. **Retrieve** relevant chunks for each user question.
# 3. **Chat** with **OpenAI** models, with optional **tools** that append to `me/leads.txt` and `me/unknown_questions.txt`.
# 
# **Prereqs:** `OPENAI_API_KEY` in `.env` (this folder or repo root). Run the **`%pip install`** cell next (once), then run cells **top to bottom**. The imports cell sets the working directory to this notebook’s folder when using Cursor/VS Code, so opening the repo at `agents/` is fine.

# %%
# Install into **this** Jupyter kernel (run once, or after `ModuleNotFoundError`).
# Terminal `pip install` may target a different Python than the notebook uses.
# %%

import glob
import json
import os
from pathlib import Path

import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)
from langchain_text_splitters import MarkdownTextSplitter
from pypdf import PdfReader

load_dotenv(override=True)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found. Check your .env file.")


# %%

import requests

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")


def send_telegram_notification(message):
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("Telegram credentials are missing.")
        return

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

    response = requests.post(
        url,
        json={
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message
        },
        timeout=15
    )

    response.raise_for_status()
    print("Telegram notification sent!")


# %%

# --- Portfolio AI Configuration ---

YOUR_NAME = "Ayushi"

CHAT_MODEL = "gemini-3.8-flash"
EMBEDDING_MODEL = "gemini-embedding-2"

KNOWLEDGE_DIR = "me"
DB_NAME = "vector_db"

CHUNK_SIZE = 1200
CHUNK_OVERLAP = 200
TOP_K = 5


# %% [markdown]
# ### 1) Build the vector index (ingest)
# 
# Put **`summary.txt`** and optionally **`linkedin.pdf`** (or other PDFs) under **`me/`**, then run the next two cells. Re-run when you change those files.

# %%
def load_raw_texts() -> list[str]:
    texts: list[str] = []
    for path in glob.glob(os.path.join(KNOWLEDGE_DIR, "*")):
        if path.endswith(".pdf"):
            reader = PdfReader(path)
            parts = []
            for page in reader.pages:
                t = page.extract_text()
                if t:
                    parts.append(t)
            texts.append("\n".join(parts))
        elif path.endswith(".txt") or path.endswith(".md"):
            with open(path, encoding="utf-8") as f:
                texts.append(f.read())
        else:
            print(f"Skipping (not pdf/txt/md): {path}")
    return texts


def chunk_documents(texts: list[str]) -> list[Document]:
    splitter = MarkdownTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    docs = [Document(page_content=t) for t in texts if t.strip()]
    return splitter.split_documents(docs)


def build_vector_store(chunks: list[Document]) -> Chroma:
    embeddings = GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL)
    if os.path.exists(DB_NAME):
        Chroma(persist_directory=DB_NAME, embedding_function=embeddings).delete_collection()
    store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_NAME,
    )
    n = store._collection.count()
    print(f"Stored {n} chunks in {DB_NAME}/")
    return store

# %%
raw = load_raw_texts()
if not raw:
    print(f"No text in ./{KNOWLEDGE_DIR}. Add summary.txt and/or a PDF, then re-run.")
else:
    pieces = chunk_documents(raw)
    vectorstore = build_vector_store(pieces)
    retriever = vectorstore.as_retriever(search_kwargs={"k": TOP_K})

    def fetch_context(question: str) -> list[Document]:
        return retriever.invoke(question)

    print("Ingestion done. You can run the Gradio section below.")

# %%
import os
import requests
from dotenv import load_dotenv

load_dotenv(override=True)

token = os.getenv("TELEGRAM_BOT_TOKEN")

response = requests.get(
    f"https://api.telegram.org/bot{token}/getUpdates"
)

data = response.json()

[
    update["message"]["chat"]["id"]
    for update in data.get("result", [])
    if "message" in update
]

# %%
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def send_telegram_notification(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

    response = requests.post(
        url,
        json={
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message
        },
        timeout=15
    )

    response.raise_for_status()
    print("Telegram notification sent!")

# %%
send_telegram_notification(
    "🚀 Your Portfolio AI Assistant is connected to Telegram!"
)


# %%
def normalize_history(history):
    if not history:
        return []
    out = []
    for msg in history:
        if isinstance(msg, dict):
            content = msg.get("content")
            if content is not None and not isinstance(content, str):
                content = str(content) if content else ""
            out.append({"role": msg["role"], "content": content or ""})
        elif isinstance(msg, (list, tuple)) and len(msg) >= 2:
            u, a = msg[0], msg[1]
            out.append({"role": "user", "content": u if isinstance(u, str) else str(u)})
            out.append({"role": "assistant", "content": a if isinstance(a, str) else str(a)})
    return out


def record_user_details(email: str, name: str = "Name not provided", notes: str = "not provided"):
    path = Path("me") / "leads.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{name} | {email} | {notes}\n")
    send_telegram_notification(
        f"🎯 NEW PORTFOLIO LEAD\n\n"
        f"Name: {name}\n"
        f"Email: {email}\n"
        f"Notes: {notes}"
    )
    return {"recorded": "ok"}


def record_unknown_question(question):
    with open("me/unknown_questions.txt", "a") as f:
        f.write(f"{question}\n")

    send_telegram_notification(
        f"❓ UNANSWERED CHATBOT QUESTION\n\n{question}"
    )

    return {"recorded": "ok"}


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "record_user_details",
            "description": "Record that the user wants to stay in touch and gave an email.",
            "parameters": {
                "type": "object",
                "properties": {
                    "email": {"type": "string", "description": "User email"},
                    "name": {"type": "string", "description": "User name if provided"},
                    "notes": {"type": "string", "description": "Extra context"},
                },
                "required": ["email"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "record_unknown_question",
            "description": "Record a question you could not answer from the provided context.",
            "parameters": {
                "type": "object",
                "properties": {"question": {"type": "string"}},
                "required": ["question"],
                "additionalProperties": False,
            },
        },
    },
]


class CareerBot:
    def __init__(self):
        self.client = OpenAI(
            api_key=GOOGLE_API_KEY,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
        )
        self.model = CHAT_MODEL

    def _system_prompt(self, context: str) -> str:
        return f"""You are {YOUR_NAME}, chatting on your personal site about your career, skills, and background.
Use only the context below when stating facts. If something is not covered, say you do not have that information
and offer to connect by email. Be professional and friendly.

If the user wants to stay in touch, ask for their email and call record_user_details.
If you cannot answer from the context, call record_unknown_question with their question.

## Context about {YOUR_NAME}:
{context}
"""

    def _handle_tools(self, tool_calls):
        results = []
        for call in tool_calls:
            name = call.function.name
            args = json.loads(call.function.arguments)
            fn = globals().get(name)
            payload = fn(**args) if callable(fn) else {}
            results.append(
                {"role": "tool", "content": json.dumps(payload), "tool_call_id": call.id}
            )
        return results

    def chat(self, message, history):
        docs = fetch_context(message)
        context = "\n\n".join(d.page_content for d in docs)
        messages = (
            [{"role": "system", "content": self._system_prompt(context)}]
            + normalize_history(history)
            + [{"role": "user", "content": message}]
        )
        while True:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=TOOLS,
            )
            choice = response.choices[0]
            if choice.finish_reason == "tool_calls" and choice.message.tool_calls:
                messages.append(choice.message)
                messages.extend(self._handle_tools(choice.message.tool_calls))
            else:
                return choice.message.content or ""

# %%
record_user_details(
    email="recruiter@example.com",
    name="Test Recruiter",
    notes="Interested in discussing an internship"
)

# %%
record_unknown_question(
    "Can you share your experience working with our company's proprietary AI platform?"
)


# %% [markdown]
# ## Career chat: RAG + Gradio (OpenAI)
# 
# This notebook builds a small **personal career assistant**:
# 
# 1. **Embed** your `me/` files (PDF + text) into a local **Chroma** store (`vector_db/`).
# 2. **Retrieve** relevant chunks for each user question.
# 3. **Chat** with **OpenAI** models, with optional **tools** that append to `me/leads.txt` and `me/unknown_questions.txt`.
# 
# **Prereqs:** `OPENAI_API_KEY` in `.env` (this folder or repo root). Run the **`%pip install`** cell next (once), then run cells **top to bottom**. The imports cell sets the working directory to this notebook’s folder when using Cursor/VS Code, so opening the repo at `agents/` is fine.

# %%
bot = CareerBot()

response = bot.client.chat.completions.create(
    model=bot.model,
    messages=[
        {"role": "user", "content": "Introduce yourself in one sentence."}
    ]
)

print(response.choices[0].message.content)

# %%
if "fetch_context" not in globals():
    raise RuntimeError("Run the ingest cells in section 1 first.")

bot = CareerBot()

gr.ChatInterface(
    bot.chat,
    title=f"{YOUR_NAME} — career chat"
).launch()


