#!/usr/bin/env python3
"""Lightweight integrity check for the awesome-ai-writing-skills repository."""

from __future__ import annotations

import argparse
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def check_single_skill_entrypoint() -> list[str]:
    errors: list[str] = []
    skill_files = sorted(
        p.relative_to(ROOT)
        for p in ROOT.rglob("SKILL.md")
        if ".git" not in p.parts
    )
    if skill_files != [pathlib.Path("SKILL.md")]:
        errors.append(
            f"Expected only root SKILL.md, found: {[str(p) for p in skill_files]}"
        )
    return errors


def check_root_skill(max_bytes: int) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    skill_path = ROOT / "SKILL.md"
    if not skill_path.exists():
        return ["Missing root SKILL.md"], {}

    text = skill_path.read_text(encoding="utf-8")
    raw_bytes = len(text.encode("utf-8"))
    lines = text.splitlines()
    stats = {"lines": len(lines), "chars": len(text), "bytes": raw_bytes}

    if not lines or lines[0].strip() != "---":
        errors.append("Root SKILL.md must start with YAML frontmatter '---'")
    else:
        end_idx = None
        for idx in range(1, min(len(lines), 40)):
            if lines[idx].strip() == "---":
                end_idx = idx
                break
        if end_idx is None:
            errors.append("Root SKILL.md frontmatter is not closed with '---'")
        else:
            fm = "\n".join(lines[1:end_idx])
            if not re.search(r"^name:\s*ai-writing\s*$", fm, re.M):
                errors.append("Root SKILL.md frontmatter missing 'name: ai-writing'")
            if not re.search(r"^description:\s*", fm, re.M):
                errors.append("Root SKILL.md frontmatter missing 'description'")
            if not re.search(r"^\s*version:\s*[\"']?\d+\.\d+\.\d+[\"']?\s*$", fm, re.M):
                errors.append("Root SKILL.md frontmatter missing metadata.version")

    if raw_bytes > max_bytes:
        errors.append(
            f"Root SKILL.md is {raw_bytes} bytes, exceeding budget of {max_bytes} bytes"
        )

    return errors, stats


def check_reference_frontmatter() -> list[str]:
    errors: list[str] = []
    for source_md in sorted((ROOT / "references").glob("*/source.md")):
        head = source_md.read_text(encoding="utf-8").splitlines()[:15]
        if any(line.strip() == "---" for line in head) and any(
            re.match(r"^(name|description):", line.strip()) for line in head
        ):
            errors.append(
                f"{source_md.relative_to(ROOT)} still contains upstream skill YAML frontmatter"
            )
    return errors


def check_markdown_links() -> tuple[list[str], int, int]:
    errors: list[str] = []
    md_files = sorted(
        p for p in ROOT.rglob("*.md") if ".git" not in p.parts
    )
    total_bytes = 0

    for md_path in md_files:
        text = md_path.read_text(encoding="utf-8")
        total_bytes += len(text.encode("utf-8"))
        in_fence = False
        fence_char = ""
        fence_len = 0

        for line_no, raw_line in enumerate(text.splitlines(), 1):
            fence_match = FENCE_RE.match(raw_line)
            if fence_match:
                marker = fence_match.group(1)
                if not in_fence:
                    in_fence = True
                    fence_char = marker[0]
                    fence_len = len(marker)
                elif marker[0] == fence_char and len(marker) >= fence_len:
                    in_fence = False
                continue
            if in_fence:
                continue

            cleaned = INLINE_CODE_RE.sub("", raw_line)
            for match in LINK_RE.finditer(cleaned):
                target = match.group(1).strip().split()[0]
                if target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_file = target.split("#", 1)[0]
                if not target_file:
                    continue
                resolved = (md_path.parent / target_file).resolve()
                if not resolved.exists():
                    errors.append(
                        f"Broken relative link: {md_path.relative_to(ROOT)}:{line_no} -> {target}"
                    )

    return errors, len(md_files), total_bytes


def check_ste_lint() -> list[str]:
    ste_lint = ROOT / "references" / "asd-ste100" / "scripts" / "ste-lint.py"
    if not ste_lint.exists():
        return [f"Missing linter script: {ste_lint.relative_to(ROOT)}"]
    result = subprocess.run(
        [sys.executable, str(ste_lint), "--selftest"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        detail = (result.stdout + result.stderr).strip()
        return [f"ste-lint.py --selftest failed (exit {result.returncode}): {detail}"]
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--max-skill-bytes",
        type=int,
        default=14500,
        help="Maximum allowed UTF-8 byte size for root SKILL.md (default: 14500)",
    )
    args = parser.parse_args()

    errors: list[str] = []
    errors.extend(check_single_skill_entrypoint())
    skill_errors, skill_stats = check_root_skill(args.max_skill_bytes)
    errors.extend(skill_errors)
    errors.extend(check_reference_frontmatter())
    link_errors, md_count, total_md_bytes = check_markdown_links()
    errors.extend(link_errors)
    errors.extend(check_ste_lint())

    if skill_stats:
        print(
            f"Root SKILL.md: {skill_stats['lines']} lines | "
            f"{skill_stats['chars']} chars | {skill_stats['bytes']} bytes "
            f"(budget: {args.max_skill_bytes} B)"
        )
    print(f"Markdown corpus: {md_count} files | {total_md_bytes / 1024:.1f} KB")

    if errors:
        print(f"\nFAILED ({len(errors)} issue(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: single SKILL.md, clean reference headers, 0 broken links, ste-lint selftest passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
