import pytest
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
    page = "Intro text\n\nBaugesuch Gemeinde Würenlos\nBauherrschaft: A\nBauvorhaben: B\n\nSome other\n\nWürenlos Baugesuch\nBauherrschaft: X\nBauvorhaben: Y"
    results = parse_text_blocks(page)
    assert len(results) == 2

# Example mocking of utils.extract_page_text (integration style)
def test_integration_with_mock(monkeypatch):
    fake_text = "Baugesuch\nBauherrschaft: M\nBauvorhaben: V\nLage: Z"
    class Dummy:
        pass
    # monkeypatch the function that reads pdf
    import src.utils as u
    monkeypatch.setattr(u, "extract_page_text", lambda pdf, page: fake_text)
    from src.scrape_limmatwelle import main as entrypoint
    # We will not call entrypoint directly (it reads argparse). Instead call parser.parse_text_blocks
    from src.parser import parse_text_blocks
    res = parse_text_blocks(u.extract_page_text("x", 0))
    assert res and res[0]["Bauherrschaft"] == "M"
