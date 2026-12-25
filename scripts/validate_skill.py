#!/usr/bin/env python3
"""Validate the public furniture-brand-guide skill and package it as a zip.

Checks:
1. Required files and YAML frontmatter fields
2. No local-only paths, private source names, or copyright binary assets
3. Relative image references resolve (placeholders with { } are skipped)
4. Archive cards carry expiry headers and the mandatory review checklist
5. Package dist/furniture-brand-guide.zip with a top-level skill folder
"""

from __future__ import annotations

import hashlib
import os
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_FOLDER = "furniture-brand-guide"
DIST = ROOT / "dist"

REQUIRED_FILES = [
    "SKILL.md",
    "assets/brand-card-template.md",
    "assets/brand-card.html",
    "references/brand-index.md",
    "references/brand-profile-schema.md",
    "references/output-templates.md",
    "references/research-workflow.md",
    "brand-archive/README.md",
]

REQUIRED_YAML_KEYS = [
    "name",
    "display_name",
    "display_name_en",
    "description",
    "description_zh",
    "description_en",
    "version",
    "author",
    "examples_zh",
    "examples_en",
    "agent_created",
]

FORBIDDEN_TEXT = [
    "LOCAL-ONLY",
    "catalog-index",
    "H:\\",
    "尤尼家具灵感库",
    "赖氏",
    "北美黑胡桃",
]

FORBIDDEN_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".pdf"}
CARD_CHECKLIST = ["上次核验", "建议复核", "必复核 5 项"]


def main() -> int:
    errors: list[str] = []
    md_files: list[Path] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"missing required file: {rel}")

    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(".git/") or rel.startswith("dist/"):
            continue
        if not rel.startswith(".github/") and len(Path(rel).parts) > 3:
            errors.append(f"directory depth exceeds 2 levels (root/subdir/file): {rel}")
        if path.suffix.lower() in FORBIDDEN_EXT:
            errors.append(f"forbidden binary/copyright asset: {rel}")
        if path.suffix.lower() in {".md", ".html"}:
            md_files.append(path)
            text = path.read_text(encoding="utf-8")
            for token in FORBIDDEN_TEXT:
                if token in text:
                    errors.append(f"forbidden token {token!r} in {rel}")
            for image in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text):
                if "{" in image or "}" in image:
                    continue
                if image.startswith(("http://", "https://")):
                    continue
                target = (path.parent / image).resolve()
                if not target.exists():
                    errors.append(f"broken image link {image!r} in {rel}")
            for src in re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', text):
                if not src.startswith(("http://", "https://")) and "{" not in src:
                    errors.append(f"local image reference in HTML {src!r} in {rel}")

    skill_md = ROOT / "SKILL.md"
    if skill_md.is_file():
        text = skill_md.read_text(encoding="utf-8")
        match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
        if not match:
            errors.append("SKILL.md: missing YAML frontmatter")
        else:
            yaml_block = match.group(1)
            for key in REQUIRED_YAML_KEYS:
                if not re.search(rf"^{key}:\s+\S", yaml_block, re.M):
                    errors.append(f"SKILL.md: missing/invalid YAML key {key}")
            if re.search(r"^\w+:\S", yaml_block, re.M):
                errors.append("SKILL.md: YAML key must have a space after the colon")
            dm = re.search(r"^display_name:\s*(.+)$", yaml_block, re.M)
            if dm and ("/" in dm.group(1) or " " in dm.group(1)):
                errors.append("SKILL.md: display_name must not contain '/' or space")

    archive = ROOT / "brand-archive"
    cards = sorted(p for p in archive.glob("*.md") if p.name != "README.md")
    if not cards:
        errors.append("no brand archive cards found")
    for card in cards:
        text = card.read_text(encoding="utf-8")
        for token in CARD_CHECKLIST:
            if token not in text:
                errors.append(f"{card.name}: missing {token!r}")
        if not card.with_suffix(".html").is_file():
            errors.append(f"{card.name}: missing paired HTML version")
    for html_card in sorted(archive.glob("*.html")):
        if not html_card.with_suffix(".md").is_file():
            errors.append(f"{html_card.name}: missing paired Markdown version")

    if errors:
        print("VALIDATION FAILED")
        for err in errors:
            print(f"  - {err}")
        return 1

    DIST.mkdir(exist_ok=True)
    zip_path = DIST / f"{SKILL_FOLDER}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(ROOT.rglob("*")):
            if not path.is_file():
                continue
            rel = path.relative_to(ROOT).as_posix()
            if rel.startswith(".git/") or rel.startswith("dist/") or rel.startswith("scripts/"):
                continue
            if rel == ".github/workflows/validate.yml":
                continue
            zf.write(path, f"{SKILL_FOLDER}/{rel}")

    digest = hashlib.sha256(zip_path.read_bytes()).hexdigest()
    print(f"VALIDATION PASSED: {len(md_files)} md files, {len(cards)} brand cards")
    print(f"PACKAGE: {zip_path.relative_to(ROOT).as_posix()} ({zip_path.stat().st_size} bytes)")
    print(f"SHA256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
