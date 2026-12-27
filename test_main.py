from main import ENTRY_TEXT


def test_entry_length_within_limits():
    assert 1 <= len(ENTRY_TEXT) <= 1000


def test_entry_has_title_scene_and_choices():
    lines = [line for line in ENTRY_TEXT.strip().splitlines() if line.strip()]
    assert lines[0].startswith('"The Lighthouse at Low Tide"')
    assert "A:" in ENTRY_TEXT
    assert "B:" in ENTRY_TEXT


def test_scene_length():
    lines = [line for line in ENTRY_TEXT.strip().splitlines() if line.strip()]
    assert len(lines) == 4
    assert 220 <= len(lines[1]) <= 700
