# 🤖 Pushpendra AI — Voice Assistant (FastAPI)

A Gemini-style AI assistant you can talk to by **text or voice**. Built with a
**FastAPI** backend (async + streaming) and a **vanilla HTML/CSS/JS** frontend.
Voice runs entirely in the browser (Web Speech API), so the API key stays safe on the server.

## ✨ Features
- 💬 **Text + 🎙️ voice** input
- 🔊 **Spoken replies** when you ask by voice (toggle in sidebar)
- ⚡ **Streaming replies** (Gemini-style typing effect, via `StreamingResponse`)
- 🧠 **Conversation memory** (full context sent each turn)
- 🗂️ **Multiple chats + history** saved in your browser (New chat / switch / delete)
- 🌐 **Voice language** switch (English-India / Hindi)
- 📱 Responsive (mobile sidebar collapses)

## 📁 Structure
```
gemini-voice-assistant-fastapi/
├── app.py                 # FastAPI backend
├── requirements.txt
├── .env                   # aap banayenge (API key)
├── .env.example
├── .gitignore
├── README.md
├── templates/
│   └── index.html         # UI
└── static/
    ├── style.css
    └── script.js
```

## 🚀 Setup (one time)
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. API key set karein — `.env.example` ko copy karke `.env` banayein:
   ```
   GEMINI_API_KEY=your_key_here
   ```
   Key yahan se: https://aistudio.google.com/apikey

## ▶️ Run
Dono me se koi bhi:
```bash
python app.py
```
ya
```bash
uvicorn app:app --reload
```
Phir browser me kholo: **http://localhost:8000**

> 📘 Bonus: FastAPI auto API-docs deta hai → **http://localhost:8000/docs**
> 🎙️ Voice input (mic) sabse achha **Chrome ya Edge** me chalta hai. Text chat har browser me.

## ☁️ Deploy (optional — live link ke liye)
Voice browser me chalta hai, isliye deploy karne par bhi voice **kaam karta hai**.
Aasaan options: **Render**, **Railway** (start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`).
Deployment ke environment variables me `GEMINI_API_KEY` daalein (`.env` deploy mat karein).

## 🛠️ Model & limits
- Default model: `gemini-2.5-flash-lite` (free tier me zyada daily headroom).
- Behtar quality chahiye to `app.py` me `MODEL = "gemini-2.5-flash"` kar do.
- Free daily limit khatam ho jaye to thodi der baad / agle din try karein, ya billing enable karein.
