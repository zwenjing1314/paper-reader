from pydantic import BaseModel, Field


class PageContent(BaseModel):
    page_num: int
    text: str


class ParsedDocument(BaseModel):
    source_path: str
    title: str | None = None
    page_count: int
    pages: list[PageContent] = Field(default_factory=list)

    def to_markdown(self) -> str:
        title = self.title or "Untitled Document"
        lines: list[str] = [f"# {title}", ""]

        for page in self.pages:
            if page.text.strip():
                lines.append(f"## Page {page.page_num}")
                lines.append("")
                lines.append(page.text.strip())
                lines.append("")

        return "\n".join(lines).strip() + "\n"
