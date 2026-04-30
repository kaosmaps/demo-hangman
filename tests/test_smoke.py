"""Smoke test: package imports and CLI runs --version cleanly."""

from __future__ import annotations

import demo_hangman
from demo_hangman.cli import main


def test_package_has_version() -> None:
    assert isinstance(demo_hangman.__version__, str)
    assert demo_hangman.__version__ != ""


def test_cli_version_exits_zero(capsys) -> None:
    rc = main(["--version"])
    captured = capsys.readouterr()
    assert rc == 0
    assert "demo-hangman" in captured.out


def test_cli_no_args_exits_zero(capsys) -> None:
    rc = main([])
    captured = capsys.readouterr()
    assert rc == 0
    assert "scaffold" in captured.out.lower()
