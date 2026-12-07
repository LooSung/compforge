#!/usr/bin/env python3
"""Render the pinned UI Pattern Atlas catalog using only Python's standard library."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

PIN = "8e896a3fbcb85b6a06da80bc71a2d8b86d6b6aa4"
URL = "https://github.com/ydj515/ui-pattern-atlas"
DEFAULT = Path(__file__).resolve().parents[2] / "skills/ux/pattern"
STRING = r'"(?:[^"\\\n]|\\.)*"'
ARRAY = rf'\[\s*(?:{STRING}(?:\s*,\s*{STRING})*\s*,?\s*)?\]'
PATTERN_HEADER = "slug kind name name_ko summary summary_ko aliases comparisons"
PAIR_HEADER = "slug first second title group question question_ko description"
# These labels are unlinked by upstream's findPatternByTerm.
UNLINKED = {("numeric-keypad-keyboard", "Keyboard"), ("modal-dialog-full-screen-page", "Full-screen Page"),
            ("archive-delete", "Archive")}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def same(actual, expected, source):
    diff = set(actual) ^ set(expected)
    require(not diff, f"{source}: mismatched keys {sorted(diff)}")


def match_one(regex, text, path):
    matches = re.findall(regex, text, re.M)
    require(len(matches) == 1, f"{path}: expected one match for {regex}, found {len(matches)}")
    return matches[0]


def field(text, name, path, value=STRING):
    syntax = value if value == ARRAY else rf"{STRING}|'[^'\\\n]*'"
    literal = match_one(rf"^ +{name}:\s*({syntax}),[ \t]*$", text, path)
    if literal.startswith("'"):
        return literal[1:-1]
    return json.loads(re.sub(r",\s*\]$", "]", literal) if value == ARRAY else literal)


def ts_entries(catalog):
    entries = {}
    for path in sorted(catalog.glob("*/*.tsx")):
        text = path.read_text(encoding="utf-8")
        if not re.search(r"^export const \w+: Pattern = \{", text, re.M):
            continue
        block = match_one(r"^export const \w+: Pattern = \{\n([\s\S]*?)^\};", text, path)
        entry = {k: field(block, k, path) for k in ("slug", "name", "nameKo", "category", "summary")}
        kind = field(block, "kind", path) if re.search(r"^ +kind\b", block, re.M) else "component"
        slug = entry["slug"]
        require(slug == path.parent.name and slug not in entries, f"{path}: unexpected slug {slug}")
        require(kind in {"concept", "component"}, f"{path}: unexpected kind {kind}")
        entries[slug] = dict(entry, kind=kind, aliases=field(block, "aliases", path, ARRAY))
    return entries


def string_map(path, name):
    text = path.read_text(encoding="utf-8")
    block = match_one(rf"^const {name}: [^=\n]+ = \{{\n([\s\S]*?)^\}};", text, path)
    pairs = {}
    for entry in re.split(r",\s*\n", block.strip()):
        if entry := entry.strip().removesuffix(","):
            m = re.fullmatch(rf"({STRING}|\w+):\s*({STRING})", entry)
            require(m, f"{path}: invalid entry {entry}")
            key = json.loads(m[1]) if m[1].startswith('"') else m[1]
            require(key not in pairs, f"{path}: duplicate key {key}")
            pairs[key] = json.loads(m[2])
    return pairs


def comparisons(catalog, en, patterns):
    data = load(en / "comparisons.json")
    ko = string_map(catalog / "comparisons/comparisonGuides.ts", "QUESTIONS")
    aliases = string_map(catalog / "roadmapLinks.ts", "comparisonNames")
    names = defaultdict(set)
    for slug, p in patterns.items():
        for name in (p["name"], p["nameKo"]):
            names[name].add(slug)
    path = catalog / "roadmapData.ts"
    topic = match_one(r'^    id: "ui-comparison",[\s\S]*?^    entries: \[\n([\s\S]*?)^    \],',
                      path.read_text(encoding="utf-8"), path)
    result = {}
    for block in re.findall(r"^      \{\n([\s\S]*?)^      \},", topic, re.M):
        title = field(block, "name", path)
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        sides = []
        for term in title.split(" / "):
            candidates = names.get(term) or names.get(aliases.get(term))
            if not candidates and (slug, term) in UNLINKED:
                sides.append("")
                continue
            require(candidates and len(candidates) == 1, f"{path}: unresolved or ambiguous {term}")
            sides.extend(candidates)
        require(len(sides) == 2 and slug not in result, f"{path}: invalid pair {title}")
        result[slug] = dict(slug=slug, first=sides[0], second=sides[1], title=title,
                            group=data["groups"][field(block, "group", path)],
                            question=data["questions"][slug], question_ko=ko[slug],
                            description=data["descriptions"][title], scenario=data["scenarios"][slug],
                            breakdown=data["breakdowns"][slug])
    require(len(result) == 65, f"{path}: expected 65 comparisons")
    for keys in (ko, data["breakdowns"], data["questions"], data["scenarios"]):
        same(result, keys, path)
    return result


def bullets(items):
    return ["- " + item for item in items]


def pattern_page(p, guide, topic, related, patterns, sha):
    slug, name, ko, cat = (p[k] for k in ("slug", "name", "nameKo", "category"))
    lines = [f"# {name} · {ko}", "", f"- Slug: `{slug}` · Kind: {p['kind']} · Category: `{cat}` ({topic})",
             f"- Summary: {p['summary']}", f"- Summary (ko): {p['summary_ko']}"]
    if related:
        links = [f"[{c['title']}](../comparisons/{c['slug']}.md)" for c in related]
        lines.append("- Compare: " + ", ".join(links))
    lines += ["", p["description"]]
    if "origin" in guide:
        lines += ["", "## Origin", "", guide["origin"]]
    if "example" in guide:
        ex = guide["example"]
        lines += ["", "## Example", "", ex["commentary"], "", f"Source: {ex['sourceLabel']} — {ex['sourceUrl']}"]
    for key, title in (("whenToUse", "When to use"), ("whenNotToUse", "When not to use"),
                       ("accessibility", "Accessibility")):
        lines += ["", "## " + title, "", *bullets(guide[key])]
    lines += ["", "## Alternatives", ""]
    for alt in guide["alternatives"]:
        label = alt["name"]
        if target := alt.get("slug"):
            require(target in patterns, f"{slug}: unresolved alternative {target}")
            label = f"[{label}]({target}.md)"
        lines.append(f"- {label} — {alt['reason']}")
    lines += ["", "## Upstream", "", f"[React demo and source]({URL}/tree/{sha}/src/entities/pattern/catalog/{slug})"]
    # Escape HTML examples so Markdown readers see the original tags.
    return "\n".join(lines).replace("<", "&lt;") + "\n"


def comparison_page(c):
    first, second = c["title"].split(" / ")
    links = [f"[{name}](../patterns/{slug}.md)" if slug else name
             for name, slug in ((first, c["first"]), (second, c["second"]))]
    b = c["breakdown"]
    s = b["summary"]
    lines = ["# " + c["title"], "", " vs ".join(links) + " · " + c["group"], "",
             f"- Decide: {s['question']} — {s['first']} → {first}; {s['second']} → {second}",
             "- Question (ko): " + c["question_ko"], "", c["description"], "", "- Try: " + c["scenario"],
             "", "## Shared", "", *bullets(b["shared"]), "", "## Differences", "",
             f"| Label | {first} | {second} |", "| --- | --- | --- |"]
    for row in b["differences"]:
        lines.append("| " + " | ".join(row[k].replace("|", r"\|") for k in ("label", "first", "second")) + " |")
    return "\n".join(lines) + "\n"


def tsv(header, rows):
    lines = [header.split(), *rows]
    for row in lines:
        require(all(not re.search(r"[\t\r\n]", x) for x in row), f"Invalid TSV field: {row}")
    return "".join("\t".join(row) + "\n" for row in lines)


def generate(source, sha, out):
    catalog = source / "src/entities/pattern/catalog"
    en = catalog.parent / "i18n/en"
    patterns = ts_entries(catalog)
    english, aliases, topics = (load(en / f"{k}.json") for k in ("patterns", "aliases", "topics"))
    require(len(patterns) == 594, f"{catalog}: expected 594 patterns, found {len(patterns)}")
    for keys in (english, aliases, [p.stem for p in (en / "guides").glob("*.json")]):
        same(patterns, keys, en)
    for folder in ("patterns", "index", "comparisons"):
        (out / folder).mkdir()
    shutil.copyfile(source / "LICENSE", out / "LICENSE")

    def write(path, content):
        require(len(content.splitlines()) <= 300, f"{path}: exceeds 300 lines")
        (out / path).write_bytes(content.encode())

    pairs = comparisons(catalog, en, patterns)
    related = defaultdict(list)
    pair_rows = []
    for slug, c in sorted(pairs.items()):
        for side in {c["first"], c["second"]}:
            related[side].append(c)
        write(f"comparisons/{slug}.md", comparison_page(c))
        pair_rows.append([c[key] for key in PAIR_HEADER.split()])
    write("index/comparisons.tsv", tsv(PAIR_HEADER, pair_rows))
    rows = defaultdict(list)
    for slug, p in sorted(patterns.items()):
        p = {**p, "summary_ko": p["summary"], **english[slug]}
        cat = p["category"]
        guide = load(en / "guides" / f"{slug}.json")
        write(f"patterns/{slug}.md", pattern_page(p, guide, topics[cat]["name"], related[slug], patterns, sha))
        rows[cat].append([slug, p["kind"], p["name"], p["nameKo"], p["summary"], p["summary_ko"],
                          ", ".join(dict.fromkeys(aliases[slug] + p["aliases"])),
                          ", ".join(c["slug"] for c in related[slug])])
    categories = []
    for cat, topic in sorted(topics.items()):
        count = len(rows[cat])
        categories.append([cat, topic["name"], topic["description"], str(count)])
        for i in range(0, max(1, count), 290):
            shard = f"-{i // 290 + 1}" if i else ""
            write(f"index/{cat}{shard}.tsv", tsv(PATTERN_HEADER, rows[cat][i:i + 290]))
    write("index/categories.tsv", tsv("id name description count", categories))
    write("README.md", f"""# UI pattern catalog

