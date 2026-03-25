from pathlib import Path

import fitz

from paper_reader.pdf_parser import parse_pdf
from paper_reader.retriever import simple_answer
from paper_reader.storage import save_parsed_document


def create_sample_pdf(pdf_path: Path) -> None:
    doc = fitz.open()

    page1 = doc.new_page()
    page1.insert_text(
        (72, 72),
        "A Small Paper Title\n\nAbstract\nThis paper studies transformers in document AI.",
    )

    page2 = doc.new_page()
    page2.insert_text(
        (72, 72),
        "1 Introduction\nThe main contribution is a simple parser and retriever.",
    )

    doc.save(pdf_path)
    doc.close()


def test_save_and_retrieve_answer(tmp_path: Path) -> None:
    pdf_path = tmp_path / "sample.pdf"
    db_path = tmp_path / "papers.db"

    create_sample_pdf(pdf_path)
    parsed = parse_pdf(pdf_path)
    document_id = save_parsed_document(parsed, db_path=db_path)

    result = simple_answer(
        document_id=document_id,
        question="main contribution",
        db_path=db_path,
    )

    assert result["question"] == "main contribution"
    assert "第" in result["answer"] or "page" in result["answer"].lower()
    assert len(result["evidence"]) == 1
    assert "main contribution" in result["evidence"][0]["snippet"].lower()