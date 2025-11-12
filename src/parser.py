import re
from typing import List, Dict

def parse_fields_from_block(block_text: str) -> Dict[str, str]:
    data = {
        "Bauherrschaft": None,
        "Bauvorhaben": None,
        "Lage": None,
        "Zone": None,
        "Zusatzgesuch": None,
        "others": None
    }
    b = re.sub(r'\n{2,}', '\n', block_text).strip()
    def find(label):
        m = re.search(rf'{label}\s*[:\-]?\s*(.+?)(?=\n[A-ZÄÖÜ]|$)', b, re.IGNORECASE | re.DOTALL)
        if m:
            return re.sub(r'\s+', ' ', m.group(1)).strip()
        return None

    for label in ["Bauherrschaft", "Bauvorhaben", "Lage", "Zone", "Zusatzgesuch"]:
        data[label] = find(label)
    # If none found, try fuzzy
    if not data["Bauherrschaft"]:
        m = re.search(r'(Bauherr|Auftraggeber|Inhaber)\s*[:\-]?\s*(.+)', b, re.IGNORECASE)
        if m:
            data["Bauherrschaft"] = m.group(2).split('\n')[0].strip()
    # others: leftover
    cleaned = b
    for v in data.values():
        if v:
            cleaned = cleaned.replace(v, '')
    cleaned = re.sub(r'\b(Bauherrschaft|Bauvorhaben|Lage|Zone|Zusatzgesuch)\b\s*[:\-]?', '', cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r'\n{2,}', '\n', cleaned).strip()
    data["others"] = cleaned or None
    return data

def parse_text_blocks(page_text: str) -> List[Dict]:
    if not page_text:
        return []
    paras = [p.strip() for p in re.split(r'\n\s*\n+', page_text) if p.strip()]
    candidates = [p for p in paras if re.search(r'Würenlos|Wurenlos|Baugesuch', p, re.IGNORECASE)]
    return [parse_fields_from_block(c) for c in candidates]
