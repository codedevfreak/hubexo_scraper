#!/usr/bin/env python3
import argparse
import json
from src.utils import extract_page_text
from src.parser import parse_text_blocks

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf-file", default="data/limmatwelle_22_mai.pdf")
    ap.add_argument("--page", type=int, default=12)
    ap.add_argument("--out", default="output.json")
    args = ap.parse_args()

    text = extract_page_text(args.pdf_file, args.page)
    blocks = parse_text_blocks(text)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(blocks, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(blocks)} blocks to {args.out}")

if __name__ == "__main__":
    main()
