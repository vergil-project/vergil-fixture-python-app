"""``release VERSION...``: print the release segment of each version."""

from __future__ import annotations

from typing import TYPE_CHECKING

from packaging.version import InvalidVersion, Version
from rich.text import Text

from vergil_fixture_python_app.command import Command, CommandError

if TYPE_CHECKING:
    import argparse

    from rich.console import Console


def _configure(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("versions", nargs="+", metavar="version", help="a version to read")


def _run(args: argparse.Namespace, console: Console) -> int:
    texts: list[str] = args.versions
    # Parse every version before printing any, so a bad one prints nothing.
    releases: list[str] = []
    for text in texts:
        try:
            releases.append(".".join(map(str, Version(text).release)))
        except InvalidVersion as exc:
            raise CommandError(f"not a valid version: {text!r}") from exc
    for release in releases:
        console.print(Text(release))
    return 0


COMMAND = Command(
    name="release",
    help="Print the release segment (the dotted release numbers) of each version.",
    configure=_configure,
    run=_run,
)
