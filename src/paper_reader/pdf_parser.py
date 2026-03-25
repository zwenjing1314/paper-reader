from pathlib import Path

import fitz  # PyMuPDF

from paper_reader.schemas import PageContent, ParsedDocument


def normalize_text(text: str) -> str:
    lines = [line.strip() for line in text.splitlines()]
    cleaned: list[str] = []
    previous_blank = False

    for line in lines:  # 连续的多个空行被压缩成一个空行
        if not line:
            if not previous_blank:
                cleaned.append("")
            previous_blank = True
        else:
            cleaned.append(line)
            previous_blank = False

    return "\n".join(cleaned).strip()


def infer_title(pages: list[PageContent]) -> str | None:
    if not pages:
        return None

    first_page_text = pages[0].text.strip()
    if not first_page_text:
        return None

    for line in first_page_text.splitlines():
        line = line.strip()
        if line and len(line) > 5:
            return line

    return None


def parse_pdf(pdf_path: str | Path) -> ParsedDocument:  # 解析 pdf 文件返回 ParsedDocument 对象
    pdf_path = Path(pdf_path)
    doc = fitz.open(pdf_path)

    pages: list[PageContent] = []
    for page_index, page in enumerate(doc, start=1):
        text = page.get_text("text")
        text = normalize_text(text)
        pages.append(PageContent(page_num=page_index, text=text))  # 创建所有 pdf 页面的PageContent

    parsed = ParsedDocument(  # 是对整个 pdf 文档的封装
        source_path=str(pdf_path),
        title=infer_title(pages),
        page_count=len(pages),
        pages=pages,
    )

    doc.close()
    return parsed