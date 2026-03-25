from __future__ import annotations

import re
from pathlib import Path

from paper_reader.storage import get_document_pages


def tokenize(text: str) -> list[str]:
    return re.findall(r"\w+", text.lower())


def keyword_search(
    document_id: int,
    question: str,
    db_path: str | Path = "data/papers.db",
    top_k: int = 3,
) -> list[dict]:
    pages = get_document_pages(document_id, db_path=db_path)
    question_tokens = tokenize(question)

    scored_pages: list[dict] = []
    for page in pages:
        page_text = page["text"].lower()
        score = sum(page_text.count(token) for token in question_tokens if token)
        scored_pages.append(
            {
                "page_num": page["page_num"],
                "text": page["text"],
                "score": score,
            }
        )

    scored_pages.sort(key=lambda x: x["score"], reverse=True)
    return scored_pages[:top_k]


def simple_answer(
    document_id: int,
    question: str,
    db_path: str | Path = "data/papers.db",
) -> dict:
    results = keyword_search(document_id, question, db_path=db_path, top_k=1)

    if not results or results[0]["score"] == 0:
        return {
            "question": question,
            "answer": "没有找到明显相关的内容，请换一种问法。",
            "evidence": [],
        }

    best = results[0]
    snippet = best["text"][:500].strip()

    return {
        "question": question,
        "answer": f"我在第 {best['page_num']} 页找到了最相关内容。",
        "evidence": [
            {
                "page_num": best["page_num"],
                "snippet": snippet,
            }
        ],
    }