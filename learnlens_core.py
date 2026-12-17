"""Pure helper functions for LearnLens AI; kept separate for automated tests."""
import re
from collections import Counter
from typing import Dict, List

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "for",
    "from", "how", "i", "in", "is", "it", "of", "on", "or", "that", "the",
    "this", "to", "was", "what", "when", "where", "which", "who", "why",
    "with", "would", "you", "your", "explain", "describe", "tell", "about",
}


def split_pages(pages: List[Dict], size: int = 1100, overlap: int = 160):
    """Split page text into overlapping passages while preserving page numbers."""
    if size <= 0 or overlap < 0 or overlap >= size:
        raise ValueError("size must be positive and overlap must be between 0 and size")
    chunks = []
    for item in pages:
        text = re.sub(r"\\s+", " ", str(item.get("text", ""))).strip()
        start = 0
        while start < len(text):
            part = text[start:start + size].strip()
            if part:
                chunks.append({"page": int(item["page"]), "text": part})
            if start + size >= len(text):
                break
            start += size - overlap
    return chunks


def retrieve(question: str, chunks: List[Dict], limit: int = 5):
    """Rank passages using normalized term overlap and return best matches."""
    if limit <= 0 or not question.strip():
        return []
    terms = [
        token.lower() for token in re.findall(r"[A-Za-z0-9_+-]{2,}", question)
        if token.lower() not in STOP_WORDS
    ]
    if not terms:
        return []
    query_counts = Counter(terms)
    scored = []
    for index, chunk in enumerate(chunks):
        body = str(chunk.get("text", "")).lower()
        body_counts = Counter(re.findall(r"[a-zA-Z0-9_+-]{2,}", body))
        overlap = sum(min(count, body_counts[term]) for term, count in query_counts.items())
        if overlap:
            coverage = sum(1 for term in query_counts if body_counts[term])
            score = (coverage, overlap / max(1, len(body_counts)), overlap)
            scored.append((score, -index, chunk))
    scored.sort(key=lambda row: (row[0], row[1]), reverse=True)
    return [row[2] for row in scored[:limit]]


def select_quiz_context(chunks: List[Dict], max_chunks: int = 12):
    """Choose passages spread across the document instead of only its opening pages."""
    if max_chunks <= 0:
        return []
    if len(chunks) <= max_chunks:
        return chunks
    indexes = [round(i * (len(chunks) - 1) / (max_chunks - 1)) for i in range(max_chunks)] if max_chunks > 1 else [0]
    return [chunks[i] for i in indexes]


def document_stats(pages: List[Dict], chunks: List[Dict]):
    """Return transparent, count-based metadata for the currently loaded document."""
    text_pages = [page for page in pages if str(page.get("text", "")).strip()]
    words = sum(len(re.findall(r"\\b\\w+\\b", str(page.get("text", "")))) for page in text_pages)
    return {
        "text_pages": len(text_pages),
        "passages": len(chunks),
        "words": words,
    }
