import re
from typing import List

def normalize_text(s: str) -> str:
    s = s.replace("\u00A0", " ")
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\s*\n\s*", "\n", s)
    s = s.strip()
    return s

def chunk_text(text: str, max_chars: int = 1000, overlap: int = 120) -> List[str]:
    # simple paragraph-aware splitter
    paras = [p.strip() for p in re.split(r"(?:\n\s*\n)+", text) if p.strip()]
    chunks: List[str] = []
    buf = ""
    for p in paras:
        if not buf:
            buf = p
        elif len(buf) + 1 + len(p) <= max_chars:
            buf = f"{buf}\n{p}"
        else:
            # flush buf, then start sliding
            while len(buf) > max_chars:
                cut = buf.rfind(" ", 0, max_chars)
                if cut == -1:
                    cut = max_chars
                chunks.append(buf[:cut].strip())
                buf = buf[max(0, cut-overlap):].strip()
            if buf:
                chunks.append(buf.strip())
            buf = p
    if buf:
        while len(buf) > max_chars:
            cut = buf.rfind(" ", 0, max_chars)
            if cut == -1:
                cut = max_chars
            chunks.append(buf[:cut].strip())
            buf = buf[max(0, cut-overlap):].strip()
        if buf:
            chunks.append(buf.strip())
    return chunks
