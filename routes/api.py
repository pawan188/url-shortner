import code

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, HttpUrl
from nanoid import generate
import store
import os

router = APIRouter()


class ShortenRequest(BaseModel):
    url: HttpUrl


@router.post("/shorten", status_code=201)
def shorten_url(body: ShortenRequest, request: Request):
    original_url = str(body.url)
    code = generate(size=7)
    while store.find(code):          # if code already exists, try again
        code = generate(size=7)
    store.save(code, original_url)

    base_url = os.getenv("BASE_URL", str(request.base_url).rstrip("/"))
    short_url = f"{base_url}/{code}"

    return {"short_url": short_url, "code": code, "original_url": original_url}


@router.get("/stats")
def get_stats(request: Request):
    base_url = os.getenv("BASE_URL", str(request.base_url).rstrip("/"))
    entries = store.all_entries()
    urls = [
        {**entry, "short_url": f"{base_url}/{entry['code']}"}
        for entry in entries
    ]
    return {"count": len(urls), "urls": urls}
