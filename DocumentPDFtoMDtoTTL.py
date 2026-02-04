import os
import sys
from dotenv import load_dotenv
from llama_parse import LlamaParse


def extract_text_from_pdf(pdf_path: str, output_path: str | None = None) -> str:
    # llamaparse_key = os.getenv("LLAMAPARSE_API_KEY")
    llamaparse_key = "llx-D8ZkH0sQTzDTsxVUNyIuW9CKBoZZB2Zk3Gb3GfPtCRrcnbFi"
    if not llamaparse_key:
        raise ValueError("LLAMAPARSE_API_KEY is not set.")

    documents = LlamaParse(
        api_key=llamaparse_key,
        result_type="markdown",
        skip_diagonal_text=True,
        show_progress=True,
        user_prompt=(
            "Extract the text from the document in Markdown format, "
            "make sure all titles for sections/subsections/subsubsections keep their numbering"
        ),
    ).load_data(pdf_path)

    documents = list(documents or [])

    if output_path and os.path.isdir(output_path):
        base_root = os.path.join(
            output_path, os.path.splitext(os.path.basename(pdf_path))[0]
        )
        base_ext = ".md"
        output_filename = f"{base_root}{base_ext}"
    else:
        output_filename = output_path or f"{pdf_path}.md"
        base_root, base_ext = os.path.splitext(output_filename)
        if not base_ext:
            base_ext = ".md"
            output_filename = f"{base_root}{base_ext}"

    markdown_text = "\n\n".join(doc.text for doc in documents)
    with open(output_filename, "w", encoding="utf-8") as md_file:
        md_file.write(markdown_text)
    print(f"Combined markdown written to: {output_filename}")

    for index, doc in enumerate(documents, start=1):
        part_filename = f"{base_root}.part{index:03d}{base_ext}"
        with open(part_filename, "w", encoding="utf-8") as md_file:
            md_file.write(doc.text)
    print(f"Wrote {len(documents)} part files with full API output.")
    return markdown_text


def main() -> None:
    load_dotenv()
    pdf_filename = os.getenv("INPUT_FILE") or (sys.argv[1] if len(sys.argv) > 1 else "")
    if not pdf_filename:
        raise ValueError("Provide a PDF path via INPUT_FILE or as a command-line argument.")
    extract_text_from_pdf(pdf_filename)

if __name__ == "__main__":
    main()