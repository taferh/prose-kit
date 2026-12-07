#!/usr/bin/env python3
"""Concatenate a piece's sections in outline order into build/<slug>.md, then append
the piece's references.md (if any) under "## References".

Usage: python3 scripts/assemble.py pieces/<slug>
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check import parse_outline, parse_sections  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    piece = Path(sys.argv[1]).resolve()
    _, items = parse_outline((piece / "outline.md").read_text())
    brief = (piece / "brief.md").read_text()
    title = re.search(r"^#\s+Brief:\s*(.+)$", brief, re.M)
    parts = [f"# {title.group(1).strip()}\n" if title else ""]
    missing = []
    for it in items:
        p = piece / "sections" / f"{it['id']}.md"
        if p.exists():
            parts.append(p.read_text().strip() + "\n")
        else:
            missing.append(it["id"])
    refs = piece / "references.md"
    if refs.exists() and refs.read_text().strip():
        parts.append("## References\n\n" + refs.read_text().strip() + "\n")
    out = ROOT / "build" / f"{piece.name}.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(parts))
    print(out.relative_to(ROOT))
    if missing:
        print("missing sections: " + ", ".join(missing), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
