from __future__ import annotations

from pathlib import Path

from workers.pilot_ingest import SAMPLE_V2_WEIGHTS, entity_to_score_dict, write_dry_run
from workers.pilot_parse import build_pilot_payload, parse_ficha_file
from workers.scoring_engine import classify_pilot

FICHA_DIR = Path(__file__).resolve().parents[2] / "docs" / "data" / "piloto_semana0"


def _classify_from_payload_entity(ent):
    return classify_pilot(
        entity_to_score_dict(ent),
        [s.signal_type for s in ent.signals],
        SAMPLE_V2_WEIGHTS,
    )


def test_pilot_scoring_matrix():
    payload = build_pilot_payload(FICHA_DIR)
    by_name = {e.normalized_name: e for e in payload.entities}

    tier1 = {
        "IDEAL TERMICA MODULAR SL",
        "CRIBILLES SL",
        "LLORILASER SL",
        "STRATENEX SL",
        "NOUCLIMA SL",
        "LIANA DECO LAB SL",
        "GESMAN SERVEIS DE MANTENIMENT SL",
    }
    apoyo = {
        "VIUDA DE LAURO CLARIANA SL",
        "BIOCABLAN SL",
        "IBERTECNIC SL",
        "ORCROM METALL DETECTORS SL",
        "GESMAN SERVEIS DE MANTENIMENT SL",
    }
    cualificar = {
        "MATERIALES ELECTRONICOS INDUSTRIALES GAVA SL",
        "INERGIL INSTAL LACIONS SL",
    }

    results = {name: _classify_from_payload_entity(ent) for name, ent in by_name.items() if ent.network_role == "prospect"}

    for name in tier1:
        assert results[name].priority_tier == "tier_1", name
    for name in apoyo:
        assert results[name].service_fit == "apoyo_especializado", name
    for name in cualificar:
        assert results[name].service_fit == "cualificar", name
        assert results[name].priority_tier == "tier_3", name

    # Gesman: Tier 1 y apoyo a la vez
    assert results["GESMAN SERVEIS DE MANTENIMENT SL"].priority_tier == "tier_1"
    assert results["GESMAN SERVEIS DE MANTENIMENT SL"].service_fit == "apoyo_especializado"

    # Ideal Térmica: gestoría integral pese a PULL STRATEGY
    assert results["IDEAL TERMICA MODULAR SL"].service_fit == "gestoria_integral"

    max_t3 = max(results[n].priority_score for n in cualificar)
    min_t1 = min(results[n].priority_score for n in tier1)
    assert max_t3 < min_t1

    # Anclas vetadas
    for ent in payload.entities:
        if ent.network_role == "promoter_client":
            c = _classify_from_payload_entity(ent)
            assert c.service_fit == "descartar"
            assert c.priority_tier is None


def test_parse_liana_discrepant_cif_null(tmp_path: Path):
    ent = parse_ficha_file(FICHA_DIR / "liana-deco-lab-2026-12-03.md")
    assert not isinstance(ent, list)
    assert ent.cif is None
    assert ent.cif_verification_status == "discrepant"
    assert "cif_aviso" in ent.field_sources


def test_parse_anchors_without_murotech_cif():
    muro = parse_ficha_file(FICHA_DIR / "murotech-2026-12-03.md")
    assert muro.cif is None
    assert muro.cif_verification_status == "missing"
    buildings = parse_ficha_file(FICHA_DIR / "1978-buildings-2026-12-03.md")
    assert buildings.network_role == "promoter_client"
    assert any(r.relationship_type == "telefono_compartido" for r in buildings.relationships)
    assert any(r.relationship_type == "domicilio_compartido" for r in buildings.relationships)
    instain = parse_ficha_file(FICHA_DIR / "instain-systems-2026-12-03.md")
    assert instain.cif == "B66682196"
    assert instain.network_role == "promoter_client"


def test_dry_run_writes_validated_json(tmp_path: Path):
    payload = build_pilot_payload(FICHA_DIR)
    out = write_dry_run(payload, tmp_path / "pilot_payload.json")
    assert out.exists()
    text = out.read_text(encoding="utf-8")
    assert "IDEAL TERMICA MODULAR" in text
    assert "pilot_classification" in text
    assert len(payload.entities) >= 15
    assert len(payload.ecosystem_nodes) >= 4
