from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
import json
import os
from contextlib import asynccontextmanager

# Import services
from shortcut_manager import update_shortcuts, start_listening, get_active_window_title, manager
from rag_service import rag

app = FastAPI(title="Smart PC Shortcut Assistant")

# CORS configuration
origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Shortcut(BaseModel):
    key: str
    action: str
    description: Optional[str] = None

DATA_FILE = "shortcuts.json"

def load_shortcuts():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return [Shortcut(**s) for s in json.load(f)]
        except:
            return []
    return []

def save_shortcuts(shortcuts):
    with open(DATA_FILE, "w") as f:
        json.dump([s.dict() for s in shortcuts], f)

shortcuts_db = load_shortcuts()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Start shortcut listener and register existing
    print("Starting Shortcut Listener...")
    update_shortcuts(shortcuts_db)
    yield
    # Shutdown: Stop listener
    print("Stopping Shortcut Listener...")
    manager.stop()

app.router.lifespan_context = lifespan

@app.get("/")
def read_root():
    return {"status": "active", "message": "Smart PC Shortcut Assistant Backend is running"}

@app.get("/shortcuts", response_model=List[Shortcut])
def get_shortcuts():
    return shortcuts_db

@app.post("/shortcuts")
def add_shortcut(shortcut: Shortcut):
    # Remove existing if key matches
    global shortcuts_db
    shortcuts_db = [s for s in shortcuts_db if s.key != shortcut.key]
    shortcuts_db.append(shortcut)
    save_shortcuts(shortcuts_db)
    update_shortcuts(shortcuts_db)
    return shortcut

@app.delete("/shortcuts/{key}")
def delete_shortcut(key: str):
    global shortcuts_db
    # Handle key encoding if passed in url (e.g. ctrl+c might be encoded)
    # But usually key is simple string.
    shortcuts_db = [s for s in shortcuts_db if s.key != key]
    save_shortcuts(shortcuts_db)
    update_shortcuts(shortcuts_db)
    return {"status": "deleted"}

@app.get("/context")
def get_context():
    title = get_active_window_title()
    return {"active_window": title}

@app.post("/generate-suggestion")
def generate_suggestion(context: str = ""):
    # If context is empty, get current window
    if not context:
        context = get_active_window_title()
    
    suggestion = rag.get_suggestion(context)
    return {"suggestion": suggestion, "context": context}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
