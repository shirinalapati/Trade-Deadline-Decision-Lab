"""Replace the data tables embedded in report.md with freshly rendered ones.

Each embedded table is identified by its exact header row; the contiguous block of table
lines that follows is swapped for the regenerated table from report_tables.py.
Usage: .venv/bin/python src/sync_report_tables.py
"""
from __future__ import annotations

from pathlib import Path

import report_tables as RT

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "report.md"


def swap(text: str, new_table: str) -> tuple[str, bool]:
    header = new_table.splitlines()[0]
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if ln.strip() == header.strip():
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            lines[i:j] = new_table.splitlines()
            return "\n".join(lines) + "\n", True
    return text, False


def main():
    text = REPORT.read_text()
    tables = {"all trades": RT.trades_table(), "historical": RT.hist_table(),
              "featured analogs": RT.analog_table(),
              "all analogs": RT.all_analogs(), "sensitivity": RT.sensitivity_table(),
              "calibration": RT.calibration_table(), "retrospective": RT.retrospective_table()}
    for name, tbl in tables.items():
        text, ok = swap(text, tbl)
        print(f"{name:14s} {'updated' if ok else 'NOT FOUND'}")
    REPORT.write_text(text)


if __name__ == "__main__":
    main()
