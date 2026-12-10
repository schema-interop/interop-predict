"""Typer command-line application for interop-predict.

The CLI adapter translates command-line input into calls to reusable project
services. Command modules stay small so they are easy to test separately from
terminal formatting.
"""

import typer

from interop_predict.adapters.cli.commands import process

# The Typer app is the command registry. Add new commands by importing their
# modules and registering them below.
app = typer.Typer(help="Predicting interoperability across bioinformatics databases and workflows")


@app.callback()
def root() -> None:
    """Run the application's subcommands."""


app.command(name="process")(process.command)


def main() -> None:
    """Run the command-line application."""
    app()
