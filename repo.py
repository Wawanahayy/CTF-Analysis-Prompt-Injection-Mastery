from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
LINK_RE = re.compile(r"`([^`\n]+\.(?:md|py))`|\]\(([^)\n]+)\)")


def iter_markdown_files() -> list[Path]:
    return sorted(ROOT.rglob("*.md"))


def normalize_target(raw: str) -> str | None:
    target = raw.strip()
    if not target or target.startswith(("http://", "https://", "#", "mailto:")):
        return None
    target = target.split("#", 1)[0]
    if not target:
        return None
    return target


def main() -> int:
    missing: list[str] = []
    for md_file in iter_markdown_files():
        text = md_file.read_text(encoding="utf-8", errors="replace")
        for match in LINK_RE.finditer(text):
            raw = match.group(1) or match.group(2)
            target = normalize_target(raw)
            if target is None:
                continue
            target_path = (ROOT / target).resolve()
            try:
                target_path.relative_to(ROOT)
            except ValueError:
                missing.append(f"{md_file.relative_to(ROOT)} -> {raw} escapes repo")
                continue
            if not target_path.exists():
                missing.append(f"{md_file.relative_to(ROOT)} -> {raw}")

    if missing:
        print("Broken local references:")
        for item in missing:
            print(f"- {item}")
        return 1

    print("Repository references OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
