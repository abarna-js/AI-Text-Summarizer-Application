import re

def clean_text(text):
    text = (text or "").replace("\x00", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def count_words(text):
    return len(re.findall(r"\b[\w'-]+\b", text or ""))

def split_into_chunks(text, max_chars=10000):
    text = clean_text(text)
    if len(text) <= max_chars:
        return [text]
    chunks, current = [], ""
    for paragraph in text.splitlines():
        piece = paragraph.strip()
        if not piece:
            continue
        while len(piece) > max_chars:
            if current:
                chunks.append(current)
                current = ""
            cut = piece.rfind(" ", 0, max_chars)
            if cut < max_chars // 2:
                cut = max_chars
            chunks.append(piece[:cut].strip())
            piece = piece[cut:].strip()
        candidate = (current + "\n" + piece).strip() if current else piece
        if len(candidate) > max_chars and current:
            chunks.append(current)
            current = piece
        else:
            current = candidate
    if current:
        chunks.append(current)
    return chunks or [text]
