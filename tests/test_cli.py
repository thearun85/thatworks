"""Tests for the CLI entry point."""

from typer.testing import CliRunner

from thatworks.cli import app

runner = CliRunner()


def test_version_flag_prints_version() -> None:
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert "thatworks" in result.stdout


def test_no_args_shows_help() -> None:
    result = runner.invoke(app, [])
    # no_args_is_help=True makes Typer exit with code 2 and print help
    assert result.exit_code == 2
    assert "Declarative backend platform" in result.stdout


def test_whoami_when_logged_out_exits_with_error() -> None:
    result = runner.invoke(app, ["whoami"])
    assert result.exit_code == 1
    assert "Not logged in" in result.stderr
