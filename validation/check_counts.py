"""Supplemental CSV validation, prepared for the portfolio after the original project."""
import csv
import math
from pathlib import Path

WINDOWS = {"J/psi": (2.9, 3.3), "Upsilon": (8.5, 11), "Z": (80, 100)}
DATA = Path(__file__).resolve().parents[1] / "data"
for channel in ("dielectron", "dimuon"):
    counts = dict.fromkeys(WINDOWS, 0)
    raw = valid = opposite = 0
    with (DATA / f"{channel}(1).csv").open(newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            raw += 1
            try:
                mass = float(row["M"])
            except (ValueError, TypeError):
                continue
            if not math.isfinite(mass):
                continue
            valid += 1
            opposite += int(int(row["Q1"]) * int(row["Q2"]) < 0)
            for name, (lo, hi) in WINDOWS.items():
                counts[name] += int(lo <= mass <= hi)
    print(f"{channel}: raw={raw:,}, valid={valid:,}, opposite charge={opposite:,}")
    for name, count in counts.items():
        print(f"  {name}: {count:,} ({100 * count / valid:.2f}%)")