Vendored from [UI Pattern Atlas]({URL}) at commit `{sha}`.
MIT, Copyright (c) 2026 ydj515 - see [LICENSE](LICENSE).

The catalog contains {len(patterns)} patterns/concepts and {len(pairs)} comparisons.
Browse [categories](index/categories.tsv) and their per-category TSV indexes, or the
[comparison index](index/comparisons.tsv). Full guides live in `patterns/` and `comparisons/`.
Three comparison labels (Keyboard, Full-screen Page, Archive) lack catalog entries
upstream. They appear as plain text and their pattern slug cells are empty.
See [ui-patterns.md](../ui-patterns.md), next to this folder, for how agents use the catalog.

English guide text comes from `i18n/en`. Korean names, aliases, summaries, and
comparison questions come from TypeScript. JSON and TypeScript are rendered as
Markdown and TSV with wording unchanged. Each pattern links to its React demo
and component sources at the pinned commit. Those sources are not bundled.

Regenerate from a local clone, or append `--check` to verify the vendored files.

```sh
python3 scripts/atlas/import-ui-pattern-atlas.py --source <clone> [--check]
```
""")


def files(root):
    return {p.relative_to(root) for p in root.rglob("*") if p.is_file()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--out", default=DEFAULT, type=Path)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--allow-commit", default=PIN, metavar="SHA")
    args = parser.parse_args()
    source, out = args.source.resolve(), args.out.resolve()
    require(source != out and source not in out.parents and out not in source.parents,
            "Source and output directories must be separate")
    sha = subprocess.check_output(["git", "-C", source, "rev-parse", "HEAD"], text=True).strip()
    require(sha == args.allow_commit, f"Expected {args.allow_commit}, found {sha}")
    with tempfile.TemporaryDirectory() as temp:
        stage = Path(temp)
        generate(source, sha, stage)
        expected, existing = files(stage), files(out)
        changes = sorted(path for path in expected | existing if path not in expected or path not in existing
                         or (stage / path).read_bytes() != (out / path).read_bytes())
        if args.check:
            for path in changes:
                print(f"DIFF {path}")
            if changes:
                return 1
            print("PASS UI Pattern Atlas matches upstream (no diff)")
        else:
            # Never silently remove unrelated files from a user-specified output directory.
            require(not existing - expected, f"Unexpected files in {out}: {sorted(existing - expected)}")
            require(not any(p.is_symlink() for p in out.rglob("*")), f"Symlink in output tree {out}")
            shutil.copytree(stage, out, dirs_exist_ok=True)
            print(f"Imported 594 patterns/concepts and 65 comparisons ({len(expected)} files)")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"FAIL {error}")

