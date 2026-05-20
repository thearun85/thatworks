"""Command-line interface for thatworks."""

from importlib.metadata import version as get_version
from typing import Annotated

import typer

from thatworks.auth import get_current_token

app = typer.Typer(
    name="works",
    help="Declarative backend platform - define apps in YAML, deploy as containers.",
    no_args_is_help=True,
)


def _version_callback(value: bool) -> None:
    """Print the version and exit when --version is passed."""
    if value:
        typer.echo(f"thatworks {get_version('thatworks')}")
        raise typer.Exit()


@app.callback()
def main(
    version: Annotated[
        bool,
        typer.Option(
            "--version",
            "-V",
            help="Show the version and exit.",
            callback=_version_callback,
            is_eager=True,
        ),
    ] = False,
) -> None:
    """Root command — runs before any subcommand."""


@app.command()
def whoami() -> None:
    """Show the currently authenticated user."""
    token = get_current_token()
    if token is None:
        typer.echo("Not logged in. Run `works login` to authenticate.", err=True)
        raise typer.Exit(code=1)
    typer.echo("Logged in")
