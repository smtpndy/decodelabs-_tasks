# 🤖 AI Chatbot with Memory

A simple, professional AI chatbot built with **Python**, **Streamlit**, and **Google Gemini API**.
The chatbot maintains a full conversation history — so it actually remembers what you said earlier!

---

## 📌 Project Overview

Most basic chatbots forget the conversation after each message. This project solves that by passing
the **entire chat history** to the Gemini API on every request, giving the model full context and
making it feel like a real back-and-forth conversation.

---

## ✨ Features

| Feature | Details |
|---|---|
| 💬 Chat Interface | Clean bubble-style user & AI messages |
| 🧠 Conversation Memory | Full history passed to Gemini every turn |
| 📨 Send Button | Submit with button click or keyboard shortcut |
| 🗑️ Clear Chat | One-click conversation reset |
| ⏳ Loading Spinner | Shows while Gemini generates a response |
| 🚫 Empty Input Guard | Warns before sending blank messages |
| 🔑 Secure API Key | Stored in `.env`, never hardcoded |
| ❌ Error Handling | Graceful messages on API failure |

---

## 🛠️ Tech Stack

- **Python 3.9+**
- **Streamlit** — UI framework
- **Google Generative AI SDK** (`google-generativeai`) — Gemini model access
- **python-dotenv** — Load secrets from `.env`

---

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/AI-Chatbot-With-Memory.git
cd AI-Chatbot-With-Memory
```

### 2. Create and activate a virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your API key
1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey) and create a free API key.
2. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env        # macOS/Linux
   copy .env.example .env      # Windows
   ```
3. Open `.env` and replace the placeholder with your actual key:
   ```
   GEMINI_API_KEY=your_real_key_here
   ```

---

## ▶️ Running the App

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

---

## 📁 Folder Structure

```
AI-Chatbot-With-Memory/
│
├── app.py              # Main Streamlit application (all logic lives here)
├── requirements.txt    # Python dependencies
├── .env.example        # API key template (safe to commit)
├── .env                # Your real secrets — DO NOT commit this!
├── .gitignore          # Ignores .env, venv, cache, etc.
└── README.md           # This file
```

---

## 📸 Screenshots

> _Add your screenshots here after running the app._

| Chat in action | Empty state |
|---|---|
| _(screenshot)_ | _(screenshot)_ |

---

## 🔒 Security Note

Your `.env` file is listed in `.gitignore`. **Never commit your API key to version control.**

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 🙌 Acknowledgements

- [Google Gemini API](https://ai.google.dev/)
- [Streamlit](https://streamlit.io/)
