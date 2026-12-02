from __future__ import annotations

import math
import os
from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field

from workers.validators import validate_spanish_cif

TRIGGER_BASE_FACTORS: dict[str, float] = {
    "borme_incumplimiento_cuentas": 1.00,  # 22 / 22
    "empleo_administrativo": 20.0 / 22.0,  # 20 / 22
    "borme_cambio_admin": 18.0 / 22.0,     # 18 / 22
    "borme_ampliacion_capital": 14.0 / 22.0,
    "inbound_verifactu": 1.00,
    "expansion_digital": 12.0 / 22.0,
    "borme_constitucion": 8.0 / 22.0,
}

PUBLIC_TRACTION_SIGNALS = {"contrato_publico", "bdns_subvencion"}


class WeightConfig(BaseModel):
    feature_key: str
    max_weight: float
    decay_lambda: float = 0.0


class VerticalPrior(BaseModel):
    vertical_key: str
    is_vetoed: bool
    base_points: float


class SignalInput(BaseModel):
    signal_type: str
    detected_at: datetime


class ScoreResult(BaseModel):
    is_vetoed: bool
    score_total: float = Field(ge=0.0, le=100.0)
    score_version: str
    best_graph_degree: int | None = None
    score_breakdown: dict[str, float]


def _days_since(dt: datetime, now: datetime) -> float:
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    delta = (now - dt).total_seconds() / 86400.0
    return max(0.0, delta)


def compute_lead_score(
    entity: dict[str, Any],
    signals: list[SignalInput],
    best_graph_degree: int | None,
    weights: dict[str, WeightConfig],
    priors: dict[str, VerticalPrior],
    version: str = "v1_historical_prior",
    now: datetime | None = None,
) -> ScoreResult:
    """Calcula S(x) = V(x) * sum(w_i * f_i(x) * exp(-lambda_i * delta_t))."""
    ref_now = now or datetime.now(timezone.utc)

    # 0. Puerta de veto V(x)
    v_key = entity.get("vertical_key") or "generico_otros"
    prior = priors.get(v_key)
    is_client = entity.get("network_role") in {"active_client", "promoter_client", "internal_team"}
    if is_client or (prior is not None and prior.is_vetoed):
        return ScoreResult(
            is_vetoed=True,
            score_total=0.0,
            score_version=version,
            best_graph_degree=best_graph_degree,
            score_breakdown={"veto": 0.0},
        )

    breakdown: dict[str, float] = {}

    # w1: Señal de compra (Trigger) con decaimiento exponencial e^(-lambda * dt)
    w_trigger = weights["trigger_event"]
    best_trigger_pts = 0.0
    for sig in signals:
        if sig.signal_type in TRIGGER_BASE_FACTORS:
            factor = TRIGGER_BASE_FACTORS[sig.signal_type]
            decay = math.exp(-w_trigger.decay_lambda * _days_since(sig.detected_at, ref_now))
            pts = w_trigger.max_weight * factor * decay
            best_trigger_pts = max(best_trigger_pts, pts)
    breakdown["trigger_event"] = round(best_trigger_pts, 2)

    # w2: Distancia en grafo (G1=100%, G2=60%, G3=30%, frío=0%)
    w_graph = weights["graph_distance"]
    graph_map = {1: 1.0, 2: 0.6, 3: 0.3}
    breakdown["graph_distance"] = round(w_graph.max_weight * graph_map.get(best_graph_degree or 0, 0.0), 2)

    # w3: Vertical (WoE histórico)
    w_vert = weights["vertical_woe"]
    vert_pts = prior.base_points if prior else 8.0
    breakdown["vertical_woe"] = round(min(w_vert.max_weight, vert_pts), 2)

    # w4: Tamaño estimado (proxy LTV)
    w_size = weights["estimated_size"]
    size_map = {"medium_10_40": 1.0, "small_3_10": 0.75, "micro_1_2": 0.25, "large_40_plus": 0.25}
    breakdown["estimated_size"] = round(w_size.max_weight * size_map.get(entity.get("estimated_size") or "", 0.5), 2)

    # w5: Antigüedad societaria
    w_age = weights["company_age"]
    founded = entity.get("founded_year")
    if founded is None:
        age_factor = 0.5
    else:
        age = ref_now.year - int(founded)
        age_factor = 1.0 if age >= 3 else (0.5 if age >= 1 else 0.2)
    breakdown["company_age"] = round(w_age.max_weight * age_factor, 2)

    # w6: Madurez digital / VeriFactu
    w_dig = weights["digital_maturity"]
    dig_map = {"clasica_modernizable": 1.0, "alta_erp": 0.875, "tecnofobica": 0.0}
    breakdown["digital_maturity"] = round(w_dig.max_weight * dig_map.get(entity.get("digital_maturity") or "", 0.5), 2)

    # w7: Tracción pública (bonus asimétrico BDNS / PLACSP)
    w_pub = weights["public_traction"]
    best_pub_pts = 0.0
    for sig in signals:
        if sig.signal_type in PUBLIC_TRACTION_SIGNALS:
            decay = math.exp(-w_pub.decay_lambda * _days_since(sig.detected_at, ref_now))
            best_pub_pts = max(best_pub_pts, w_pub.max_weight * decay)
    breakdown["public_traction"] = round(best_pub_pts, 2)

    # w8: Accesibilidad operativa (CIF válido + contacto)
    w_acc = weights["accessibility"]
    has_valid_cif = bool(entity.get("cif") and validate_spanish_cif(entity["cif"]).is_valid)
    has_contact = bool(entity.get("contact_phone") or entity.get("contact_email"))
    acc_factor = 1.0 if (has_valid_cif and has_contact) else (0.5 if (has_valid_cif or has_contact) else 0.0)
    breakdown["accessibility"] = round(w_acc.max_weight * acc_factor, 2)

    total = max(0.0, min(100.0, round(sum(breakdown.values()), 2)))
    return ScoreResult(
        is_vetoed=False,
        score_total=total,
        score_version=version,
        best_graph_degree=best_graph_degree,
        score_breakdown=breakdown,
    )


