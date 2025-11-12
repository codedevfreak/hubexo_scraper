import pdfplumber

p = pdfplumber.open("data/limmatwelle_22_mai.pdf")
page = p.pages[12]   # page 13 (0-index)
txt = page.extract_text(x_tolerance=2, y_tolerance=2)

print("=== FIRST 2000 CHARS OF EXTRACTED TEXT ===")
print((txt or "[NO TEXT EXTRACTED]")[:2000])

print("\n=== RAW LINES AROUND OCCURRENCES OF 'Wurenlos' or 'Würenlos' (20 lines each) ===")
lines = (txt or "").splitlines()
for i, l in enumerate(lines):
    if "Würenlos" in l or "Wurenlos" in l:
        start = max(0, i-10)
        end = min(len(lines), i+10)
        print(f"\n---- occurrence at line {i} ----")
        for j in range(start, end):
            print(f"{j:04d}: {lines[j]}")
        print("---- end ----\n")

p.close()
