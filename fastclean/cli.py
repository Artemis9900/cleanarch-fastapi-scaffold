"""Command-line interface for fastclean."""
from __future__ import annotations

from pathlib import Path

import click

from .core import build_skeleton, slugify_package_name


@click.group()
def main() -> None:
    """fastclean: scaffold a Clean Architecture FastAPI project skeleton."""


@main.command("create")
@click.argument("output_dir", type=click.Path(file_okay=False, path_type=Path))
@click.option("--name", "project_name", default=None, help="Project / Python package name")
def create_command(output_dir: Path, project_name: str | None) -> None:
    """Generate a project skeleton under OUTPUT_DIR."""
    raw_name = project_name or output_dir.name
    package = slugify_package_name(raw_name)
    files = build_skeleton(output_dir, package)
    click.echo(f"Generated {len(files)} files in {output_dir} (package: {package})")


if __name__ == "__main__":  # pragma: no cover
    main()
