from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

from workers.pilot_models import AdminMaturity, PilotEntity, PilotPayload, ServiceFit
from workers.pilot_parse import DEFAULT_V2_WEIGHTS, FICHA_DIR, build_pilot_payload
from workers.scoring_engine import PilotClassification, classify_pilot

DEFAULT_DRY_RUN_PATH = Path(__file__).resolve().parents[1] / "cache" / "pilot_payload.json"
SAMPLE_V2_WEIGHTS = DEFAULT_V2_WEIGHTS


def entity_to_score_dict(entity: PilotEntity) -> dict[str, Any]:
    admin = entity.admin_maturity.model_dump()
    return {
        "network_role": entity.network_role,
        "cif": entity.cif,
        "admin_maturity": admin,
        "employee_band": admin.get("employee_band"),
        "founded_year": entity.founded_year,
        "activity_confirmed": entity.activity_confirmed,
        "web_blocked": entity.web_blocked,
        "has_primary_registry": entity.has_primary_registry,
        "zero_public_traction": entity.zero_public_traction,
        "declared_group": entity.declared_group,
        "active_ecommerce": entity.active_ecommerce,
        "minor_contract_count": entity.minor_contract_count,
        "open_procedure_contracts": entity.open_procedure_contracts,
        "open_contracts_amount_eur": entity.open_contracts_amount_eur,
    }


def enrich_payload_with_scoring(payload: PilotPayload) -> dict[str, Any]:
    data = payload.model_dump(mode="json")
    scored_entities = []
    for ent in payload.entities:
        classification = classify_pilot(
            entity_to_score_dict(ent),
            [s.signal_type for s in ent.signals],
            SAMPLE_V2_WEIGHTS,
        )
        row = ent.model_dump(mode="json")
        row["pilot_classification"] = classification.model_dump(mode="json")
        row["service_fit"] = classification.service_fit
        row["priority_tier"] = classification.priority_tier
        row["priority_score"] = classification.priority_score
        scored_entities.append(row)
    data["entities"] = scored_entities
    return data


def write_dry_run(payload: PilotPayload, output: Path) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    enriched = enrich_payload_with_scoring(payload)
    # Validación round-trip del payload base
    PilotPayload.model_validate(payload.model_dump())
    output.write_text(json.dumps(enriched, ensure_ascii=False, indent=2), encoding="utf-8")
    return output


def _supabase_client() -> Any:
    from supabase import create_client

    load_dotenv()
    url = os.environ.get("SUPABASE_URL") or os.environ.get("NEXT_PUBLIC_SUPABASE_URL")
    key = os.environ.get("SUPABASE_SECRET_KEY") or os.environ.get("SUPABASE_SERVICE_ROLE_KEY")
    if not url or not key:
        raise RuntimeError("Supabase no configurado: use --dry-run")
    return create_client(url, key)


def entity_ingest_decision(
    entity: PilotEntity, *, graph_stub: bool
) -> tuple[ServiceFit | None, PilotClassification | None]:
    """Un stub de grafo no se clasifica ni genera lead hasta tener ficha propia.

    Devuelve (service_fit, classification). classification es None cuando no hay lead.
    """
    if graph_stub:
        return None, None
    classification = classify_pilot(
        entity_to_score_dict(entity),
        [s.signal_type for s in entity.signals],
        SAMPLE_V2_WEIGHTS,
    )
    return classification.service_fit, classification


