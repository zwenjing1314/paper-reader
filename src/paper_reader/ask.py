import argparse
import json

from paper_reader.retriever import simple_answer


def main() -> None:
    parser = argparse.ArgumentParser(description="Ask a question about a parsed paper.")
    parser.add_argument("document_id", type=int, help="Document ID in SQLite")
    parser.add_argument("question", help="Question to ask")
    parser.add_argument(
        "--db",
        default="data/papers.db",
        help="Path to SQLite database",
    )
    args = parser.parse_args()

    result = simple_answer(
        document_id=args.document_id,
        question=args.question,
        db_path=args.db,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()