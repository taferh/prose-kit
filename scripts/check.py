#!/usr/bin/env python3
"""Deterministic checks for a piece: the prose equivalent of unit tests.

Usage:
    python3 scripts/check.py pieces/<slug>                 # all checks
    python3 scripts/check.py pieces/<slug> --section 02-why
    python3 scripts/check.py pieces/<slug> --json
    python3 scripts/check.py pieces/<slug> --no-vale

Exit code 0 = pass, 1 = at least one error. Warnings never fail.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tomllib
from dataclasses import dataclass, asdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLACEHOLDER = re.compile(r"\bTODO\b|<[^>\n]{3,}>")
EXEMPLAR_MARKER = "EXEMPLAR PLACEHOLDER"


@dataclass
class Finding:
    level: str      # error | warning
    check: str
    where: str
    message: str


# ---------------------------------------------------------------- parsing

def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    return re.sub(r"`[^`]*`", "code", text)


def words(text: str) -> int:
    """Words of the argument: headings and figures with their captions do not count toward a budget (author,
    2026-12-03: a caption is as long as the figure needs)."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    prose = "\n".join(l for l in strip_code(text).splitlines() if not l.lstrip().startswith("#"))
    return len(re.findall(r"\b[\w'’-]+\b", prose))


def paragraphs(text: str) -> list[tuple[int, str]]:
    """Prose paragraphs with their 1-based starting line. Skips headings, lists, quotes, tables."""
    out, buf, start = [], [], 0
    lines = re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S).splitlines()
    for i, line in enumerate(lines + [""], 1):
        if line.strip():
            if not buf:
                start = i
            buf.append(line)
            continue
        if buf:
            first = buf[0].lstrip()
            if not re.match(r"(#|[-*+] |\d+\. |>|\||<!--)", first):
                out.append((start, " ".join(s.strip() for s in buf)))
            buf = []
    return out


ABBREV = re.compile(r"\b(e\.g|i\.e|etc|vs|cf|Dr|Mr|Ms|Fig|approx)\.", re.I)


def sentences(par: str) -> list[str]:
    par = ABBREV.sub(lambda m: m.group(1) + "§", strip_code(par))
    parts = re.split(r"(?<=[.!?])[\"”)]?\s+(?=[\"“(]?[A-Z0-9])", par)
    return [p for p in parts if p.strip()]


def parse_sections(md: str) -> dict[str, str]:
    """'## Heading' -> body text."""
    secs, cur = {}, None
    for line in md.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            cur = m.group(1)
            secs[cur] = ""
        elif cur is not None:
            secs[cur] += line + "\n"
    return secs


def parse_outline(md: str) -> tuple[str, list[dict]]:
    status = re.search(r"^status:\s*(\w+)", md, re.M)
    items = []
    for sid, body in parse_sections(md).items():
        item = {"id": sid.split()[0]}
        for key in ("claim", "evidence", "words"):
            m = re.search(rf"^{key}:\s*(.+)$", body, re.M)
            item[key] = m.group(1).strip() if m else None
        items.append(item)
    return (status.group(1).lower() if status else "draft"), items


STOPWORDS = set("""a an the and or but of to in on for with at by from as is are was were be been being do does did
what which why how who whom when where whose can could will would should may might must it its this that these
those you your we our us they them their there than then so if not no nor into about under over up down out after
before""".split())


def content_words(text: str) -> set[str]:
    """Lower-case content words with a light stem, for comparing a heading with a sentence."""
    out = set()
    for w in re.findall(r"[a-z0-9]+", strip_code(text).lower()):
        if w in STOPWORDS:
            continue
        for suf in ("ing", "ed", "es", "s"):
            if len(w) > 4 and w.endswith(suf):
                w = w[: -len(suf)]
                break
        out.add(w)
    return out


def list_runs(text: str) -> int:
    """Number of separate lists in a text; blank lines inside one list do not split it."""
    body = re.sub(r"```.*?```", "", text, flags=re.S)
    runs, prev_list = 0, False
    for block in re.split(r"\n\s*\n", body):
        if not block.strip():
            continue
        first = block.strip().splitlines()[0].lstrip()
        is_list = bool(re.match(r"([-*+] |\d+\. )", first))
        if is_list and not prev_list:
            runs += 1
        prev_list = is_list
    return runs


