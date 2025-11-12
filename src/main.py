# src/main.py
import argparse
import json
import os, sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.utils import download_file, extract_page_text
from src.parser import parse_text_blocks

def main():
    ap = argparse.ArgumentParser(description="Scrape Limmatwelle page and extract Baugesuch for Würenlos")
    ap.add_argument("--pdf-url", help="Direct PDF url (optional). If omitted, use --pdf-file.")
    ap.add_argument("--pdf-file", default="data/limmatwelle_22_mai.pdf", help="Local PDF path")
    ap.add_argument("--page", type=int, default=12, help="0-indexed page number (page 13 => 12)")
    ap.add_argument("--out", default="output.json", help="Output JSON file")
    args = ap.parse_args()

    pdf_path = args.pdf_file
    if args.pdf_url:
        os.makedirs(os.path.dirname(pdf_path) or ".", exist_ok=True)
        print("Downloading PDF...")
        download_file(args.pdf_url, pdf_path)

    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found at {pdf_path}. Provide --pdf-url or place file in data/")

    print(f"Extracting text from page {args.page + 1} ...")
    text = extract_page_text(pdf_path, args.page)
    blocks = parse_text_blocks(text)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(blocks, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(blocks)} entries to {args.out}")

if __name__ == "__main__":
    main()
