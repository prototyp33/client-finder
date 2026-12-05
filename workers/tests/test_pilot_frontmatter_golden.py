"""Regresión: el parser real sobre docs/data/piloto_semana0 coincide con el golden set."""

from __future__ import annotations

from pathlib import Path

from workers.pilot_parse import build_pilot_payload
from workers.tests.fixtures.pilot_golden_set import ANCHORS, PILOT_ENTITIES

FICHA_DIR = Path(__file__).resolve().parents[2] / "docs" / "data" / "piloto_semana0"

TIER_1 = {
    "IDEAL TERMICA MODULAR SL",
    "CRIBILLES SL",
    "LLORILASER SL",
    "STRATENEX SL",
    "NOUCLIMA SL",
    "LIANA DECO LAB SL",
    "GESMAN SERVEIS DE MANTENIMENT SL",
}


def _expected_rows() -> dict[str, dict]:
    rows: dict[str, dict] = {}
    for raw in PILOT_ENTITIES.values():
        rows[raw["normalized_name"]] = raw
    for raw in ANCHORS:
        rows[raw["normalized_name"]] = raw
    return rows


def test_parser_matches_golden_set_key_results():
    payload = build_pilot_payload(FICHA_DIR)
    parsed = {e.normalized_name: e for e in payload.entities}
    expected = _expected_rows()

    assert set(parsed) == set(expected)
    assert len(parsed) == 18

    tier1_found = set()
    for name, raw in expected.items():
        ent = parsed[name]
        assert ent.branch_id == raw["branch_id"], name
        assert ent.cif == raw.get("cif"), name
        assert ent.cif_verification_status == raw["cif_verification_status"], name
        assert ent.network_role == raw.get("network_role", "prospect"), name

        if ent.network_role == "promoter_client":
            assert ent.service_fit == "descartar", name
            assert ent.priority_tier is None, name
            continue

        assert ent.service_fit == raw.get("service_fit"), name
        if name in TIER_1:
            assert ent.priority_tier == "tier_1", name
            tier1_found.add(name)

    assert tier1_found == TIER_1


def test_golden_set_is_not_an_ingest_dependency():
    parse_src = Path(__file__).resolve().parents[1] / "pilot_parse.py"
    ingest_src = Path(__file__).resolve().parents[1] / "pilot_ingest.py"
    for src in (parse_src, ingest_src):
        text = src.read_text(encoding="utf-8")
        assert "PILOT_ENTITIES" not in text
        assert "pilot_golden_set" not in text
        assert "pilot_catalog" not in text