def run_scoring_for_branch(branch_id: str, version: str = "v1_historical_prior") -> int:
    """Lee configuración y leads desde Supabase, recalcula scores y actualiza public.leads."""
    from dotenv import load_dotenv
    from supabase import create_client

    load_dotenv()
    url = os.environ.get("SUPABASE_URL") or os.environ["NEXT_PUBLIC_SUPABASE_URL"]
    key = os.environ.get("SUPABASE_SECRET_KEY") or os.environ["SUPABASE_SERVICE_ROLE_KEY"]
    sb = create_client(url, key)

    w_rows = (
        sb.table("scoring_weights")
        .select("feature_key,max_weight,decay_lambda")
        .eq("version", version)
        .eq("is_active", True)
        .execute()
        .data
    )
    weights = {r["feature_key"]: WeightConfig(**r) for r in w_rows}

    p_rows = sb.table("vertical_priors").select("vertical_key,is_vetoed,base_points").execute().data
    priors = {r["vertical_key"]: VerticalPrior(**r) for r in p_rows}

    leads_rows = (
        sb.table("leads")
        .select("id,entity_id,entities(*)")
        .eq("branch_id", branch_id)
        .execute()
        .data
    )

    updated = 0
    for lead in leads_rows:
        entity = lead["entities"]
        entity_id = lead["entity_id"]

        sig_rows = (
            sb.table("signals")
            .select("signal_type,detected_at")
            .eq("entity_id", entity_id)
            .eq("is_active", True)
            .execute()
            .data
        )
        signals = [SignalInput(**s) for s in sig_rows]

        paths = (
            sb.rpc(
                "find_warm_paths",
                {
                    "p_target_entity_id": entity_id,
                    "p_branch_id": branch_id,
                    "p_max_hops": 2,
                    "p_include_cross_branch": True,
                },
            )
            .execute()
            .data
        )
        best_degree = min((p["degree"] for p in paths), default=None) if paths else None

        res = compute_lead_score(
            entity=entity,
            signals=signals,
            best_graph_degree=best_degree,
            weights=weights,
            priors=priors,
            version=version,
        )

        sb.table("leads").update(
            {
                "is_vetoed": res.is_vetoed,
                "score_total": res.score_total,
                "score_version": res.score_version,
                "score_breakdown": res.score_breakdown,
                "best_graph_degree": res.best_graph_degree,
            }
        ).eq("id", lead["id"]).execute()
        updated += 1

    return updated


if __name__ == "__main__":
    import sys

    branch = sys.argv[1] if len(sys.argv) > 1 else "5sentits"
    count = run_scoring_for_branch(branch)
    print(f"Scoring v1 completado para '{branch}': {count} leads actualizados.")