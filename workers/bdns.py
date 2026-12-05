from __future__ import annotations

from datetime import date, datetime
from typing import Any, Literal

import httpx
from pydantic import BaseModel, Field

from workers.source_guard import SourceGuard, safe_text_slice
from workers.validators import validate_spanish_cif

BDNS_GRANTS_API = "https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda"

# Tabla de mapeo Kit Digital / Kit Consulting → tramo de plantilla (mapa de fuentes vivas)
KIT_CONVOCATORIAS: dict[str, dict[str, Any]] = {
    "612093": {
        "program": "kit_digital",
        "segment": "I",
        "employee_band": "10_49",
        "boe": "BOE-B-2022-6065",
        "boe_url": "https://www.boe.es/buscar/doc.php?id=BOE-B-2022-6065",
        "note": "Texto BDNS no incluye el rango; citar BOE",
    },
    "641795": {
        "program": "kit_digital",
        "segment": "II",
        "employee_band": "3_9",
        "boe": "BOE-B-2022-6065",
        "boe_url": "https://www.boe.es/buscar/doc.php?id=BOE-B-2022-6065",
        "note": "Texto BDNS sí incluye el rango 3-9",
    },
    "801180": {
        "program": "kit_digital",
        "segment_by_amount": {
            25000.0: ("IV", "50_99"),
            29000.0: ("V", "100_249"),
        },
        "boe": "BOE-B-2024-45269",
        "boe_url": "https://www.boe.es/buscar/doc.php?id=BOE-B-2024-45269",
        "note": "Máx. 25.000 Seg IV; 29.000 Seg V",
    },
    "750851": {
        "program": "kit_consulting",
        "segment_by_amount": {
            12000.0: ("A", "10_49"),
            18000.0: ("B", "50_99"),
            24000.0: ("C", "100_249"),
        },
        "boe": "BOE-B-2024-21892",
        "boe_url": "https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-21892",
        "note": "Máx. 12.000/18.000/24.000 (Seg C = 100-249)",
    },
}

BdnsSignalType = Literal["bdns_subvencion", "aval_ico_garantia", "subvencion_minimis"]


class BdnsError(RuntimeError):
    """Error explícito en la consulta BDNS."""


class BdnsConcession(BaseModel):
    cif: str
    signal_type: BdnsSignalType
    summary: str
    amount_eur: float | None = None
    equivalent_aid_eur: float | None = None
    instrumento: str
    convocatoria_id: str | None = None
    award_date: date | None = None
    employee_band: str | None = None
    employee_band_source: str | None = None
    source_url: str
    raw_payload: dict[str, Any] = Field(default_factory=dict)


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


def _as_float(value: Any) -> float | None:
    if value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def classify_instrumento(instrumento: str) -> BdnsSignalType:
    upper = (instrumento or "").upper()
    if upper.startswith("GARANT"):
        return "aval_ico_garantia"
    if upper.startswith("PRÉSTAMO") or upper.startswith("PRESTAMO"):
        return "subvencion_minimis"
    return "bdns_subvencion"


def aid_amount(instrumento: str, importe: float | None, ayuda_equivalente: float | None) -> float | None:
    """Regla del mapa: la cifra de ayuda es siempre ayudaEquivalente."""
    signal = classify_instrumento(instrumento)
    if signal in {"aval_ico_garantia", "subvencion_minimis"}:
        return ayuda_equivalente
    if (instrumento or "").upper().startswith("SUBVENCIÓN") or (instrumento or "").upper().startswith(
        "SUBVENCION"
    ):
        return ayuda_equivalente if ayuda_equivalente is not None else importe
    return ayuda_equivalente


def map_kit_employee_band(
    convocatoria_id: str | None,
    amount: float | None,
    convocatoria_text: str | None = None,
) -> tuple[str | None, str | None]:
    """Devuelve (employee_band, employee_band_source) citando BOE cuando aplica."""
    if not convocatoria_id:
        # Seg III y similares: el texto BDNS puede traer el rango
        text = (convocatoria_text or "").lower()
        if "segmento iii" in text or "0 y menos de 3" in text or "entre 0 y menos de 3" in text:
            return "0_2", "bdns_convocatoria_text"
        return None, None

    meta = KIT_CONVOCATORIAS.get(str(convocatoria_id))
    if not meta:
        text = (convocatoria_text or "").lower()
        if "segmento iii" in text or "entre 0 y menos de 3" in text:
            return "0_2", f"bdns_convocatoria_text:{convocatoria_id}"
        return None, None

    if "employee_band" in meta:
        band = meta["employee_band"]
        source = f"{meta['boe']} ({meta['boe_url']})"
        return band, source

    by_amount: dict[float, tuple[str, str]] = meta.get("segment_by_amount", {})
    if amount is None:
        return None, f"{meta['boe']} (importe ausente)"
    # Tolerancia de céntimos
    for expected, (_seg, band) in by_amount.items():
        if abs(amount - expected) < 0.01:
            return band, f"{meta['boe']} ({meta['boe_url']})"
    return None, f"{meta['boe']} (importe {amount} no mapeado)"


