import sys

import pytest

from lesscpy import __version__
from lesscpy.scripts.compiler import run


@pytest.mark.parametrize("flag", ["-v", "--version"])
def test_version_flag(flag, monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["lesscpy", flag])

    with pytest.raises(SystemExit) as exc:
        run()

    assert exc.value.code == 0
    captured = capsys.readouterr()
    assert captured.out == f"Lesscpy compiler {__version__}\n"
    assert captured.err == ""
