from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import HTMLResponse
import webbrowser
import os
from core.agent import run_agent

app = FastAPI()

class Request(BaseModel):
    message: str

@app.post("/chat")
def chat(req: Request):
    return {"response": run_agent(req.message)}

# ✅ FIXED PATH (important)
@app.get("/", response_class=HTMLResponse)
def home():
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(base_dir, "frontend", "index.html")

        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"<h2>Error loading UI: {str(e)}</h2>"

# 🚀 Auto open browser
@app.on_event("startup")
def open_browser():
    webbrowser.open("http://127.0.0.1:8000/")