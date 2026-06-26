# snip. — URL Shortener

A fast, minimal URL shortener built with **FastAPI** (Python) and **vanilla HTML/JS**.  
Paste a long URL → get a short, shareable link → server redirects visitors automatically.

## Features

- Shorten any HTTP/HTTPS URL to a 7-character alphanumeric code
- 301 redirect when a short link is visited
- Click tracking per link
- Session history in the browser
- `/api/stats` endpoint returns raw JSON of all links
- Clean dark UI, fully responsive

---

## Folder structure

```
url-shortener/
├── main.py              # FastAPI app, mounts routes and static files
├── store.py             # In-memory URL store (swap for a DB in production)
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

## Local setup

### 1. Clone and enter the project
```bash
git clone https://github.com/YOUR_USERNAME/url-shortener.git
cd url-shortener
```

### 2. Create and activate a virtual environment
```bash
python -m venv .venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Create your `.env` file
```bash
cp .env.example .env
# Edit .env if needed — default BASE_URL is http://localhost:8000
```

### 5. Run the dev server
```bash
uvicorn main:app --reload
```

Open [http://localhost:8000](http://localhost:8000)

---

## API reference

| Method | Endpoint | Body / Params | Response |
|--------|----------|---------------|----------|
| `POST` | `/api/shorten` | `{ "url": "https://..." }` | `{ short_url, code, original_url }` |
| `GET`  | `/api/stats` | — | `{ count, urls: [...] }` |
| `GET`  | `/:code` | — | 301 redirect → original URL |

Interactive docs available at [http://localhost:8000/docs](http://localhost:8000/docs) (Swagger UI, built into FastAPI).

---

## Tech stack

- [FastAPI](https://fastapi.tiangolo.com/) — Python web framework
- [Uvicorn](https://www.uvicorn.org/) — ASGI server
- [nanoid](https://github.com/puyuan/py-nanoid) — short unique ID generation
- Vanilla HTML, CSS, JavaScript
