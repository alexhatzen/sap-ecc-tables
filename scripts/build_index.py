#!/usr/bin/env python3
"""Regenerate INDEX.md from the frontmatter of files under tables/. No network access."""
import sys
from pathlib import Path

import yaml

TABLES_DIR = Path("tables")
INDEX_PATH = Path("INDEX.md")


def read_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError(f"{path}: missing YAML frontmatter")
    return yaml.safe_load(parts[1])


def main():
    entries = []
    for path in sorted(TABLES_DIR.glob("*/*.md")):
        try:
            fm = read_frontmatter(path)
        except Exception as e:
            print(f"[WARN] skipping {path}: {e}", file=sys.stderr)
            continue
        entries.append(
            {
                "module": fm.get("module", "UNKNOWN"),
                "table_name": fm.get("table_name", path.stem),
                "short_description": fm.get("short_description", ""),
                "path": path.as_posix(),
            }
        )

    entries.sort(key=lambda e: (e["module"], e["table_name"]))

    modules = {}
    for e in entries:
        modules.setdefault(e["module"], []).append(e)

    lines = ["# SAP ECC/S4HANA Table Index", ""]
    lines.append(f"Curated library of {len(entries)} tables across {len(modules)} modules.")
    lines.append("")
    for module in sorted(modules):
        rows = modules[module]
        lines.append(f"## {module} ({len(rows)})")
        lines.append("")
        for e in rows:
            lines.append(f"- [{e['table_name']}]({e['path']}) — {e['short_description']}")
        lines.append("")

    INDEX_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {INDEX_PATH} with {len(entries)} tables across {len(modules)} modules.")


if __name__ == "__main__":
    main()
