from __future__ import annotations

from datetime import date, datetime
from typing import Any

import httpx
from pydantic import BaseModel, Field

from workers.source_guard import SourceGuard, safe_text_slice
from workers.validators import validate_spanish_cif

SOCRATA_YBGG_DGI6 = "https://analisi.transparenciacatalunya.cat/resource/ybgg-dgi6.json"
PAGE_SIZE = 1000


class SocrataError(RuntimeError):
    """Error explícito en Open Data Generalitat (Socrata)."""


class CatalanContractAward(BaseModel):
    cif: str
    organ: str
    objecte: str
    procediment: str | None = None
    fase_publicacio: str | None = None
    expediente: str | None = None
    numero_lot: str | None = None
    amount_sense_iva: float
    award_date: date | None = None
    publication_url: str | None = None
    raw_payload: dict[str, Any] = Field(default_factory=dict)


class CatalanContractSummary(BaseModel):
    cif: str
    row_count: int
    total_amount_sense_iva: float
    open_procedure_count: int
    minor_contract_count: int
    awards: list[CatalanContractAward]
    source_url: str
    signal_type: str = "contratacion_cataluna"
    summary: str


def _parse_iso_date(value: str | None) -> date | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).date()
    except ValueError:
        try:
            return date.fromisoformat(value[:10])
        except ValueError:
            return None


def _as_float(value: Any) -> float:
    if value is None or value == "":
        return 0.0
    return float(value)


def parse_socrata_rows(cif: str, rows: list[dict[str, Any]]) -> CatalanContractSummary:
    awards: list[CatalanContractAward] = []
    open_count = 0
    minor_count = 0
    total = 0.0

    for row in rows:
        amount = _as_float(row.get("import_adjudicacio_sense"))
        total += amount
        procediment = row.get("procediment")
        proc_l = str(procediment or "").lower()
        if "menor" in proc_l:
            minor_count += 1
        elif "obert" in proc_l:
            open_count += 1

        awards.append(
            CatalanContractAward(
                cif=cif,
                organ=str(row.get("nom_organ") or "Administración"),
                objecte=safe_text_slice(row.get("objecte_contracte"), 200),
                procediment=str(procediment) if procediment is not None else None,
                fase_publicacio=(
                    str(row.get("fase_publicacio")) if row.get("fase_publicacio") is not None else None
                ),
                expediente=str(row.get("codi_expedient")) if row.get("codi_expedient") else None,
                numero_lot=str(row.get("numero_lot")) if row.get("numero_lot") not in (None, "") else None,
                amount_sense_iva=amount,
                award_date=_parse_iso_date(row.get("data_adjudicacio_contracte")),
                publication_url=row.get("enllac_publicacio"),
                raw_payload=row,
            )
        )

    source_url = (
        f"{SOCRATA_YBGG_DGI6}?$where=identificacio_adjudicatari like '%{cif}%'"
        f"&$limit={PAGE_SIZE}&$offset=0&$order=data_adjudicacio_contracte"
    )
    summary = (
        f"Socrata ybgg-dgi6: {len(awards)} adjudicaciones, "
        f"{round(total, 2)} EUR sin IVA (consulta por NIF)"
    )
    return CatalanContractSummary(
        cif=cif,
        row_count=len(awards),
        total_amount_sense_iva=round(total, 2),
        open_procedure_count=open_count,
        minor_contract_count=minor_count,
        awards=awards,
        source_url=source_url,
        summary=summary,
    )


def fetch_catalunya_contracts_by_nif(
    cif: str,
    timeout: float = 20.0,
    guard: SourceGuard | None = None,
    client: httpx.Client | None = None,
) -> CatalanContractSummary:
    """Consulta estricta por NIF. Nunca por denominación (trampas Gesman/Nouclima)."""
    check = validate_spanish_cif(cif)
    if not check.is_valid or not check.normalized_cif:
        raise SocrataError(f"CIF inválido para Socrata: {cif!r} ({check.reason})")

    norm_cif = check.normalized_cif
    guard = guard or SourceGuard()
    owns_client = client is None
    http = client or httpx.Client(timeout=timeout, follow_redirects=True)
    all_rows: list[dict[str, Any]] = []
    offset = 0

    try:
        while True:
            params = {
                "$where": f"identificacio_adjudicatari like '%{norm_cif}%'",
                "$limit": PAGE_SIZE,
                "$offset": offset,
                "$order": "data_adjudicacio_contracte",
            }
            guard.assert_allowed(SOCRATA_YBGG_DGI6)
            try:
                resp = http.get(
                    SOCRATA_YBGG_DGI6,
                    params=params,
                    headers={"Accept": "application/json"},
                )
            except httpx.HTTPError as exc:
                guard.record_failure(SOCRATA_YBGG_DGI6, str(exc))
                raise SocrataError(f"Error de red Socrata para {norm_cif}: {exc}") from exc

            if resp.status_code != 200:
                guard.record_failure(SOCRATA_YBGG_DGI6, f"HTTP {resp.status_code}")
                raise SocrataError(f"Error HTTP {resp.status_code} en ybgg-dgi6 para {norm_cif}")

            guard.record_success(SOCRATA_YBGG_DGI6)
            rows = resp.json()
            if not isinstance(rows, list):
                raise SocrataError("Respuesta Socrata no es una lista")

            # 0 filas es hecho válido
            all_rows.extend(rows)
            if len(rows) < PAGE_SIZE:
                break
            offset += PAGE_SIZE
    finally:
        if owns_client:
            http.close()

    return parse_socrata_rows(norm_cif, all_rows)
