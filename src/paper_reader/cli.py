import argparse
from pathlib import Path

from paper_reader.pdf_parser import parse_pdf
from paper_reader.storage import save_parsed_document


def main() -> None:

    # 命令行参数设置的完整数据流示意图
    """
    创建解析器
        ↓
    ArgumentParser 对象
        │
        ├─ add_argument("pdf", ...)
        │     └─> 注册 Action 到 _actions 列表
        ├─ add_argument("--outdir", ...)
        │     └─> 注册 Action 到 _actions 列表
        └─ add_argument("--db", ...)
              └─> 注册 Action 到 _actions 列表
        ↓
    调用 parse_args()
        │
        ├─ 读取 sys.argv[1:] → ['paper.pdf', '--outdir', 'my_output']
        ├─ 根据 _actions 的规则进行解析和验证
        ├─ 应用默认值（如果没提供）
        └─ 类型转换（如果指定了 type）
        ↓
    返回 Namespace 对象
        ↓
    args = Namespace(pdf='paper.pdf', outdir='my_output', db='data/papers.db')
    """
    parser = argparse.ArgumentParser(
        description="Parse a PDF paper into JSON, Markdown, and SQLite."
    )
    parser.add_argument("pdf", help="Path to input PDF")
    parser.add_argument(
        "--outdir",
        default="outputs",
        help="Directory to save parsed outputs",
    )
    parser.add_argument(
        "--db",
        default="data/papers.db",
        help="Path to SQLite database",
    )
    args = parser.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    parsed = parse_pdf(args.pdf)

    json_path = outdir / "document.json"
    md_path = outdir / "document.md"

    json_path.write_text(parsed.model_dump_json(indent=2), encoding="utf-8")
    md_path.write_text(parsed.to_markdown(), encoding="utf-8")

    document_id = save_parsed_document(parsed, db_path=args.db)

    print(f"Saved JSON to: {json_path}")
    print(f"Saved Markdown to: {md_path}")
    print(f"Saved document to SQLite with document_id={document_id}")
