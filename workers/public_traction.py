from __future__ import annotations

from datetime import date, datetime
from typing import Literal

import httpx
from pydantic import BaseModel, Field

from workers.validators import validate_spanish_cif

CAT_CONTRACTS_API = "https://analisi.transparenciacatalunya.cat/resource/hb6v-jcbf.json"
BDNS_GRANTS_API = "https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda"


class PublicTractionError(RuntimeError):
    """Error explícito en la consulta de contratación pública o BDNS."""


class TractionSignal(BaseModel):
    cif: str
    signal_type: Literal["contrato_publico", "bdns_subvencion"]
    summary: str
    amount_eur: float | None = None
    award_date: date | None = None
    source_url: str
    raw_payload: dict = Field(default_factory=dict)


def _parse_iso_date(value: str | None) -> date | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).date()
    except ValueError:
        return None


def fetch_catalunya_contracts(cif: str, timeout: float = 15.0) -> list[TractionSignal]:
    """Consulta adjudicaciones públicas en Catalunya por CIF del adjudicatario."""
    check = validate_spanish_cif(cif)
    if not check.is_valid or not check.normalized_cif:
        raise PublicTractionError(f"CIF inválido para consulta pública: {cif!r} ({check.reason})")

    norm_cif = check.normalized_cif
    params = {
        "$where": f"upper(cif_adjudicatari)='{norm_cif}'",
        "$order": "data_adjudicacio DESC",
        "$limit": 5,
    }

    with httpx.Client(timeout=timeout, follow_redirects=True) as client:
        resp = client.get(CAT_CONTRACTS_API, params=params, headers={"Accept": "application/json"})
        if resp.status_code != 200:
            raise PublicTractionError(f"Error HTTP {resp.status_code} en Dades Obertes Catalunya para {norm_cif}")
        rows = resp.json()

    signals: list[TractionSignal] = []
    for row in rows:
        organ = row.get("nom_organ") or row.get("departament_ens") or "Administración Pública"
        obj = row.get("objecte_contracte") or "Contrato público adjudicado"
        amount_raw = row.get("import_adjudicacio_amb_iva") or row.get("import_adjudicacio_sense_iva")
        amount = float(amount_raw) if amount_raw is not None else None
        award_dt = _parse_iso_date(row.get("data_adjudicacio"))

        signals.append(
            TractionSignal(
                cif=norm_cif,
                signal_type="contrato_publico",
                summary=f"Adjudicataria en {organ}: {obj[:140]}",
                amount_eur=amount,
                award_date=award_dt,
                source_url=f"https://contractes.cat/empresa/{norm_cif}",
                raw_payload=row,
            )
        )
    return signals


def fetch_bdns_grants(cif: str, timeout: float = 15.0) -> list[TractionSignal]:
    """Consulta concesiones en la BDNS por CIF."""
    check = validate_spanish_cif(cif)
    if not check.is_valid or not check.normalized_cif:
        raise PublicTractionError(f"CIF inválido para consulta BDNS: {cif!r} ({check.reason})")

    norm_cif = check.normalized_cif
    params = {"beneficiario": norm_cif, "page": 0, "pageSize": 5}

    with httpx.Client(timeout=timeout, follow_redirects=True) as client:
        resp = client.get(BDNS_GRANTS_API, params=params, headers={"Accept": "application/json"})
        if resp.status_code != 200:
            raise PublicTractionError(f"Error HTTP {resp.status_code} en BDNS para {norm_cif}")
        payload = resp.json()

    items = payload.get("content", []) if isinstance(payload, dict) else []
    signals: list[TractionSignal] = []
    for item in items:
        convocatoria = item.get("convocatoria") or item.get("descripcion") or "Subvención pública BDNS"
        amount_raw = item.get("importe")
        amount = float(amount_raw) if amount_raw is not None else None
        award_dt = _parse_iso_date(item.get("fechaConcesion"))

        signals.append(
            TractionSignal(
                cif=norm_cif,
                signal_type="bdns_subvencion",
                summary=f"Concesión BDNS: {str(convocatoria)[:140]}",
                amount_eur=amount,
                award_date=award_dt,
                source_url=f"https://www.infosubvenciones.es/bdnstrans/GE/es/concesiones?beneficiario={norm_cif}",
                raw_payload=item,
            )
        )
    return signals


def enrich_public_traction(cif: str) -> list[TractionSignal]:
    """Combina contratos públicos de Catalunya + subvenciones BDNS."""
    results: list[TractionSignal] = []
    results.extend(fetch_catalunya_contracts(cif))
    results.extend(fetch_bdns_grants(cif))
    return results


if __name__ == "__main__":
    import sys

    target_cif = sys.argv[1] if len(sys.argv) > 1 else "B58260472"  # Aldingás S.L. (auditoría Semana 0)
    found = enrich_public_traction(target_cif)
    print(f"CIF {target_cif} -> {len(found)} señales de tracción pública:")
    for s in found:
        print(f"  [{s.signal_type}] {s.award_date} | {s.amount_eur} EUR | {s.summary}")