from __future__ import annotations

from pathlib import Path

from paper_reader.database import get_connection, init_db
from paper_reader.schemas import ParsedDocument


def save_parsed_document(
    parsed: ParsedDocument,
    db_path: str | Path = "data/papers.db",
) -> int:
    init_db(db_path)
    conn = get_connection(db_path)
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO documents (source_path, title, page_count)
        VALUES (?, ?, ?)
        """,
        (parsed.source_path, parsed.title, parsed.page_count),
    )
    document_id = cur.lastrowid

    for page in parsed.pages:
        cur.execute(
            """
            INSERT INTO pages (document_id, page_num, text)
            VALUES (?, ?, ?)
            """,
            (document_id, page.page_num, page.text),
        )

    conn.commit()
    conn.close()
    return int(document_id)


def get_document_pages(
    document_id: int,
    db_path: str | Path = "data/papers.db",
) -> list[dict]:
    conn = get_connection(db_path)
    cur = conn.cursor()

    cur.execute(
        """
        SELECT page_num, text
        FROM pages
        WHERE document_id = ?
        ORDER BY page_num
        """,
        (document_id,),
    )

    rows = cur.fetchall()
    conn.close()

    return [{"page_num": row["page_num"], "text": row["text"]} for row in rows]