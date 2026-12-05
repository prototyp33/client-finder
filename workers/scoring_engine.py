from __future__ import annotations

import math
import os
from datetime import datetime, timezone
from typing import Any, Literal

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


ServiceFit = Literal[
    "gestoria_integral",
    "apoyo_especializado",
    "cualificar",
    "descartar",
]
PriorityTier = Literal["tier_1", "tier_2", "tier_3"]


class PilotClassification(BaseModel):
    priority_tier: PriorityTier | None
    priority_score: float = Field(ge=0.0, le=100.0)
    service_fit: ServiceFit
    score_version: str = "v2_pilot"
    reasons: list[str] = Field(default_factory=list)
    score_breakdown: dict[str, float] = Field(default_factory=dict)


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


def _signal_types(signals: list[SignalInput] | list[str]) -> set[str]:
    out: set[str] = set()
    for sig in signals:
        if isinstance(sig, str):
            out.add(sig)
        else:
            out.add(sig.signal_type)
    return out


def classify_service_fit(entity: dict[str, Any], signals: list[SignalInput] | list[str]) -> ServiceFit:
    """Encaje de servicio (eje independiente del tier)."""
    network_role = entity.get("network_role")
    if network_role in {"active_client", "promoter_client", "internal_team"}:
        return "descartar"

    admin = entity.get("admin_maturity") or {}
    if not isinstance(admin, dict):
        admin = {}
    band = admin.get("employee_band") or entity.get("employee_band")
    sigs = _signal_types(signals)

    activity_confirmed = bool(
        entity.get("activity_confirmed", True)
        or entity.get("has_primary_registry")
        or "contratacion_cataluna" in sigs
        or "bdns_subvencion" in sigs
        or "contrato_publico" in sigs
    )
    web_blocked = bool(entity.get("web_blocked"))
    zero_traction = bool(entity.get("zero_public_traction"))

    if band == "0_2":
        return "cualificar"
    if web_blocked and zero_traction and not activity_confirmed:
        return "cualificar"

    complexity = any(
        [
            admin.get("has_auditor"),
            admin.get("has_internal_accounting"),
            admin.get("has_internal_hr"),
            admin.get("has_dpd"),
            band in {"50_99", "100_249", "250_plus"},
            entity.get("declared_group"),
            entity.get("active_ecommerce"),
            entity.get("open_procedure_contracts", 0) and int(entity.get("open_procedure_contracts") or 0) > 0,
        ]
    )
    if complexity:
        return "apoyo_especializado"
    return "gestoria_integral"


def classify_priority_tier(
    entity: dict[str, Any],
    signals: list[SignalInput] | list[str],
    service_fit: ServiceFit,
) -> PriorityTier | None:
    if entity.get("network_role") in {"promoter_client", "internal_team", "active_client"}:
        return None
    if service_fit == "cualificar":
        return "tier_3"

    sigs = _signal_types(signals)
    admin = entity.get("admin_maturity") or {}
    band = (admin.get("employee_band") if isinstance(admin, dict) else None) or entity.get("employee_band")
    founded = entity.get("founded_year")
    minor_contracts = int(entity.get("minor_contract_count") or 0)
    open_contracts = int(entity.get("open_procedure_contracts") or 0)
    open_amount = float(entity.get("open_contracts_amount_eur") or 0.0)

    if "cambio_denominacion_control" in sigs:
        return "tier_1"
    # Relevo familiar / coop→SL: Tier 1 solo en gestoría integral (Cribilles, Llorilaser).
    # En apoyo_especializado (p.ej. Clariana con auditor/RRHH) queda Tier 2.
    if "relevo_grupo_familiar" in sigs and service_fit == "gestoria_integral":
        return "tier_1"
    if founded is not None and int(founded) >= 2023 and "compliance_web_roto" in sigs:
        return "tier_1"
    if minor_contracts >= 20 and band == "10_49" and service_fit == "gestoria_integral":
        return "tier_1"
    if band == "100_249" and open_contracts > 0 and open_amount > 1_000_000:
        return "tier_1"
    return "tier_2"


def classify_pilot(
    entity: dict[str, Any],
    signals: list[SignalInput] | list[str],
    weights: dict[str, WeightConfig],
    version: str = "v2_pilot",
) -> PilotClassification:
    """Doble eje: prioridad/intensidad (tier + score) y encaje de servicio."""
    if entity.get("network_role") in {"promoter_client", "internal_team", "active_client"}:
        return PilotClassification(
            priority_tier=None,
            priority_score=0.0,
            service_fit="descartar",
            score_version=version,
            reasons=["veto_network_role"],
            score_breakdown={"veto": 0.0},
        )

    service_fit = classify_service_fit(entity, signals)
    tier = classify_priority_tier(entity, signals, service_fit)
    sigs = _signal_types(signals)
    admin = entity.get("admin_maturity") or {}
    band = (admin.get("employee_band") if isinstance(admin, dict) else None) or entity.get("employee_band")
    breakdown: dict[str, float] = {}
    reasons: list[str] = [f"service_fit={service_fit}", f"tier={tier}"]

    def pts(key: str, factor: float = 1.0) -> float:
        cfg = weights.get(key)
        if not cfg:
            return 0.0
        return round(cfg.max_weight * factor, 2)

    if "cambio_denominacion_control" in sigs:
        breakdown["control_change"] = pts("control_change")
        reasons.append("cambio_denominacion_control")
    if "relevo_grupo_familiar" in sigs:
        breakdown["family_succession"] = pts("family_succession")
        reasons.append("relevo_grupo_familiar")
    if "compliance_web_roto" in sigs:
        breakdown["compliance_rot"] = pts("compliance_rot")
        reasons.append("compliance_web_roto")

    minor = int(entity.get("minor_contract_count") or 0)
    open_n = int(entity.get("open_procedure_contracts") or 0)
    if minor or open_n or "contratacion_cataluna" in sigs or "contrato_publico" in sigs:
        factor = 1.0 if (minor >= 20 or open_n > 0) else 0.5
        breakdown["public_contracts"] = pts("public_contracts", factor)
        reasons.append("public_contracts")

    if sigs & {"bdns_subvencion", "aval_ico_garantia", "subvencion_minimis"}:
        breakdown["grant_signal"] = pts("grant_signal")
        reasons.append("grant_signal")

    founded = entity.get("founded_year")
    if founded is not None and int(founded) >= 2023 and "compliance_web_roto" in sigs:
        breakdown["newco_compliance"] = pts("newco_compliance")
        reasons.append("newco_compliance")

    band_factor = {
        "0_2": 0.2,
        "3_9": 0.5,
        "10_49": 1.0,
        "50_99": 0.7,
        "100_249": 0.9,
        "250_plus": 0.4,
    }.get(str(band or ""), 0.3)
    breakdown["size_band_bonus"] = pts("size_band_bonus", band_factor)

    if service_fit == "apoyo_especializado":
        breakdown["service_complexity"] = pts("service_complexity")
        reasons.append("apoyo_especializado")

    total = max(0.0, min(100.0, round(sum(breakdown.values()), 2)))
    # Tier 3 no debe superar numéricamente a un Tier 1 típico: cap suave
    if tier == "tier_3":
        total = min(total, 35.0)

    return PilotClassification(
        priority_tier=tier,
        priority_score=total,
        service_fit=service_fit,
        score_version=version,
        reasons=reasons,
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