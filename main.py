import os
from pathlib import Path

ENTRY = "Name: Last Ferry at Low Tide\nHook: You run the last ferry across a sinking archipelago, choosing which passengers, cargo, and secrets make each crossing before the tide erases a route.\nCore loop: In 30 seconds you plot a route, load a risky manifest, dodge reefs and storms, then dock for payment, gossip, and new passengers.\nWhy replay: Tides, weather, passenger grudges, and cargo combinations reshuffle every run, so yesterday's safe route becomes tonight's moral and navigational trap."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
