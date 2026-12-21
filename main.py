"""GPU & AI Cloud Directory - CLI.

Search, filter, and export a curated registry of GPU/AI cloud providers, and
regenerate the README from it.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from __version__ import __version__
from data import PROVIDERS, Category, Provider


def _matches(p: Provider, query: str) -> bool:
    q = query.lower()
    hay = " ".join([p.name, p.category.value, p.note, " ".join(p.tags)]).lower()
    return q in hay


def _to_dict(p: Provider) -> dict:
    out = asdict(p)
    out["category"] = p.category.value
    out["tags"] = list(p.tags)
    return out


def _print_table(providers: list[Provider]) -> None:
    if not providers:
        print("No providers matched.")
        return
    width = max(len(p.name) for p in providers)
    for p in sorted(providers, key=lambda p: (p.category.value, p.name.lower())):
        flags = ("⚡" if p.serverless else " ") + ("💸" if p.spot else " ")
        print(f"{flags} {p.name.ljust(width)}  [{p.category.label}]")


def cmd_list(args: argparse.Namespace) -> int:
    providers = list(PROVIDERS)
    if args.category:
        providers = [p for p in providers if p.category.value == args.category]
    if args.serverless:
        providers = [p for p in providers if p.serverless]
    if args.spot:
        providers = [p for p in providers if p.spot]
    _print_table(providers)
    print(f"\n{len(providers)} provider(s).")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    providers = [p for p in PROVIDERS if _matches(p, args.query)]
    _print_table(providers)
    print(f"\n{len(providers)} match(es) for {args.query!r}.")
    return 0


def cmd_categories(_: argparse.Namespace) -> int:
    counts: dict[str, int] = {}
    for p in PROVIDERS:
        counts[p.category.label] = counts.get(p.category.label, 0) + 1
    width = max(len(k) for k in counts)
    for label in sorted(counts):
        print(f"{label.ljust(width)}  {counts[label]}")
    print(f"\n{len(counts)} categories, {len(PROVIDERS)} providers.")
    return 0


def cmd_stats(_: argparse.Namespace) -> int:
    serverless = sum(1 for p in PROVIDERS if p.serverless)
    spot = sum(1 for p in PROVIDERS if p.spot)
    print(f"providers:    {len(PROVIDERS)}")
    print(f"serverless:   {serverless}")
    print(f"spot/community: {spot}")
    print(f"categories:   {len({p.category for p in PROVIDERS})}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    rows = [_to_dict(p) for p in PROVIDERS]
    if args.format == "json":
        print(json.dumps(rows, indent=2))
    else:
        import csv
        cols = ["name", "category", "serverless", "spot", "homepage", "note"]
        w = csv.writer(sys.stdout)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(c, "") for c in cols])
    return 0


def cmd_generate(_: argparse.Namespace) -> int:
    from report import generate
    readme = Path(__file__).parent / "README.md"
    readme.write_text(generate() + "\n", encoding="utf-8")
    print(f"Wrote {readme} ({len(PROVIDERS)} providers).")
    return 0


def cmd_version(_: argparse.Namespace) -> int:
    print(f"ai-gpu-cloud-directory {__version__}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="gpu-dir", description="GPU & AI Cloud Directory CLI")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")

    pl = sub.add_parser("list", help="List providers")
    pl.add_argument("--category", choices=[c.value for c in Category])
    pl.add_argument("--serverless", action="store_true", help="Only serverless / pay-per-second platforms")
    pl.add_argument("--spot", action="store_true", help="Only providers with spot/community tiers")
    pl.set_defaults(func=cmd_list)

    ps = sub.add_parser("search", help="Search name/category/note/tags")
    ps.add_argument("query")
    ps.set_defaults(func=cmd_search)

    sub.add_parser("categories", help="List categories + counts").set_defaults(func=cmd_categories)
    sub.add_parser("stats", help="Registry statistics").set_defaults(func=cmd_stats)

    pe = sub.add_parser("export", help="Export the registry")
    pe.add_argument("--format", choices=["json", "csv"], default="json")
    pe.set_defaults(func=cmd_export)

    sub.add_parser("generate", help="Regenerate README.md").set_defaults(func=cmd_generate)
    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