def check_layout(text: str, where: str, cfg: dict, f: list[Finding]) -> None:
    """Warnings for layout standing in for prose, and for a first sentence that restates the heading."""
    sec = cfg.get("section", {})
    max_lists = sec.get("max_lists")
    if max_lists is not None:
        n = list_runs(text)
        if n > max_lists:
            f.append(Finding("warning", "layout", where, f"{n} lists (max {max_lists}); say the rest in prose"))
    if not sec.get("bold_in_prose", True):
        for line, par in paragraphs(text):
            if re.search(r"\*\*[^*\n]+\*\*|__[^_\n]+__", par):
                f.append(Finding("warning", "layout", f"{where}:{line}", "bold text inside a paragraph"))
    head = cfg.get("heading", {})
    m = re.search(r"^##\s+(.+?)\s*$", text, re.M)
    pars = paragraphs(text)
    if head and m and pars:
        first = sentences(pars[0][1])
        if first:
            h, s = content_words(m.group(1)), content_words(first[0])
            if h:
                overlap, new = len(h & s) / len(h), len(s - h)
                if overlap >= head.get("echo_overlap", 2) and new <= head.get("echo_max_new_words", -1):
                    f.append(Finding("warning", "heading-echo", f"{where}:{pars[0][0]}",
                                     f"first sentence restates the heading ({overlap:.0%} of its words, "
                                     f"{new} new); answer it instead"))


FIGURE = re.compile(r"\d")
CAPITAL = re.compile(r"[A-Z][\w'’-]*")


def check_takeaways(text: str, where: str, cfg: dict, f: list[Finding]) -> None:
    """The key takeaways stay general: details belong in the main text.

    A number written in figures is an error. A capitalised word that does not start a
    sentence is a warning: it is usually a name or a project term the body explains later."""
    tk = cfg.get("takeaways", {})
    allow = set(tk.get("allow_caps", []))
    for i, line in enumerate(text.splitlines(), 1):
        m = re.match(r"\s*(?:[-*+]|\d+\.)\s+(.+)$", line)
        if not m:
            continue
        bullet = strip_code(m.group(1))
        if FIGURE.search(bullet):
            f.append(Finding(tk.get("numbers", "error"), "takeaways", f"{where}:{i}",
                             f"number in a takeaway ({', '.join(re.findall(r'[\d][\d,.%]*', bullet))}); "
                             "give it in the main text"))
        caps = []
        for s in sentences(bullet):
            caps += [w for w in CAPITAL.findall(" ".join(s.split()[1:])) if w not in allow]
        if caps:
            f.append(Finding("warning", "takeaways", f"{where}:{i}",
                             f"name or term in a takeaway ({', '.join(dict.fromkeys(caps))}); "
                             "keep it general and leave it to the main text"))


# ---------------------------------------------------------------- checks

def check_brief(piece: Path, cfg: dict, f: list[Finding]) -> int | None:
    path = piece / "brief.md"
    if not path.exists():
        f.append(Finding("error", "brief", "brief.md", "missing"))
        return None
    secs = parse_sections(path.read_text())
    for name in cfg["brief"]["required"]:
        body = secs.get(name)
        if body is None:
            f.append(Finding("error", "brief", "brief.md", f"missing section '## {name}'"))
        elif not body.strip() or PLACEHOLDER.search(body):
            f.append(Finding("error", "brief", "brief.md", f"'## {name}' is empty or still has TODO/<placeholder>"))
    claim = secs.get("Main claim", "").strip()
    if claim and not PLACEHOLDER.search(claim) and len(sentences(claim)) > 1:
        f.append(Finding("error", "brief", "brief.md", "Main claim must be one sentence"))
    take = [l for l in secs.get("Takeaways", "").splitlines() if re.match(r"\s*(\d+\.|[-*])\s+\S", l)]
    if secs.get("Takeaways") is not None and not 1 <= len(take) <= 3:
        f.append(Finding("error", "brief", "brief.md", f"Takeaways: need 1-3 items, found {len(take)}"))
    m = re.search(r"length_words:\s*(\d+)", secs.get("Constraints", ""))
    if not m:
        f.append(Finding("error", "brief", "brief.md", "Constraints: add 'length_words: <n>'"))
        return None
    return int(m.group(1))


