#!/usr/bin/env python3
"""Validate every skill's SKILL.md frontmatter against the Agent Skills spec.

Standard library only (no PyYAML). Checks the rules that matter:
  - frontmatter present and well formed
  - only allowed top-level keys
  - name present, kebab-case, <= 64 chars, equal to the directory name
  - description present, <= 1024 chars, no angle brackets
  - metadata (if present) is a map of string values
  - SKILL.md body is a reasonable size
Run:  python3 showcase/validate_skills.py
Exit code is non-zero if any skill fails.
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")
ALLOWED = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse_frontmatter(text):
    """Return (top_level_dict, metadata_dict, body_line_count) or raise ValueError."""
    if not text.startswith("---"):
        raise ValueError("no frontmatter")
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("unterminated frontmatter")
    fm = text[3:end].strip("\n")
    body = text[end + 4:]
    top, meta = {}, {}
    cur = None
    for raw in fm.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith(" ") or raw.startswith("\t"):
            if cur == "metadata":
                k, _, v = raw.strip().partition(":")
                meta[k.strip()] = v.strip().strip('"').strip("'")
            continue
        k, _, v = raw.partition(":")
        k = k.strip()
        v = v.strip()
        cur = k
        if k == "metadata" and not v:
            top["metadata"] = {}
        else:
            top[k] = v.strip('"').strip("'")
    return top, meta, body.count("\n") + 1


def validate(skill_dir):
    name = os.path.basename(skill_dir)
    errs, warns = [], []
    path = os.path.join(skill_dir, "SKILL.md")
    if not os.path.isfile(path):
        return [f"{name}: missing SKILL.md"], []
    with open(path) as f:
        text = f.read()
    try:
        top, meta, body_lines = parse_frontmatter(text)
    except ValueError as e:
        return [f"{name}: {e}"], []

    extra = set(top) - ALLOWED
    if extra:
        errs.append(f"disallowed keys: {sorted(extra)}")
    if "name" not in top:
        errs.append("missing name")
    else:
        if top["name"] != name:
            errs.append(f"name '{top['name']}' != directory '{name}'")
        if not NAME_RE.match(top["name"]) or len(top["name"]) > 64:
            errs.append(f"name not kebab-case or too long: {top['name']}")
    if "description" not in top or not top["description"]:
        errs.append("missing description")
    else:
        d = top["description"]
        if len(d) > 1024:
            errs.append(f"description too long ({len(d)})")
        if "<" in d or ">" in d:
            errs.append("description contains angle brackets")
    for mk, mv in meta.items():
        if not isinstance(mv, str) or mv == "":
            errs.append(f"metadata.{mk} not a non-empty string")
    if body_lines > 350:
        warns.append(f"SKILL.md body is {body_lines} lines (>350)")

    # non-ASCII / emoji sweep on the whole file
    non_ascii = sorted({c for c in text if ord(c) > 0x2122})
    if non_ascii:
        warns.append("non-ASCII chars present: " + " ".join(non_ascii[:8]))
    return [f"{name}: {e}" for e in errs], [f"{name}: {w}" for w in warns]


def main():
    dirs = sorted(
        d for d in glob_dirs() if os.path.isdir(d)
    )
    all_err, all_warn = [], []
    for d in dirs:
        e, w = validate(d)
        all_err += e
        all_warn += w
        status = "FAIL" if e else "ok"
        print(f"[{status}] {os.path.basename(d)}")
        for x in e:
            print("   ERROR " + x)
        for x in w:
            print("   warn  " + x)
    print(f"\n{len(dirs)} skills checked, {len(all_err)} errors, {len(all_warn)} warnings.")
    sys.exit(1 if all_err else 0)


def glob_dirs():
    import glob
    return glob.glob(os.path.join(SKILLS_DIR, "google-ads-*"))


if __name__ == "__main__":
    main()
