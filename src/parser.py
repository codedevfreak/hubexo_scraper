# src/parser.py
import re
from typing import List, Dict

def find_candidate_blocks(page_text: str) -> List[str]:
    """
    Split page text into paragraphs and return those that appear to be 'Baugesuch' entries for Würenlos.
    """
    if not page_text:
        return []
    txt = re.sub(r'\r\n|\r', '\n', page_text)
    # split into paragraphs by blank lines
    paras = [p.strip() for p in re.split(r'\n\s*\n+', txt) if p.strip()]
    candidates = []
    for p in paras:
        if re.search(r'\b(Würenlos|Wurenlos|Wurenlos|Baugesuch)\b', p, re.IGNORECASE):
            candidates.append(p)
    # fallback: if none found, try sliding window lines containing Würenlos
    if not candidates:
        lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
        for i, ln in enumerate(lines):
            if re.search(r'Würenlos|Wurenlos|Baugesuch', ln, re.IGNORECASE):
                start = max(0, i-2)
                end = min(len(lines), i+4)
                candidates.append("\n".join(lines[start:end]))
    return candidates

def parse_fields_from_block(block_text: str) -> Dict[str, str]:
    """
    Extract requested fields from a block of text using heuristics and regex.
    """
    fields = {
        "Bauherrschaft": None,
        "Bauvorhaben": None,
        "Lage": None,
        "Zone": None,
        "Zusatzgesuch": None,
        "others": None
    }
    b = re.sub(r'\n{2,}', '\n', block_text).strip()

    def find_label(label):
        # try "Label: value" or "Label\nvalue" patterns
        m = re.search(rf'{label}\s*[:\-]?\s*(.+?)(?=\n[A-ZÄÖÜ]|$)', b, re.IGNORECASE | re.DOTALL)
        if m:
            return re.sub(r'\s+', ' ', m.group(1)).strip()
        m2 = re.search(rf'{label}\s*\n\s*(.+?)(?=\n[A-ZÄÖÜ]|$)', b, re.IGNORECASE | re.DOTALL)
        if m2:
            return re.sub(r'\s+', ' ', m2.group(1)).strip()
        return None

    for label in ["Bauherrschaft", "Bauvorhaben", "Lage", "Zone", "Zusatzgesuch"]:
        fields[label] = find_label(label)

    # fallback for Bauherrschaft synonyms
    if not fields["Bauherrschaft"]:
        m = re.search(r'(Bauherr|Auftraggeber|Inhaber)\s*[:\-]?\s*(.+)', b, re.IGNORECASE)
        if m:
            fields["Bauherrschaft"] = m.group(2).split('\n')[0].strip()

    # 'others' is leftover paragraph content not matched above (approximation)
    leftover = b
    for v in fields.values():
        if v:
            leftover = leftover.replace(v, '')
    leftover = re.sub(r'\b(Bauherrschaft|Bauvorhaben|Lage|Zone|Zusatzgesuch)\b\s*[:\-]?', '', leftover, flags=re.IGNORECASE)
    leftover = re.sub(r'\n{2,}', '\n', leftover).strip()
    fields["others"] = leftover if leftover else None
    return fields

def parse_text_blocks(page_text: str):
    blocks = find_candidate_blocks(page_text)
    return [parse_fields_from_block(b) for b in blocks]