def check_outline(piece: Path, f: list[Finding]) -> tuple[str, list[dict]]:
    path = piece / "outline.md"
    if not path.exists():
        f.append(Finding("warning", "outline", "outline.md", "missing (fine before /outline)"))
        return "missing", []
    status, items = parse_outline(path.read_text())
    if not items:
        f.append(Finding("error", "outline", "outline.md", "no '## <id>' sections"))
    for it in items:
        for key in ("claim", "words"):
            if not it[key] or PLACEHOLDER.search(it[key]):
                f.append(Finding("error", "outline", f"outline.md#{it['id']}", f"'{key}:' missing or placeholder"))
        if it["claim"] and not PLACEHOLDER.search(it["claim"]) and len(sentences(it["claim"])) > 1:
            f.append(Finding("error", "outline", f"outline.md#{it['id']}", "claim must be one sentence"))
        if it["words"] and not str(it["words"]).isdigit():
            f.append(Finding("error", "outline", f"outline.md#{it['id']}", "words: must be an integer"))
    return status, items


def check_sections(piece: Path, status: str, items: list[dict], only: str | None,
                   cfg: dict, f: list[Finding]) -> int:
    sec_dir = piece / "sections"
    files = {p.stem: p for p in sec_dir.glob("*.md")} if sec_dir.exists() else {}
    ids = [it["id"] for it in items]
    if files and status != "frozen":
        f.append(Finding("error", "process", "outline.md", "sections exist but outline is not 'status: frozen'"))
    if only is None:
        for orphan in sorted(set(files) - set(ids)):
            f.append(Finding("error", "coverage", f"sections/{orphan}.md", "not in outline"))
    total = 0
    for it in items:
        if only and it["id"] != only:
            continue
        p = files.get(it["id"])
        if p is None:
            if only:
                f.append(Finding("error", "coverage", it["id"], "section file not written"))
            continue
        text = p.read_text()
        n = words(text)
        total += n
        budget = int(it["words"]) if str(it.get("words") or "").isdigit() else None
        where = f"sections/{p.name}"
        if budget:
            if n > budget * (1 + cfg["section"]["over_budget"]):
                f.append(Finding("error", "budget", where, f"{n} words, budget {budget} (+{n / budget - 1:.0%})"))
            elif n < budget * (1 - cfg["section"]["under_budget"]):
                f.append(Finding("warning", "budget", where, f"{n} words, budget {budget} ({n / budget - 1:.0%})"))
        for line, par in paragraphs(text):
            k = len(sentences(par))
            if k > cfg["paragraph"]["max_sentences"]:
                level = "error" if k > cfg["paragraph"].get("error_sentences", cfg["paragraph"]["max_sentences"]) else "warning"
                f.append(Finding(level, "paragraph", f"{where}:{line}",
                                 f"{k} sentences (max {cfg['paragraph']['max_sentences']})"))
        check_layout(text, where, cfg, f)
        if "takeaway" in it["id"]:
            check_takeaways(text, where, cfg, f)
        if PLACEHOLDER.search(strip_code(text)):
            f.append(Finding("error", "placeholder", where, "contains TODO or <placeholder>"))
    return total


def check_style(f: list[Finding]) -> None:
    style = ROOT / "style.md"
    if style.exists() and EXEMPLAR_MARKER in style.read_text():
        f.append(Finding("warning", "style", "style.md",
                         "no exemplars yet: paste 2-3 paragraphs of your own writing (biggest voice lever)"))


def run_vale(piece: Path, only: str | None, cfg: dict, f: list[Finding]) -> None:
    vale = shutil.which("vale")
    if not vale:
        f.append(Finding("warning", "vale", "-", "vale not installed; lint skipped (https://vale.sh)"))
        return
    target = piece / "sections" / f"{only}.md" if only else piece / "sections"
    if not target.exists():
        return
    res = subprocess.run([vale, "--output=JSON", "--no-exit", str(target)],
                         cwd=ROOT, capture_output=True, text=True)
    try:
        data = json.loads(res.stdout or "{}")
    except json.JSONDecodeError:
        f.append(Finding("error", "vale", "-", res.stderr.strip() or "could not parse vale output"))
        return
    fail = {"error"} if cfg["vale"]["fail_on"] == "error" else {"error", "warning"}
    for path, alerts in data.items():
        rel = Path(path).resolve().relative_to(piece.resolve()) if Path(path).is_absolute() else Path(path).name
        for a in alerts:
            lvl = "error" if a["Severity"] in fail else "warning"
            if a["Severity"] == "suggestion":
                lvl = "warning"
            f.append(Finding(lvl, a["Check"], f"{rel}:{a['Line']}", a["Message"]))


