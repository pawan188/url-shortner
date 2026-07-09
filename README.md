# snip. — URL Shortener

A fast, minimal URL shortener built with **FastAPI** and **vanilla HTML/JS**, backed by a **SQLite** database.

Paste a long URL → get a 7-character short link → server persists it and redirects visitors automatically.

---

## Features

- Shorten any HTTP/HTTPS URL to a collision-safe 7-char nanoid code
- HTTP 301 redirect when a short link is visited
- Per-link click tracking
- SQLite database — links survive server restarts
- `/api/stats` endpoint returns a raw JSON feed of all links + click counts
- Auto-generated interactive API docs via Swagger UI (`/docs`)
- Session history in the browser
- Custom 404 page for unknown short codes
- Clean dark UI, fully responsive

---

## Folder structure

```
url-shortener/
├── main.py              # FastAPI app — serves frontend, handles redirects, starts DB
├── store.py             # SQLite store — save, find, click tracking, list all
├── requirements.txt
├── .env.example
├── .gitignore
├── routes/
│   ├── __init__.py
│   └── api.py           # POST /api/shorten  |  GET /api/stats
├── static/
│   ├── style.css
│   └── app.js
└── templates/
    ├── index.html
    └── 404.html
```

---

## Local setup (Windows)

**1. Clone the repo**
```bash
git clone https://github.com/YOUR_USERNAME/url-shortener.git
cd url-shortener
```

**2. Create and activate a virtual environment**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Create your `.env` file**
```bash
copy .env.example .env
```

**5. Run the development server**
```bash
uvicorn main:app --reload
```

Open [http://localhost:8000](http://localhost:8000) in your browser.

On first run, FastAPI automatically creates `urls.db` in the project folder. Shorten a link, restart the server, and the link will still work — that confirms the database is persisting correctly.

---

## API reference

| Method | Endpoint | Body | Response |
|--------|----------|------|----------|
| `POST` | `/api/shorten` | `{ "url": "https://..." }` | `{ short_url, code, original_url }` |
| `GET` | `/api/stats` | — | `{ count, urls: [...] }` |
| `GET` | `/:code` | — | 301 redirect → original URL |

Interactive Swagger docs: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## Tech stack

| Layer | Technology |
|-------|------------|
| Backend | [FastAPI](https://fastapi.tiangolo.com/) |
| Server | [Uvicorn](https://www.uvicorn.org/) (ASGI) |
| Database | SQLite via Python's built-in `sqlite3` |
| ID generation | [nanoid](https://github.com/puyuan/py-nanoid) |
| Frontend | Vanilla HTML, CSS, JavaScript |