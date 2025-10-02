from typing import List, Dict
import fitz  # pymupdf
from ebooklib import epub
from bs4 import BeautifulSoup  # pulled in via ebooklib deps
import os
from .utils import normalize_text

def parse_txt(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return normalize_text(f.read())

def parse_pdf(path: str) -> str:
    doc = fitz.open(path)
    texts = []
    for page in doc:
        t = page.get_text("text")
        if t:
            texts.append(t)
    return normalize_text("\n".join(texts))

def parse_epub(path: str) -> str:
    book = epub.read_epub(path)
    items = []
    for item in book.get_items():
        if item.get_type() == epub.ITEM_DOCUMENT:
            soup = BeautifulSoup(item.get_body_content(), "html.parser")
            items.append(soup.get_text(" "))
    return normalize_text("\n".join(items))

def parse_any(path: str) -> Dict:
    ext = os.path.splitext(path)[1].lower()
    if ext in [".txt", ".md"]:
        text = parse_txt(path)
    elif ext in [".pdf"]:
        text = parse_pdf(path)
    elif ext in [".epub"]:
        text = parse_epub(path)
    else:
        raise ValueError(f"Format non supporté: {ext}")
    return {"path": path, "text": text}