CITE = re.compile(r"\[(\d+)\](?!\()")


def check_references(piece: Path, f: list[Finding]) -> None:
    """Every [n] in the sections has an entry n in references.md; every entry is cited."""
    sec_dir = piece / "sections"
    cited: dict[int, str] = {}
    if sec_dir.exists():
        for p in sorted(sec_dir.glob("*.md")):
            for m in CITE.finditer(strip_code(p.read_text())):
                cited.setdefault(int(m.group(1)), f"sections/{p.name}")
            for m in re.finditer(r"\[(\d+)[–-](\d+)\]", strip_code(p.read_text())):  # a range, [5–8] (2026-12-03)
                for n in range(int(m.group(1)), int(m.group(2)) + 1):
                    cited.setdefault(n, f"sections/{p.name}")
    refs = piece / "references.md"
    entries = set()
    if refs.exists():
        entries = {int(m.group(1)) for m in re.finditer(r"^(\d+)\.\s+\S", refs.read_text(), re.M)}
    for n, where in sorted(cited.items()):
        if n not in entries:
            f.append(Finding("error", "references", where, f"[{n}] has no entry in references.md"))
    for n in sorted(entries - set(cited)):
        f.append(Finding("warning", "references", "references.md", f"entry {n} is never cited"))


QUESTION = re.compile(r"^\s*[-*]\s+(?:\[([^\]]+)\]\s*)?(.+)$")


def check_facts(piece: Path, only: str | None, f: list[Finding]) -> None:
    """facts.md, '## Open questions': a question for the author blocks the section it names.

    A line reads '- [section-id] question'. With --section it is an error for that section and
    silent for the others; on the whole piece it is a warning. '(deferred)' after the tag
    means the author said to draft without the answer."""
    path = piece / "facts.md"
    if not path.exists():
        return
    body = re.sub(r"<!--.*?-->", "", parse_sections(path.read_text()).get("Open questions", ""), flags=re.S)
    for line in body.splitlines():
        m = QUESTION.match(line)
        if not m:
            continue
        sec, text = m.group(1), m.group(2).strip()
        if text.lower().startswith("(deferred)"):
            continue
        short = text if len(text) <= 90 else text[:87] + "..."
        if only is None:
            f.append(Finding("warning", "facts", f"facts.md#{sec or 'piece'}", f"open question for the author: {short}"))
        elif sec == only:
            f.append(Finding("error", "facts", f"facts.md#{sec}", f"open question for the author: {short}"))


# ---------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("piece", type=Path)
    ap.add_argument("--section", help="check one section id only")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-vale", action="store_true")
    args = ap.parse_args()

    cfg = tomllib.loads((ROOT / "prose.toml").read_text())
    piece = args.piece.resolve()
    f: list[Finding] = []

    target = check_brief(piece, cfg, f)
    status, items = check_outline(piece, f)
    total = check_sections(piece, status, items, args.section, cfg, f)
    check_style(f)
    check_references(piece, f)
    check_facts(piece, args.section, f)
    if not args.no_vale:
        run_vale(piece, args.section, cfg, f)

    all_written = items and all((piece / "sections" / f"{it['id']}.md").exists() for it in items)
    if target and all_written and not args.section:
        if abs(total - target) > target * cfg["piece"]["total_tolerance"]:
            f.append(Finding("error", "budget", "piece", f"{total} words, target {target}"))

    errors = [x for x in f if x.level == "error"]
    if args.json:
        print(json.dumps({"pass": not errors, "words": total, "findings": [asdict(x) for x in f]}, indent=2))
    else:
        for x in sorted(f, key=lambda x: (x.level != "error", x.where)):
            print(f"{x.level.upper():7} {x.check:22} {x.where:34} {x.message}")
        verdict = "PASS" if not errors else "FAIL"
        print(f"\n{verdict}: {len(errors)} error(s), {len(f) - len(errors)} warning(s), {total} words checked")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
