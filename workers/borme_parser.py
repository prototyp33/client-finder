from __future__ import annotations

import re
import unicodedata
import xml.etree.ElementTree as ET
from datetime import date
from typing import Any, Literal

import httpx
from pydantic import BaseModel, Field

from workers.source_guard import is_pre_2009_borme_date

BOE_BORME_SUMMARY_URL = "https://www.boe.es/datosabiertos/api/borme/sumario/{yyyymmdd}"
BOE_BORME_XML_URL = "https://www.boe.es/diario_borme/xml.php?id={borme_id}"

BranchId = Literal["solfico", "5sentits"]
BormeSignalType = Literal[
    "borme_incumplimiento_cuentas",
    "borme_cambio_admin",
    "borme_ampliacion_capital",
    "borme_constitucion",
]

BRANCH_POSTAL_CODES: dict[BranchId, set[str]] = {
    "solfico": {"08800", "08810", "08812", "08870", "08880", "08720"},
    "5sentits": {"08750", "08980", "08754", "08620", "08780", "08970"},
}

BRANCH_MUNICIPALITIES: dict[BranchId, tuple[str, ...]] = {
    "solfico": (
        "VILANOVA I LA GELTRU",
        "VILANOVA Y LA GELTRU",
        "SITGES",
        "SANT PERE DE RIBES",
        "CUBELLES",
        "VILAFRANCA DEL PENEDES",
    ),
    "5sentits": (
        "MOLINS DE REI",
        "SANT FELIU DE LLOBREGAT",
        "EL PAPIOL",
        "SANT VICENC DELS HORTS",
        "PALLEJA",
        "SANT JOAN DESPI",
    ),
}

MUNICIPALITY_DEFAULT_CP: dict[str, str] = {
    "VILANOVA I LA GELTRU": "08800",
    "VILANOVA Y LA GELTRU": "08800",
    "SITGES": "08870",
    "SANT PERE DE RIBES": "08810",
    "CUBELLES": "08880",
    "VILAFRANCA DEL PENEDES": "08720",
    "MOLINS DE REI": "08750",
    "SANT FELIU DE LLOBREGAT": "08980",
    "EL PAPIOL": "08754",
    "SANT VICENC DELS HORTS": "08620",
    "PALLEJA": "08780",
    "SANT JOAN DESPI": "08970",
}

ACT_HEADER_RE = re.compile(r"^(\d{5,7})\s*-\s*(.+?)\.?\s*$")
POSTAL_CODE_RE = re.compile(r"\b(08\d{3})\b")
OFFICER_RE = re.compile(
    r"(?:Adm\.\s*(?:Unico|Solid\.|Mancom\.)|Apoderado|Consejero|Presidente|Liquidador)\s*:\s*([^.;]+)",
    re.IGNORECASE,
)


class BormeParserError(RuntimeError):
    """Error explícito cuando falla la descarga o cambia el formato del BORME."""


class BormeSignal(BaseModel):
    borme_id: str
    act_number: str
    publication_date: date
    branch_id: BranchId
    company_name: str
    normalized_name: str
    postal_code: str | None = None
    signal_types: list[BormeSignalType] = Field(min_length=1)
    officers: list[str] = Field(default_factory=list)
    source_url: str
    raw_text: str


