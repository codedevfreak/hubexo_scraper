# tests/test_parser.py
from src.parser import parse_fields_from_block, parse_text_blocks

def test_parse_fields_basic():
    block = """Bauherrschaft: Muster AG, Bahnhofstrasse 1
Bauvorhaben: Neubau Einfamilienhaus
Lage: Hauptstrasse 12, 5432 Würenlos
Zone: Wohnzone W1
Zusatzgesuch: Baubewilligung
"""
    parsed = parse_fields_from_block(block)
    assert parsed["Bauherrschaft"].startswith("Muster AG")
    assert "Neubau" in parsed["Bauvorhaben"]
    assert "Würenlos" in parsed["Lage"]

def test_parse_text_blocks_multiple():
    page = "Intro\n\nBaugesuch Gemeinde Würenlos\nBauherrschaft: A\nBauvorhaben: B\n\nSome other\n\nWürenlos Baugesuch\nBauherrschaft: X\nBauvorhaben: Y\n"
    results = parse_text_blocks(page)
    assert len(results) == 2
