"""Registry integrity + CLI smoke tests (pure stdlib, no network)."""

from __future__ import annotations

import json

import data
import report
import main as cli


def test_registry_nonempty():
    assert len(data.PROVIDERS) >= 20


def test_unique_names():
    names = [p.name for p in data.PROVIDERS]
    assert len(names) == len(set(names)), "duplicate names"


def test_every_entry_has_link_and_fields():
    for p in data.PROVIDERS:
        assert p.homepage.startswith("http"), f"{p.name} has no homepage"
        assert isinstance(p.category, data.Category)
        assert p.note.strip()


def test_report_generates_markdown():
    md = report.generate()
    assert md.startswith("<!-- AUTO-GENERATED")
    assert "# 🖥️ GPU & AI Cloud Directory" in md
    for label in {p.category.label for p in data.PROVIDERS}:
        assert f"### {label}" in md


def test_export_json_roundtrips():
    rows = [cli._to_dict(p) for p in data.PROVIDERS]
    back = json.loads(json.dumps(rows))
    assert len(back) == len(data.PROVIDERS)
    assert all("name" in r and "category" in r for r in back)


def test_cli_parser_builds():
    parser = cli.build_parser()
    ns = parser.parse_args(["list", "--serverless"])
    assert ns.func is cli.cmd_list and ns.serverless
    ns = parser.parse_args(["list", "--spot"])
    assert ns.spot
    ns = parser.parse_args(["search", "modal"])
    assert ns.func is cli.cmd_search
