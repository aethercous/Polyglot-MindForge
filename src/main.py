from __future__ import annotations
import json
from pathlib import Path
import typer
from rich import print
from .forge import forge_text

app = typer.Typer()

@app.command()
def forge(
    text: str = typer.Argument(None),
    file: Path | None = typer.Option(None),
    to: list[str] = typer.Option(..., "--to", help="Target language codes"),
    tone: str = typer.Option("neutral"),
    out: Path | None = typer.Option(None),
):
    if file:
        text = file.read_text()
    if not text:
        raise typer.BadParameter("Provide text argument or --file")
    result = forge_text(text, to, tone=tone)
    payload = json.dumps(result, indent=2, ensure_ascii=False)
    if out:
        out.write_text(payload)
        print(f"[green]Wrote[/green] {out}")
    else:
        print(payload)

if __name__ == "__main__":
    app()
