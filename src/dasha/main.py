import typer

from dasha.workflows.nfcore_fetchngs.nfcore_fetchngs import app as nfcore_fetchngs_app

app = typer.Typer()
app.add_typer(nfcore_fetchngs_app, name="nfcore-fetchngs")


def main() -> None:
    """A simple CLI application."""
    typer.echo("Hello, World!")
    app()
