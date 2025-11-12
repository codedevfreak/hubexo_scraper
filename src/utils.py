# src/utils.py
import os
import requests
from tqdm import tqdm
import pdfplumber
from PIL import Image
import pytesseract

# If tesseract is not in PATH, set the path explicitly here:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def download_file(url: str, dest: str, chunk_size: int = 8192):
    """Download a file by streaming (with progress)."""
    r = requests.get(url, stream=True, timeout=30)
    r.raise_for_status()
    total = int(r.headers.get("content-length", 0))
    with open(dest, "wb") as f, tqdm(total=total, unit="B", unit_scale=True, desc=os.path.basename(dest)) as pbar:
        for chunk in r.iter_content(chunk_size=chunk_size):
            if chunk:
                f.write(chunk)
                pbar.update(len(chunk))

def extract_page_text(pdf_path: str, page_index: int, ocr_lang: str = "deu+eng") -> str:
    """
    Extract text from a PDF page. If extract_text() fails (image-based), use OCR via pytesseract.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")
    with pdfplumber.open(pdf_path) as pdf:
        if page_index < 0 or page_index >= len(pdf.pages):
            raise IndexError("page_index out of range")
        page = pdf.pages[page_index]
        text = page.extract_text(x_tolerance=2, y_tolerance=2)
        if text and text.strip():
            return text
        # Fallback OCR
        pil_im = page.to_image(resolution=300).original.convert("RGB")
        # Optional preprocessing: convert to grayscale, thresholding etc.
        gray = pil_im.convert("L")
        # Simple binary threshold may help:
        # bw = gray.point(lambda p: 255 if p > 200 else 0)
        # Use gray or bw depending on results
        text_ocr = pytesseract.image_to_string(gray, lang=ocr_lang)
        return text_ocr
