import os
from pathlib import Path

from desktop_organizer.arrange import grid_positions, group_icon_names, stay_order, _match_indices


def test_stay_order_shortcuts_then_folders_by_edit_date(tmp_path: Path) -> None:
    older_shortcut = tmp_path / "b.lnk"
    newer_shortcut = tmp_path / "A.lnk"
    older_folder = tmp_path / "Work"
    newer_folder = tmp_path / "archive"
    older_shortcut.write_bytes(b"b")
    newer_shortcut.write_bytes(b"a")
    older_folder.mkdir()
    newer_folder.mkdir()
    os.utime(older_shortcut, (1_700_000_000, 1_700_000_000))
    os.utime(newer_shortcut, (1_700_000_100, 1_700_000_100))
    os.utime(older_folder, (1_700_000_200, 1_700_000_200))
    os.utime(newer_folder, (1_700_000_300, 1_700_000_300))

    names = [
        path.name
        for path in stay_order(
            [older_shortcut, newer_shortcut],
            [older_folder, newer_folder],
        )
    ]
    assert names == ["A.lnk", "b.lnk", "archive", "Work"]


def test_grid_positions_fill_columns() -> None:
    points = grid_positions(5, origin=(0, 0), spacing=(75, 80), rows=3)
    assert points == [
        (0, 0),
        (0, 80),
        (0, 160),
        (75, 0),
        (75, 80),
    ]


def test_grid_positions_fill_rows() -> None:
    points = grid_positions(
        5, origin=(0, 0), spacing=(75, 80), rows=3, direction="horizontal", cols=3
    )
    assert points == [
        (0, 0),
        (75, 0),
        (150, 0),
        (0, 80),
        (75, 80),
    ]


def test_match_indices_uses_stem_for_shortcuts() -> None:
    names = ["Chrome", "Work", "Notes"]
    targets = [Path("chrome.lnk"), Path("Work")]
    assert _match_indices(names, targets) == [0, 1]


def test_group_icon_names_shortcuts_then_folders() -> None:
    names = ["回收站", "Work", "Chrome", "图片"]
    shortcuts = [Path("chrome.lnk")]
    folders = [Path("图片"), Path("Work")]
    assert group_icon_names(names, shortcuts, folders) == [2, 1, 3, 0]


def test_group_icon_names_sorts_groups_by_edit_date(tmp_path: Path) -> None:
    older_shortcut = tmp_path / "old.lnk"
    newer_shortcut = tmp_path / "new.lnk"
    older_folder = tmp_path / "OldWork"
    newer_folder = tmp_path / "NewWork"
    older_shortcut.write_bytes(b"old")
    newer_shortcut.write_bytes(b"new")
    older_folder.mkdir()
    newer_folder.mkdir()
    os.utime(older_shortcut, (1_700_000_000, 1_700_000_000))
    os.utime(newer_shortcut, (1_700_000_100, 1_700_000_100))
    os.utime(older_folder, (1_700_000_200, 1_700_000_200))
    os.utime(newer_folder, (1_700_000_300, 1_700_000_300))

    names = ["回收站", "OldWork", "old", "NewWork", "new"]
    order = group_icon_names(
        names,
        [older_shortcut, newer_shortcut],
        [older_folder, newer_folder],
    )
    assert order == [4, 2, 3, 1, 0]


def test_match_indices_uses_parsing_path() -> None:
    names = ["Google Chrome", "项目"]
    parsing = [r"C:\Users\a\Desktop\chrome.lnk", r"C:\Users\a\Desktop\项目"]
    targets = [Path(r"C:\Users\a\Desktop\chrome.lnk")]
    assert _match_indices(names, targets, parsing) == [0]
