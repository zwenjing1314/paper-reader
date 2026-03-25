from pathlib import Path

import fitz

from paper_reader.pdf_parser import parse_pdf


def create_sample_pdf(pdf_path: Path) -> None:
    doc = fitz.open()

    page1 = doc.new_page()
    page1.insert_text(
        (72, 72),
        "A Small Paper Title\n\nAbstract\nThis is a short abstract for testing.",
    )

    page2 = doc.new_page()
    page2.insert_text(
        (72, 72),
        "1 Introduction\nThis is the introduction section.",
    )

    doc.save(pdf_path)
    doc.close()


def test_parse_pdf_extracts_pages(tmp_path: Path) -> None:
    pdf_path = tmp_path / "sample.pdf"
    create_sample_pdf(pdf_path)

    parsed = parse_pdf(pdf_path)

    assert parsed.page_count == 2
    assert parsed.title == "A Small Paper Title"
    assert len(parsed.pages) == 2
    assert "Abstract" in parsed.pages[0].text
    assert "Introduction" in parsed.pages[1].text


def test_to_markdown_contains_title_and_pages(tmp_path: Path) -> None:
    pdf_path = tmp_path / "sample.pdf"
    create_sample_pdf(pdf_path)

    parsed = parse_pdf(pdf_path)
    markdown = parsed.to_markdown()

    assert markdown.startswith("# A Small Paper Title")
    assert "## Page 1" in markdown
    assert "## Page 2" in markdown
    assert "This is a short abstract" in markdown