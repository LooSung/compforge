#!/usr/bin/env python3
"""Check the bundled UI pattern catalog without a network or upstream checkout."""
from collections import Counter, defaultdict
from pathlib import Path
import re
import runpy

ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "skills/ux/pattern"
INDEX = CATALOG / "index"
CHECK_LINKS = runpy.run_path(str(Path(__file__).with_name("check-doc-links.py")))["check_file"]
PATTERNS = "slug kind name name_ko summary summary_ko aliases comparisons"
COMPARISONS = "slug first second title group question question_ko description"
MISSING_SIDES = {("numeric-keypad-keyboard", "second"), ("modal-dialog-full-screen-page", "second"),
                 ("archive-delete", "first")}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def table(path, header):
    columns = header.split()
    lines = path.read_text(encoding="utf-8").splitlines()
    require(lines and lines[0].split("\t") == columns, f"{path.name}: invalid header")
    result = {}
    for number, line in enumerate(lines[1:], 2):
        values = line.split("\t")
        require(len(values) == len(columns), f"{path.name}:{number}: wrong column count")
        key = values[0]
        require(key and key not in result, f"{path.name}:{number}: empty or duplicate key {key}")
        result[key] = dict(zip(columns, values))
    return result


def check():
    license_text = (CATALOG / "LICENSE").read_text(encoding="utf-8")
    for phrase in ("MIT License", "Copyright (c) 2026 ydj515"):
        require(phrase in license_text, f"LICENSE: missing {phrase}")
    readme = (CATALOG / "README.md").read_text(encoding="utf-8")
    require(re.search(r"\b[0-9a-f]{40}\b", readme), "README: missing commit")
    require("https://github.com/ydj515/ui-pattern-atlas" in readme, "README: missing upstream URL")
    count = re.search(r"(\d+) patterns/concepts and (\d+) comparisons\b", readme)
    require(count and tuple(map(int, count.groups())) == (594, 65), "README: incorrect counts")
    print("PASS catalog license and provenance")

    categories = table(INDEX / "categories.tsv", "id name description count")
    pairs = table(INDEX / "comparisons.tsv", COMPARISONS)
    patterns = {}
    totals = Counter()
    found = set()
    for path in sorted(INDEX.glob("*.tsv")):
        if path.name in {"categories.tsv", "comparisons.tsv"}:
            continue
        category = re.sub(r"-[2-9]\d*$", "", path.stem) if path.stem not in categories else path.stem
        require(category in categories, f"{path.name}: unknown category")
        found.add(category)
        rows = table(path, PATTERNS)
        require(len(rows) <= 290, f"{path.name}: shard exceeds 290 rows")
        require(not patterns.keys() & rows.keys(), f"{path.name}: duplicate pattern across indexes")
        totals[category] += len(rows)
        patterns.update(rows)
    require(found == categories.keys(), "Missing category indexes")
    for category, row in categories.items():
        require(totals[category] == int(row["count"]), f"{category}: incorrect count")

    for entries, folder, size in ((patterns, "patterns", 594), (pairs, "comparisons", 65)):
        pages = {p.stem for p in (CATALOG / folder).glob("*.md")}
        require(len(entries) == size, f"{folder}: expected {size} index rows, found {len(entries)}")
        require(pages == entries.keys(), f"{folder}: page/index mismatch {sorted(pages ^ entries.keys())}")
    related = defaultdict(set)
    for slug, pair in pairs.items():
        for side in ("first", "second"):
            target = pair[side]
            if not target and (slug, side) in MISSING_SIDES:
                continue
            require(target in patterns, f"{slug}: invalid {side} slug {target!r}")
            related[target].add(slug)
    for slug, pattern in patterns.items():
        expected = ", ".join(sorted(related[slug]))
        require(pattern["comparisons"] == expected, f"{slug}: incorrect comparison index")
    print("PASS catalog TSV schemas, category counts, 594 patterns and 65 comparisons")

    for path in sorted(CATALOG.rglob("*")):
        if not path.is_file():
            continue
        raw = path.read_bytes()
        require(raw.endswith(b"\n") and b"\r" not in raw, f"{path.name}: expected LF and final newline")
        text = raw.decode()
        require(len(text.splitlines()) <= 300, f"{path.name}: exceeds 300 lines")
        require("/Users/" not in text and "02.Source" not in text, f"{path.name}: local source path")
        if path.suffix == ".md":
            findings = CHECK_LINKS(ROOT, path)
            require(not findings, "\n".join(f.render(ROOT) for f in findings))
    print("PASS catalog file sizes, paths, line endings and relative Markdown links")


if __name__ == "__main__":
    try:
        check()
    except (OSError, ValueError) as error:
        raise SystemExit(f"FAIL {error}")

