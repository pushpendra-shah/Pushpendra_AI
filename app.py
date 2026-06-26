import os
import time

from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

MODEL = "gemini-2.5-flash-lite"

SYSTEM_PROMPT = (
    "You are Pushpendra AI, a friendly and helpful voice assistant. "
    "Keep replies clear, warm and conversational. Reply in Hinglish "
    "(Hindi + English mix) unless the user clearly writes in pure English. "
    "Replies may be read aloud, so avoid heavy markdown, long code blocks, "
    "or huge bullet lists unless the user specifically asks for them. "
    "Use the full conversation history to stay in context."
)

app = FastAPI(title="Pushpendra AI")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
client = genai.Client(api_key=API_KEY) if API_KEY else None


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


def build_contents(messages):
    """Browser se aaye messages ko Gemini format me badalta hai (assistant -> 'model')."""
    contents = []
    for m in messages:
        role = "user" if m.role == "user" else "model"
        contents.append({"role": role, "parts": [{"text": m.content}]})
    return contents


@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/chat")
async def chat(req: ChatRequest):
    if client is None:
        return StreamingResponse(
            iter(["⚠️ Server par GEMINI_API_KEY set nahi hai. '.env' file me key daaliye."]),
            media_type="text/plain; charset=utf-8",
        )

    contents = build_contents(req.messages)

    def generate():
        last_err = None
        for attempt in range(3): 
            produced = False
            try:
                stream = client.models.generate_content_stream(
                    model=MODEL,
                    contents=contents,
                    config={"system_instruction": SYSTEM_PROMPT},
                )
                for chunk in stream:
                    if getattr(chunk, "text", None):
                        produced = True
                        yield chunk.text
                if not produced:
                    yield "Hmm, iska jawab nahi mila. Thoda alag tarike se puchiye?"
                return  
            except Exception as e:
                msg = str(e)
                low = msg.lower()
                print(f"[chat] attempt {attempt + 1}: {msg}")

                if "resource_exhausted" in low or "429" in msg or "quota" in low:
                    yield ("⏳ Rate limit ho gaya (free tier ki daily limit). "
                           "Thodi der baad ya kal try kijiye — ya billing enable karke limit hata sakte ho.")
                    return
                if "api key" in low or "permission" in low or "403" in msg or "401" in msg:
                    yield "🔑 API key problem — key galat ya expired ho sakti hai."
                    return

                if produced:
                    yield "\n\n⚠️ (Jawab beech me ruk gaya — dobara bhejiye.)"
                    return

                last_err = msg
                time.sleep(1.2 * (attempt + 1))

        yield "⏳ Gemini abhi high demand me hai (503). 10-15 second baad dobara bhejiye."

    return StreamingResponse(generate(), media_type="text/plain; charset=utf-8")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)