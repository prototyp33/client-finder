from __future__ import annotations

from typing import Any, Literal

from pydantic import BaseModel, Field

from workers.bdns import BdnsConcession
from workers.bdns import fetch_bdns_grants as fetch_bdns_concessions
from workers.socrata_catalunya import CatalanContractSummary, fetch_catalunya_contracts_by_nif
from workers.validators import validate_spanish_cif

PublicSignalType = Literal[
    "contrato_publico",
    "bdns_subvencion",
    "contratacion_cataluna",
    "aval_ico_garantia",
    "subvencion_minimis",
]


class PublicTractionError(RuntimeError):
    """Error explícito en la consulta de contratación pública o BDNS."""


class TractionSignal(BaseModel):
    cif: str
    signal_type: PublicSignalType
    summary: str
    amount_eur: float | None = None
    award_date: Any = None
    source_url: str
    raw_payload: dict = Field(default_factory=dict)


def fetch_catalunya_contracts(cif: str, timeout: float = 15.0) -> list[TractionSignal]:
    """Fachada: Socrata ybgg-dgi6 por NIF (mapa de fuentes vivas)."""
    check = validate_spanish_cif(cif)
    if not check.is_valid or not check.normalized_cif:
        raise PublicTractionError(f"CIF inválido para consulta pública: {cif!r} ({check.reason})")

    try:
        summary: CatalanContractSummary = fetch_catalunya_contracts_by_nif(cif, timeout=timeout)
    except Exception as exc:  # noqa: BLE001 — rewrap toward PublicTractionError
        raise PublicTractionError(str(exc)) from exc

    if summary.row_count == 0:
        return []

    return [
        TractionSignal(
            cif=summary.cif,
            signal_type="contratacion_cataluna",
            summary=summary.summary,
            amount_eur=summary.total_amount_sense_iva,
            award_date=None,
            source_url=summary.source_url,
            raw_payload={
                "row_count": summary.row_count,
                "open_procedure_count": summary.open_procedure_count,
                "minor_contract_count": summary.minor_contract_count,
            },
        )
    ]


def fetch_bdns_grants(cif: str, timeout: float = 15.0) -> list[TractionSignal]:
    check = validate_spanish_cif(cif)
    if not check.is_valid or not check.normalized_cif:
        raise PublicTractionError(f"CIF inválido para consulta BDNS: {cif!r} ({check.reason})")

    try:
        concessions: list[BdnsConcession] = fetch_bdns_concessions(cif, timeout=timeout)
    except Exception as exc:  # noqa: BLE001
        raise PublicTractionError(str(exc)) from exc

    return [
        TractionSignal(
            cif=item.cif,
            signal_type=item.signal_type,
            summary=item.summary,
            amount_eur=item.equivalent_aid_eur,
            award_date=item.award_date,
            source_url=item.source_url,
            raw_payload=item.raw_payload,
        )
        for item in concessions
    ]


def enrich_public_traction(cif: str) -> list[TractionSignal]:
    """Combina contratos públicos de Catalunya (Socrata) + subvenciones BDNS."""
    results: list[TractionSignal] = []
    results.extend(fetch_catalunya_contracts(cif))
    results.extend(fetch_bdns_grants(cif))
    return results


if __name__ == "__main__":
    import sys

    target_cif = sys.argv[1] if len(sys.argv) > 1 else "B58260472"
    found = enrich_public_traction(target_cif)
    print(f"CIF {target_cif} -> {len(found)} señales de tracción pública:")
    for s in found:
        print(f"  [{s.signal_type}] {s.award_date} | {s.amount_eur} EUR | {s.summary}")
