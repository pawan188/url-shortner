from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, RedirectResponse, HTMLResponse
from routes.api import router as api_router
import store
import os

app = FastAPI(title="URL Shortener", version="1.0.0")

@app.on_event("startup")
def startup():
    store.init_db()

# ── Static files (CSS, JS) ────────────────────────────────────────────────────
app.mount("/static", StaticFiles(directory="static"), name="static")

# ── API routes ─────────────────────────────────────────────────────────────────
app.include_router(api_router, prefix="/api")

# ── Serve frontend ─────────────────────────────────────────────────────────────
@app.get("/", response_class=FileResponse)
def index():
    return "templates/index.html"

# ── Redirect short codes ───────────────────────────────────────────────────────
@app.get("/{code}")
def redirect(code: str):
    entry = store.find(code)
    if not entry:
        return FileResponse("templates/404.html", status_code=404)
    store.increment_clicks(code)
    return RedirectResponse(url=entry["original_url"], status_code=301)