def parse_bdns_content(cif: str, content: list[dict[str, Any]], source_url: str) -> list[BdnsConcession]:
    results: list[BdnsConcession] = []
    for item in content:
        # beneficiario es string "NIF RAZÓN", nunca dict
        beneficiario = item.get("beneficiario")
        if beneficiario is not None and not isinstance(beneficiario, str):
            raise BdnsError(f"beneficiario debe ser str, recibido {type(beneficiario).__name__}")

        instrumento = str(item.get("instrumento") or "")
        importe = _as_float(item.get("importe"))
        ayuda_eq = _as_float(item.get("ayudaEquivalente"))
        conv_id = item.get("numeroConvocatoria")
        conv_text = item.get("convocatoria")
        amount = aid_amount(instrumento, importe, ayuda_eq)
        signal_type = classify_instrumento(instrumento)
        band, band_source = map_kit_employee_band(
            str(conv_id) if conv_id is not None else None,
            amount,
            str(conv_text) if conv_text else None,
        )
        summary_base = safe_text_slice(conv_text or instrumento or "Concesión BDNS", 140)
        results.append(
            BdnsConcession(
                cif=cif,
                signal_type=signal_type,
                summary=f"BDNS {signal_type}: {summary_base}",
                amount_eur=importe,
                equivalent_aid_eur=amount,
                instrumento=instrumento,
                convocatoria_id=str(conv_id) if conv_id is not None else None,
                award_date=_parse_iso_date(item.get("fechaConcesion")),
                employee_band=band,
                employee_band_source=band_source,
                source_url=source_url,
                raw_payload=item,
            )
        )
    return results


def fetch_bdns_grants(
    cif: str,
    timeout: float = 15.0,
    guard: SourceGuard | None = None,
    client: httpx.Client | None = None,
) -> list[BdnsConcession]:
    check = validate_spanish_cif(cif)
    if not check.is_valid or not check.normalized_cif:
        raise BdnsError(f"CIF inválido para consulta BDNS: {cif!r} ({check.reason})")

    norm_cif = check.normalized_cif
    page = 0
    page_size = 50
    all_items: list[dict[str, Any]] = []
    source_url = (
        f"{BDNS_GRANTS_API}?vpd=GE&page=0&pageSize={page_size}&nifCif={norm_cif}"
    )
    guard = guard or SourceGuard()
    owns_client = client is None
    http = client or httpx.Client(timeout=timeout, follow_redirects=True)

    try:
        while True:
            params = {"vpd": "GE", "page": page, "pageSize": page_size, "nifCif": norm_cif}
            url = BDNS_GRANTS_API
            guard.assert_allowed(url)
            try:
                resp = http.get(url, params=params, headers={"Accept": "application/json"})
            except httpx.HTTPError as exc:
                guard.record_failure(url, str(exc))
                raise BdnsError(f"Error de red BDNS para {norm_cif}: {exc}") from exc

            if resp.status_code != 200:
                guard.record_failure(url, f"HTTP {resp.status_code}")
                raise BdnsError(f"Error HTTP {resp.status_code} en BDNS para {norm_cif}")

            guard.record_success(url)
            payload = resp.json()
            if not isinstance(payload, dict):
                raise BdnsError("Respuesta BDNS no es un objeto JSON")

            total = int(payload.get("totalElements") or 0)
            content = payload.get("content") or []
            if not isinstance(content, list):
                raise BdnsError("content BDNS no es una lista")

            # totalElements == 0 es un hecho válido
            if total == 0:
                return []

            all_items.extend(content)
            if len(all_items) >= total or len(content) < page_size:
                break
            page += 1
    finally:
        if owns_client:
            http.close()

    return parse_bdns_content(norm_cif, all_items, source_url)