def normalize_text(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text.upper())
    ascii_only = "".join(ch for ch in nfkd if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", ascii_only).strip()


def detect_branch_and_cp(raw_text: str) -> tuple[BranchId | None, str | None]:
    norm = normalize_text(raw_text)
    cps = POSTAL_CODE_RE.findall(norm)

    for cp in cps:
        for branch_id, valid_cps in BRANCH_POSTAL_CODES.items():
            if cp in valid_cps:
                return branch_id, cp

    for branch_id, municipalities in BRANCH_MUNICIPALITIES.items():
        for muni in municipalities:
            if muni in norm:
                return branch_id, cps[0] if cps else MUNICIPALITY_DEFAULT_CP.get(muni)

    return None, None


def detect_signals(raw_text: str) -> list[BormeSignalType]:
    norm = normalize_text(raw_text)
    signals: list[BormeSignalType] = []

    is_constitucion = "CONSTITUCION." in norm

    if (
        "INCUMPLIMIENTO DE LA OBLIGACION DE DEPOSITO" in norm
        or "CIERRE PROVISIONAL HOJA REGISTRAL" in norm
        or "FALTA DE DEPOSITO DE CUENTAS" in norm
    ):
        signals.append("borme_incumplimiento_cuentas")

    has_real_admin_change = any(
        kw in norm
        for kw in (
            "CESES/DIMISIONES.",
            "REVOCACIONES.",
            "REELECCIONES.",
            "CAMBIO DE ORGANO DE ADMINISTRACION",
        )
    ) or ("NOMBRAMIENTOS." in norm and not is_constitucion)

    if has_real_admin_change:
        signals.append("borme_cambio_admin")

    if "AMPLIACION DE CAPITAL." in norm:
        signals.append("borme_ampliacion_capital")

    if is_constitucion:
        signals.append("borme_constitucion")

    return signals


def extract_officers(raw_text: str) -> list[str]:
    found: list[str] = []
    for match in OFFICER_RE.findall(raw_text):
        for chunk in match.split(";"):
            cleaned = chunk.strip(" .:")
            if len(cleaned) >= 4 and cleaned not in found:
                found.append(cleaned)
    return found


def as_list(node: Any) -> list[Any]:
    """Normaliza polimorfismo dict | list del sumario BORME (diario/seccion/item)."""
    if node is None:
        return []
    if isinstance(node, list):
        return node
    return [node]


def _walk_json_for_barcelona_borme(node: Any) -> dict[str, str] | None:
    """Recorre el JSON del sumario buscando BORME-A-...-08 (Sección Primera Barcelona)."""
    if isinstance(node, dict):
        ident = str(node.get("identificador", ""))
        if ident.startswith("BORME-A-") and ident.endswith("-08"):
            url_xml = node.get("url_xml") or BOE_BORME_XML_URL.format(borme_id=ident)
            return {"borme_id": ident, "url_xml": str(url_xml)}
        for value in node.values():
            res = _walk_json_for_barcelona_borme(value)
            if res:
                return res
    elif isinstance(node, list):
        for item in node:
            res = _walk_json_for_barcelona_borme(item)
            if res:
                return res
    return None


def fetch_barcelona_borme_xml(target_date: date, timeout: float = 20.0) -> tuple[str, str, str]:
    """Descarga el sumario del día y el XML de la Sección Primera de Barcelona."""
    if is_pre_2009_borme_date(target_date.year):
        raise BormeParserError(
            f"bloqueado_pre_2009: BORME PDF/sumario anterior a 2009 no verificable "
            f"({target_date.isoformat()}); no reintentar (404 documentado)."
        )

    yyyymmdd = target_date.strftime("%Y%m%d")
    summary_url = BOE_BORME_SUMMARY_URL.format(yyyymmdd=yyyymmdd)

    with httpx.Client(timeout=timeout, follow_redirects=True) as client:
        resp = client.get(summary_url, headers={"Accept": "application/json"})
        if resp.status_code == 404:
            raise BormeParserError(f"No existe BORME publicado para la fecha {yyyymmdd} (festivo/fin de semana).")
        if resp.status_code != 200:
            raise BormeParserError(f"Error HTTP {resp.status_code} al consultar sumario BORME: {summary_url}")

        payload = resp.json()
        # Forzar recorrido polimórfico dict|list en data.sumario.diario / seccion / item
        bcn_entry = _walk_json_for_barcelona_borme(payload)

        if not bcn_entry:
            raise BormeParserError(f"No se encontró documento BORME-A-...-08 (Barcelona) en el sumario {yyyymmdd}.")

        borme_id = bcn_entry["borme_id"]
        xml_url = bcn_entry["url_xml"]
        xml_resp = client.get(xml_url, headers={"Accept": "application/xml"})
        if xml_resp.status_code != 200:
            raise BormeParserError(f"Error HTTP {xml_resp.status_code} al descargar XML {xml_url}")

        return borme_id, xml_url, xml_resp.text


def parse_borme_xml(
    xml_content: str,
    borme_id: str,
    publication_date: date,
    source_url: str,
) -> list[BormeSignal]:
    """Parsea el XML de un BORME provincial y devuelve solo los actos relevantes para Solfico y 5 Sentits."""
    try:
        root = ET.fromstring(xml_content)
    except ET.ParseError as exc:
        raise BormeParserError(f"XML inválido en {borme_id}: {exc}") from exc

    paragraphs = [
        "".join(p.itertext()).strip()
        for p in root.findall(".//texto//p")
        if "".join(p.itertext()).strip()
    ]
    if not paragraphs:
        raise BormeParserError(f"El XML {borme_id} no contiene párrafos en <texto>; posible cambio de esquema.")

    results: list[BormeSignal] = []
    current_act: str | None = None
    current_company: str | None = None
    current_lines: list[str] = []

    def flush_act() -> None:
        if not current_act or not current_company or not current_lines:
            return
        full_text = " ".join(current_lines)
        branch_id, cp = detect_branch_and_cp(full_text)
        if not branch_id:
            return
        signals = detect_signals(full_text)
        if not signals:
            return
        results.append(
            BormeSignal(
                borme_id=borme_id,
                act_number=current_act,
                publication_date=publication_date,
                branch_id=branch_id,
                company_name=current_company,
                normalized_name=normalize_text(current_company),
                postal_code=cp,
                signal_types=signals,
                officers=extract_officers(full_text),
                source_url=source_url,
                raw_text=full_text,
            )
        )

    for p in paragraphs:
        header = ACT_HEADER_RE.match(p)
        if header:
            flush_act()
            current_act = header.group(1)
            current_company = header.group(2).strip()
            current_lines = []
        elif current_act is not None:
            current_lines.append(p)

    flush_act()
    return results


def run_daily_borme(target_date: date) -> list[BormeSignal]:
    borme_id, xml_url, xml_text = fetch_barcelona_borme_xml(target_date)
    return parse_borme_xml(xml_text, borme_id=borme_id, publication_date=target_date, source_url=xml_url)


if __name__ == "__main__":
    import sys

    day = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date.today()
    signals = run_daily_borme(day)
    print(f"BORME {day.isoformat()} -> {len(signals)} señales relevantes detectadas:")
    for s in signals[:10]:
        print(f"  [{s.branch_id}] {s.company_name} | CP={s.postal_code} | {s.signal_types} | Admins={s.officers}")