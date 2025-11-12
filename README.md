# Hubexo Scraper - Limmatwelle (22 Mai)

Quick start:
1. python -m venv .venv
2. .\.venv\Scripts\activate   (PowerShell) or .\.venv\Scripts\activate.bat (cmd)
3. pip install -r requirements.txt
4. Install Tesseract OCR and ensure it is in PATH or set pytesseract.pytesseract.tesseract_cmd
5. Run:
   python src/scrape_limmatwelle.py --pdf-file data/limmatwelle_22_mai.pdf --page 12 --out output.json

Run tests & coverage:
pytest --cov=src tests/
