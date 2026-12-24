from pathlib import Path

from desktop_organizer.settings import (
    LAYOUT_HORIZONTAL,
    LAYOUT_VERTICAL,
    load_layout,
    save_layout,
)


def test_load_layout_defaults_to_vertical(tmp_path: Path) -> None:
    assert load_layout(tmp_path / "missing.json") == LAYOUT_VERTICAL


def test_save_and_load_horizontal_layout(tmp_path: Path) -> None:
    path = tmp_path / "settings.json"
    save_layout(LAYOUT_HORIZONTAL, path)
    assert load_layout(path) == LAYOUT_HORIZONTAL
    save_layout(LAYOUT_VERTICAL, path)
    assert load_layout(path) == LAYOUT_VERTICAL
