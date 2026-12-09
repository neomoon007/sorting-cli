from pathlib import Path

from sorting_cli.cli import parse_input
from sorting_cli.services import get_items, get_matches, rename_batch


def test_get_items(tmp_path, monkeypatch):
    (tmp_path / "ndy_tasks.txt").touch()
    (tmp_path / "other.txt").touch()
    (tmp_path / "ndy_folder").mkdir()
    (tmp_path / "ndy_folder" / "profile_ndy.txt").touch()

    monkeypatch.chdir(tmp_path)

    items = get_items(directory=False, recursive=False)
    assert set(items) == {Path("ndy_tasks.txt"), Path("other.txt")}

    items = get_items(directory=True, recursive=True)
    assert set(items) == {
        Path("ndy_tasks.txt"),
        Path("other.txt"),
        Path("ndy_folder"),
        Path("ndy_folder/profile_ndy.txt"),
    }
    assert items.index(Path("ndy_folder/profile_ndy.txt")) < items.index(
        Path("ndy_folder")
    )


def test_get_matches():
    items: list[Path] = [
        Path("ndy_tasks.txt"),
        Path("profile_ndy.txt"),
        Path("ndy_folder/notes.txt"),
        Path("other.txt"),
        Path("ndy_and_ndy.txt"),
    ]

    matches = get_matches(items=items, old="ndy")

    assert matches == [
        {"path": Path("ndy_tasks.txt"), "index": 0},
        {"path": Path("profile_ndy.txt"), "index": 8},
        {"path": Path("ndy_and_ndy.txt"), "index": 0},
    ]


def test_rename_batch(tmp_path, monkeypatch):
    (tmp_path / "ndy_tasks.txt").touch()
    (tmp_path / "profile_ndy.txt").touch()
    (tmp_path / "other.txt").touch()
    (tmp_path / "tasky_01.txt").touch()

    monkeypatch.chdir(tmp_path)

    items = get_items(directory=False, recursive=False)
    matches = get_matches(items=items, old="ndy")
    rename_batch(items=matches, old="ndy", new="don")

    assert Path("don_tasks.txt").exists()
    assert Path("profile_don.txt").exists()
    assert Path("other.txt").exists()
    assert not Path("ndy_tasks.txt").exists()
    assert not Path("profile_ndy.txt").exists()

    items = get_items(directory=False, recursive=False)
    matches = get_matches(items=items, old="tasky_")
    rename_batch(items=matches, old="tasky_", new="")

    assert Path("01.txt").exists()
    assert not Path("tasky_01.txt").exists()


def test_parse_input(monkeypatch):
    monkeypatch.setattr("sys.argv", ["sorting-cli", "ndy", "don"])
    args = parse_input()

    assert args.old == "ndy"
    assert args.new == "don"
    assert args.directory is False
    assert args.recursive is False
