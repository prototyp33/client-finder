"""Un TargetEntityStub resuelve el grafo y no entra en el pipeline."""

from pathlib import Path

from workers.pilot_ingest import entity_ingest_decision
from workers.pilot_models import AdminMaturity, PilotEntity
from workers.pilot_parse import parse_ficha_file

FICHA_DIR = Path(__file__).resolve().parents[2] / "docs" / "data" / "piloto_semana0"


def _stub_from_gesman() -> PilotEntity:
    gesman = parse_ficha_file(FICHA_DIR / "gesman-2026-12-03.md")
    stub = next(
        rel.create_target_if_missing
        for rel in gesman.relationships
        if rel.create_target_if_missing is not None
    )
    return PilotEntity(
        branch_id=stub.branch_id,
        entity_type=stub.entity_type,
        network_role=stub.network_role,
        name=stub.name,
        normalized_name=stub.normalized_name,
        cif=stub.cif,
        cif_verification_status=stub.cif_verification_status,
        data_origin=stub.data_origin,
        location_label=stub.location_label,
        admin_maturity=AdminMaturity(),
    )


def test_graph_stub_is_not_classified_and_does_not_track_a_lead():
    target = _stub_from_gesman()
    assert target.normalized_name == "GESMAN FACILITY SERVICES SL"
    assert target.network_role == "prospect"

    service_fit, classification = entity_ingest_decision(target, graph_stub=True)

    assert service_fit is None
    assert classification is None


def test_investigated_prospect_still_gets_a_lead_classification():
    gesman = parse_ficha_file(FICHA_DIR / "gesman-2026-12-03.md")
    service_fit, classification = entity_ingest_decision(gesman, graph_stub=False)

    assert service_fit == "apoyo_especializado"
    assert classification is not None
    assert classification.priority_tier == "tier_1"
    assert classification.score_version == "v2_pilot"
