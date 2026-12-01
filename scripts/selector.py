#!/usr/bin/env python3
"""Root selector: pick the global attack strategies (roots) for the first split of a problem.

Reads roots.tsv next to this file. Classifies the problem's shape, lists every root whose
shape tags meet it, ranks by prior x cost factor, and returns the top N as tree seeds.

Commands
  select   --problem TEXT | --file PATH  [--tags a,b] [--exclude ID,..] [--top 6] [--json]
  add      --id ID --name NAME --shape-tags a,b --applies-when TEXT --first-split TEXT
           [--cheap-test T] [--blocker T] [--cost 3] [--lean-template T] [--outcome TEXT]
  outcome  --id ID --problem P --result win|partial|dead|open [--note TEXT]
  shapes   --problem TEXT | --file PATH

Python API: classify(text) -> list[str]; select(text, tags=None, exclude=(), top=6) -> list[dict].
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
TSV = HERE.parent / "references" / "roots.tsv"

COLUMNS = [
    "id", "name", "family", "applies_when", "shape_tags", "first_split", "cheap_test",
    "blocker", "cost", "examples", "first_move", "prior", "shape_priors", "prior_basis", "lean_template",
    "sources", "origin", "tries", "wins", "outcomes",
]

# Shape classifier: tag -> regex over the lower-cased statement.
SHAPE_RULES: dict[str, str] = {
    "exist-infinite": r"\binfinite(ly)?\b|natural numbers|\bℕ|\bevery (?:infinite )?sequence|\ball (?:large )?n\b|for all n",
    "colouring": r"colou?r|monochromatic|partition(?:ed)? (?:of |into )|ramsey|\b\d+-colou?r",
    "density": r"densit|largest subset|subset of \{1|\br_?\d*\(n\)|positive proportion|\bdense\b",
    "extremal": r"\bmaxim|\bminim|largest|smallest|at most|at least|\bf\(n\)|extremal|threshold|how many",
    "asymptotic": r"asymptot|o\(1\)|\bexponent|\bgrowth|\blog\b|\\log|≍|\bθ\(|\bomega\(|\bn\^\{?[\d/.]|limit",
    "additive": r"arithmetic progression|\b\d?-?aps?\b|\bk-ap|sumset|sidon|sum-free|a\s*\+\s*a|additive|\b3-term|\bk-term",
    "multiplicative": r"prime|divisor|divides|binomial|\bgcd|\blcm|multiplicative|squarefree|totient|factorial",
    "graph": r"graph|vertex|vertices|\bedges?\b|clique|chromatic|\bk_\{?\d|tournament|matching",
    "geometry": r"\bpoints?\b|plane|distance|convex|circle|incidence|polygon|euclidean|\br\^\d|lattice point",
    "order": r"permut|ordering|\bordered\b|sequence|monotone|increasing|decreasing|rearrang|\bposet",
    "finite-check": r"small cases|known for|true for|checked|for n\s*[≤<=]|\b[rnk]\s*=\s*\d|computer",
    "analytic": r"converg|\bseries\b|sum of 1/|∑|integral|analytic|\breal\b|complex",
    "yes-no": r"^\s*(?:is|are|can|does|do|must|will|should)\b|\?\s*$",
}

COST_FACTOR = {1: 1.0, 2: 0.85, 3: 0.7, 4: 0.55, 5: 0.4}
OWN_RECORD_WEIGHT = 5.0  # history prior counts as this many pseudo-tries
POOL_ALPHA = 4.0  # shrink pooled shape evidence toward the base prior


def now_local() -> str:
    return datetime.now().astimezone().isoformat(timespec="minutes")


def load(path: Path | None = None) -> list[dict]:
    path = path or TSV
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def save(rows: list[dict], path: Path | None = None) -> None:
    path = path or TSV
    tmp = path.with_suffix(".tsv.tmp")
    with tmp.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, delimiter="\t", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: (r.get(k) or "").replace("\t", " ").replace("\n", " ") for k in COLUMNS})
    tmp.replace(path)


def classify(text: str) -> list[str]:
    t = text.lower()
    return [tag for tag, rx in SHAPE_RULES.items() if re.search(rx, t, re.M)]


def _f(x: str, default: float = 0.0) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return default


def effective_prior(row: dict, shapes: list[str]) -> float:
    """History prior pooled over the problem's shapes, blended with our own tries and wins.

    shape_priors holds shape:credit:n (credit = starting-move credit among n solves of that shape).
    Pooled prior = (sum credit + ALPHA * base) / (sum n + ALPHA) over the shapes the problem has.
    """
    base = _f(row.get("prior"), 0.01)
    credit = n = 0.0
    legacy = []
    for part in (row.get("shape_priors") or "").split(","):
        bits = part.strip().split(":")
        if len(bits) == 3 and bits[0] in shapes:
            credit += _f(bits[1]); n += _f(bits[2])
        elif len(bits) == 2 and bits[0] in shapes:
            legacy.append(_f(bits[1], base))
    if n:
        p = (credit + POOL_ALPHA * base) / (n + POOL_ALPHA)
    else:
        p = max(legacy) if legacy else base
    tries, wins = _f(row.get("tries")), _f(row.get("wins"))
    return (p * OWN_RECORD_WEIGHT + wins) / (OWN_RECORD_WEIGHT + tries)


def score(row: dict, shapes: list[str]) -> tuple[float, list[str]]:
    tags = {t.strip() for t in (row.get("shape_tags") or "").split(",") if t.strip()}
    meet = [s for s in shapes if s in tags]
    if not meet and "any" in tags and shapes:
        return effective_prior(row, shapes) * COST_FACTOR.get(int(_f(row.get("cost"), 3)), 0.7), ["any"]
    if not meet:
        return 0.0, []
    breadth = 1.0 + 0.15 * (len(meet) - 1)  # more shapes met = better fit
    cost = COST_FACTOR.get(int(_f(row.get("cost"), 3)), 0.7)
    return effective_prior(row, shapes) * breadth * cost, meet


def select(text: str, tags: list[str] | None = None, exclude=(), top: int = 6,
           rows: list[dict] | None = None) -> list[dict]:
    shapes = list(tags) if tags else classify(text)
    rows = rows if rows is not None else load()
    ex = {e.strip().upper() for e in exclude if e.strip()}
    ranked = []
    for r in rows:
        if r["id"].upper() in ex:
            continue
        s, meet = score(r, shapes)
        if s > 0:
            ranked.append({
                "rank": 0, "id": r["id"], "name": r["name"], "score": round(s, 4),
                "prior": round(effective_prior(r, shapes), 4), "cost": r.get("cost"),
                "shapes_met": meet, "first_split": r.get("first_split", ""),
                "cheap_test": r.get("cheap_test", ""), "blocker": r.get("blocker", ""),
                "lean_template": r.get("lean_template", ""),
            })
    ranked.sort(key=lambda d: (-d["score"], d["id"]))
    for i, d in enumerate(ranked, 1):
        d["rank"] = i
    return ranked[:top] if top else ranked


def cmd_select(a) -> int:
    text = Path(a.file).read_text(encoding="utf-8") if a.file else (a.problem or "")
    tags = [t for t in (a.tags or "").split(",") if t] or None
    out = select(text, tags, (a.exclude or "").split(","), a.top)
    shapes = tags or classify(text)
    if a.json:
        print(json.dumps({"shapes": shapes, "roots": out}, ensure_ascii=False, indent=1))
    else:
        print("shapes:", ",".join(shapes))
        for d in out:
            print(f"{d['rank']:>2}  {d['id']:<16} score {d['score']:.3f}  prior {d['prior']:.3f}  cost {d['cost']}  {d['name']}")
    return 0 if out else 1


def cmd_add(a) -> int:
    rows = load()
    if any(r["id"].upper() == a.id.upper() for r in rows):
        print(f"exists: {a.id}; use outcome", file=sys.stderr)
        return 2
    rows.append({
        "id": a.id.upper(), "name": a.name, "family": "reframer", "applies_when": a.applies_when,
        "shape_tags": a.shape_tags, "first_split": a.first_split, "cheap_test": a.cheap_test or "",
        "blocker": a.blocker or "", "cost": str(a.cost), "examples": "", "prior": "0.02",
        "shape_priors": "", "prior_basis": "new root, no history", "lean_template": a.lean_template or "GAP",
        "sources": "", "origin": f"reframer {now_local()}", "tries": "0", "wins": "0",
        "outcomes": a.outcome or "",
    })
    save(rows)
    print(f"added {a.id.upper()}")
    return 0


def cmd_outcome(a) -> int:
    rows = load()
    for r in rows:
        if r["id"].upper() == a.id.upper():
            if a.result != "open":
                r["tries"] = str(int(_f(r.get("tries"))) + 1)
            r["wins"] = str(_f(r.get("wins")) + {"win": 1.0, "partial": 0.5}.get(a.result, 0.0)).rstrip("0").rstrip(".")
            note = f"{a.problem}:{a.result}" + (f" ({a.note})" if a.note else "") + f" {now_local()}"
            r["outcomes"] = "; ".join(x for x in [r.get("outcomes", ""), note] if x)
            save(rows)
            print(f"{r['id']}: tries {r['tries']} wins {r['wins']}")
            return 0
    print(f"unknown root: {a.id}", file=sys.stderr)
    return 2


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("select")
    s.add_argument("--problem"); s.add_argument("--file"); s.add_argument("--tags")
    s.add_argument("--exclude"); s.add_argument("--top", type=int, default=6); s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_select)
    sh = sub.add_parser("shapes")
    sh.add_argument("--problem"); sh.add_argument("--file")
    sh.set_defaults(fn=lambda a: print(",".join(classify(Path(a.file).read_text() if a.file else a.problem or ""))) or 0)
    ad = sub.add_parser("add")
    for f in ("--id", "--name", "--shape-tags", "--applies-when", "--first-split"):
        ad.add_argument(f, required=True)
    for f in ("--cheap-test", "--blocker", "--lean-template", "--outcome"):
        ad.add_argument(f)
    ad.add_argument("--cost", type=int, default=3)
    ad.set_defaults(fn=cmd_add)
    o = sub.add_parser("outcome")
    o.add_argument("--id", required=True); o.add_argument("--problem", required=True)
    o.add_argument("--result", required=True, choices=["win", "partial", "dead", "open"]); o.add_argument("--note")
    o.set_defaults(fn=cmd_outcome)
    a = p.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
