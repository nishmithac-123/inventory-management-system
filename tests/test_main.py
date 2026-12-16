from unittest.mock import patch

from inventory.main import main


def test_main_exit():
    with patch("builtins.input", side_effect=["10"]):
        main()


def test_main_invalid_choice():
    with patch("builtins.input", side_effect=["99", "10"]):
        main()


def test_main_add_and_view_product():
    inputs = [
        "1", "1", "P101", "Book", "200", "10",
        "2",
        "10"
    ]

    with patch("builtins.input", side_effect=inputs):
        main()


def test_main_save_json(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    inputs = [
        "1", "1", "P101", "Book", "200", "10",
        "6",
        "10"
    ]

    with patch("builtins.input", side_effect=inputs):
        main()

    assert (tmp_path / "data" / "inventory.json").exists()


def test_main_save_csv(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    inputs = [
        "1", "1", "P101", "Book", "200", "10",
        "7",
        "10"
    ]

    with patch("builtins.input", side_effect=inputs):
        main()

    assert (tmp_path / "data" / "inventory.csv").exists()