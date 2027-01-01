#!/usr/bin/env python3
"""Apply the DuckStation settings required by CTR Unlimited.

Usage:
    python3 apply-settings.py /path/to/duckstation/settings.ini
"""

import sys
from pathlib import Path

REQUIRED = {
    "[Main]": {
        "SetupWizardIncomplete": "false",
    },
    "[CPU]": {
        # 8 MB console RAM (not forced).
        "RAMSize": "8MB",
        # 1000% CPU clock speed = 10 / 1.
        "OverclockEnable": "true",
        "OverclockNumerator": "10",
        "OverclockDenominator": "1",
        # Required by custom-track ROM hacks / CTR Unlimited.
        "RecompilerICache": "true",
    },
    "[CDROM]": {
        # 0 means Maximum in DuckStation's speedup enums.
        "ReadSpeedup": "0",
        "SeekSpeedup": "0",
        # Optional but recommended by the mod page.
        "LoadImageToRAM": "true",
    },
    "[GPU]": {
        # PGXP geometry correction.
        "PGXPEnable": "true",
    },
}


def apply_settings(path: Path) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    current = None
    seen = {section: set() for section in REQUIRED}
    out = []

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            current = stripped
        if current in REQUIRED and "=" in line and not stripped.startswith(("#", ";")):
            key = line.split("=", 1)[0].strip()
            overrides = REQUIRED[current]
            if key in overrides:
                line = f"{key} = {overrides[key]}"
                seen[current].add(key)
        out.append(line)

    for section, overrides in REQUIRED.items():
        missing = [key for key in overrides if key not in seen[section]]
        if not missing:
            continue
        if section not in out:
            out.extend(["", section])
        start = out.index(section) + 1
        end = start
        while end < len(out) and not (
            out[end].strip().startswith("[") and out[end].strip().endswith("]")
        ):
            end += 1
        for key in missing:
            out.insert(end, f"{key} = {overrides[key]}")
            end += 1

    path.write_text("\n".join(out) + "\n", encoding="utf-8")


def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} /path/to/settings.ini", file=sys.stderr)
        return 2
    settings = Path(sys.argv[1]).expanduser()
    if not settings.is_file():
        print(f"Settings file not found: {settings}", file=sys.stderr)
        return 1
    apply_settings(settings)
    print(f"CTR Unlimited settings applied to {settings}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
