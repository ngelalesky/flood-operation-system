from flood_ops.__main__ import main


def test_version_command():
    assert main(["version"]) == 0


def test_help_returns_zero():
    assert main(["--help"]) == 0