def _upsert_entity(sb: Any, entity: PilotEntity, *, graph_stub: bool = False) -> str:
    """Upsert por cif o por branch_id+normalized_name. No pisa vertical_key existente."""
    service_fit, classification = entity_ingest_decision(entity, graph_stub=graph_stub)

    row = {
        "branch_id": entity.branch_id,
        "entity_type": entity.entity_type,
        "network_role": entity.network_role,
        "name": entity.name,
        "normalized_name": entity.normalized_name,
        "cif": entity.cif,
        "cif_verification_status": entity.cif_verification_status,
        "founded_year": entity.founded_year,
        "estimated_size": entity.estimated_size,
        "postal_code": entity.postal_code,
        "location_label": entity.location_label,
        "website": entity.website,
        "contact_phone": entity.contact_phone,
        "contact_email": entity.contact_email,
        "data_origin": entity.data_origin,
        "service_fit": service_fit,
        "admin_maturity": entity.admin_maturity.model_dump(exclude_none=True),
        "field_sources": {k: v.model_dump() for k, v in entity.field_sources.items()},
        "commercial_angles": [a.model_dump() for a in entity.commercial_angles],
    }

    existing = None
    if entity.cif:
        existing = sb.table("entities").select("id,vertical_key").eq("cif", entity.cif).limit(1).execute().data
    if not existing:
        existing = (
            sb.table("entities")
            .select("id,vertical_key")
            .eq("branch_id", entity.branch_id)
            .eq("normalized_name", entity.normalized_name)
            .limit(1)
            .execute()
            .data
        )

    if existing:
        entity_id = existing[0]["id"]
        update = {k: v for k, v in row.items() if k not in {"branch_id", "entity_type"}}
        if existing[0].get("vertical_key"):
            update.pop("vertical_key", None)
        elif entity.vertical_key:
            update["vertical_key"] = entity.vertical_key
        sb.table("entities").update(update).eq("id", entity_id).execute()
    else:
        if entity.vertical_key:
            row["vertical_key"] = entity.vertical_key
        inserted = sb.table("entities").insert(row).execute().data
        entity_id = inserted[0]["id"]

    # Señales idempotentes
    for sig in entity.signals:
        sb.table("signals").upsert(
            {
                "branch_id": entity.branch_id,
                "entity_id": entity_id,
                "signal_type": sig.signal_type,
                "summary": sig.summary,
                "source_url": sig.source_url,
                "dedupe_key": sig.dedupe_key,
                "raw_payload": sig.raw_payload,
                "is_active": True,
            },
            on_conflict="entity_id,signal_type,dedupe_key",
        ).execute()

    # Lead solo para fichas investigadas. Un TargetEntityStub queda en entities
    # para resolver aristas y no entra en el pipeline.
    if classification is not None:
        lead_rows = sb.table("leads").select("id,status").eq("entity_id", entity_id).limit(1).execute().data
        lead_payload = {
            "branch_id": entity.branch_id,
            "entity_id": entity_id,
            "priority_tier": classification.priority_tier,
            "priority_score": classification.priority_score,
            "score_breakdown": classification.score_breakdown,
            "score_version": classification.score_version,
        }
        if lead_rows:
            sb.table("leads").update(lead_payload).eq("id", lead_rows[0]["id"]).execute()
        elif entity.network_role == "prospect":
            lead_payload["status"] = "enriquecido"
            sb.table("leads").insert(lead_payload).execute()

    return entity_id


def ingest_to_supabase(payload: PilotPayload) -> dict[str, int]:
    sb = _supabase_client()
    id_by_norm: dict[str, str] = {}

    # 1) Ecosistema primero (FK)
    for node in payload.ecosystem_nodes:
        eid = _upsert_entity(sb, node)
        id_by_norm[node.normalized_name] = eid

    # 2) Crear targets de relaciones si se piden
    for ent in payload.entities:
        for rel in ent.relationships:
            if rel.create_target_if_missing and rel.target_normalized_name not in id_by_norm:
                stub = rel.create_target_if_missing
                target = PilotEntity(
                    branch_id=stub.branch_id,
                    entity_type=stub.entity_type,
                    network_role=stub.network_role,
                    name=stub.name,
                    normalized_name=stub.normalized_name,
                    cif=stub.cif,
                    cif_verification_status=stub.cif_verification_status,
                    data_origin=stub.data_origin,
                    location_label=stub.location_label,
                    website=stub.website,
                    admin_maturity=AdminMaturity(),
                )
                id_by_norm[target.normalized_name] = _upsert_entity(
                    sb, target, graph_stub=True
                )

    # 3) Prospectos / anclas
    for ent in payload.entities:
        id_by_norm[ent.normalized_name] = _upsert_entity(sb, ent)

    # 4) Aristas
    edges = 0
    for ent in payload.entities:
        source_id = id_by_norm[ent.normalized_name]
        for rel in ent.relationships:
            target_id = id_by_norm.get(rel.target_normalized_name)
            if not target_id:
                continue
            sb.table("relationships").upsert(
                {
                    "branch_id": ent.branch_id,
                    "source_entity_id": source_id,
                    "target_entity_id": target_id,
                    "relationship_type": rel.relationship_type,
                    "layer": rel.layer,
                    "confidence_score": rel.confidence_score,
                    "public_source": rel.public_source,
                    "notes": rel.notes,
                    "verified_by_human": False,
                },
                on_conflict="source_entity_id,target_entity_id,relationship_type",
            ).execute()
            edges += 1

    return {
        "ecosystem": len(payload.ecosystem_nodes),
        "entities": len(payload.entities),
        "edges": edges,
    }


def main(argv: list[str] | None = None) -> int:
    load_dotenv()
    parser = argparse.ArgumentParser(description="Ingesta idempotente del piloto Semana 0")
    parser.add_argument("--dry-run", action="store_true", help="Exporta JSON validado sin Supabase")
    parser.add_argument("--output", type=Path, default=DEFAULT_DRY_RUN_PATH)
    parser.add_argument("--ficha-dir", type=Path, default=FICHA_DIR)
    args = parser.parse_args(argv)

    payload = build_pilot_payload(args.ficha_dir)

    if args.dry_run or not (
        os.environ.get("SUPABASE_URL")
        or os.environ.get("NEXT_PUBLIC_SUPABASE_URL")
    ):
        path = write_dry_run(payload, args.output)
        print(f"dry-run OK → {path} ({len(payload.entities)} entidades, {len(payload.ecosystem_nodes)} nodos ecosistema)")
        return 0

    stats = ingest_to_supabase(payload)
    print(f"ingest OK → {stats}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
