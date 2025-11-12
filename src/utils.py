import pdfplumber
import pytesseract
from PIL import Image
import os

# If tesseract is not in PATH, set full path:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_page_text(pdf_path: str, page_index: int) -> str:
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF not found: {pdf_path}")
    with pdfplumber.open(pdf_path) as pdf:
        if page_index < 0 or page_index >= len(pdf.pages):
            raise IndexError("page_index out of range")
        page = pdf.pages[page_index]
        text = page.extract_text(x_tolerance=2, y_tolerance=2)
        if text and text.strip():
            return text
        # OCR fallback
        pil_im = page.to_image(resolution=300).original.convert("RGB")
        # Basic preprocessing: convert to grayscale and thresholding could be added
        text_ocr = pytesseract.image_to_string(pil_im, lang='deu+eng')
        return text_ocr
