"""Write the game pitch entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Name: Last Ferry at Low Tide\n"
    "Hook: You run the last ferry across a sinking archipelago, choosing which passengers, cargo, and secrets make each crossing before the tide erases a route.\n"
    "Core loop: In 30 seconds you plot a route, load a risky manifest, dodge reefs and storms, then dock for payment, gossip, and new passengers.\n"
    "Why replay: Tides, weather, passenger grudges, and cargo combinations reshuffle every run, so yesterday's safe route becomes tonight's moral and navigational trap."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
