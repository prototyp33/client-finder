from __future__ import annotations

import json
import re
from typing import Any

import httpx
from pydantic import BaseModel, Field

from workers.source_guard import SourceGuard

TED_SEARCH_URL = "https://api.ted.europa.eu/v3/notices/search"

TED_FIELDS: list[str] = [
    "publication-number",
    "notice-title",
    "publication-date",
    "organisation-name-tenderer",
    "buyer-name",
    "winner-name",
    "estimated-value-lot",
    "winner-identifier",
    "organisation-identifier-tenderer",
    "identifier-lot",
    "tender-lot-identifier",
    "tender-value",
]

# Siglas / topónimos cortos: trampa Aldingen (FT~"ALDINGAS" → 146 avisos ajenos)
SHORT_FT_TOKEN_RE = re.compile(r"^[A-ZÁÉÍÓÚÜÑ]{1,10}$")


class TedError(RuntimeError):
    """Error explícito en TED API v3."""


class TedLotAward(BaseModel):
    publication_number: str
    lot_id: str | None = None
    winner_name: str | None = None
    winner_identifier: str | None = None
    tender_value: float | None = None
    raw_index: int


class TedSearchResult(BaseModel):
    query: str
    total_notice_count: int
    notices: list[dict[str, Any]] = Field(default_factory=list)
    lot_awards: list[TedLotAward] = Field(default_factory=list)
    request_body: dict[str, Any]


def build_ted_body(
    query: str,
    *,
    limit: int = 50,
    page: int = 1,
    fields: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "query": query,
        "fields": list(fields or TED_FIELDS),
        "limit": limit,
        "page": page,
    }


def assert_ft_query_allowed(query: str) -> None:
    """Prohíbe FT~ con siglas/topónimos cortos (trampa Aldingen)."""
    for match in re.finditer(r'FT~"([^"]+)"', query):
        token = match.group(1).strip()
        # NIF español completo permitido
        if re.fullmatch(r"[ABCDEFGHJKLMNPQRSUVW]\d{7}[0-9A-J]", token.upper()):
            continue
        if SHORT_FT_TOKEN_RE.fullmatch(token.upper().replace(" ", "")) and len(token) <= 10:
            raise TedError(
                f'Prohibido FT~ con token corto/sigla {token!r}: trampa Aldingen. '
                'Usar razón social completa, winner-name~ o FT~"{NIF}".'
            )


def _lang_value(value: Any) -> str | None:
    if value is None:
        return None
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        for key in ("spa", "eng", "cat", "fra", "deu"):
            if key in value:
                inner = value[key]
                if isinstance(inner, list) and inner:
                    return str(inner[0])
                if isinstance(inner, str):
                    return inner
        for inner in value.values():
            if isinstance(inner, list) and inner:
                return str(inner[0])
            if isinstance(inner, str):
                return inner
    if isinstance(value, list) and value:
        return _lang_value(value[0])
    return str(value)


def _as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def _as_float(value: Any) -> float | None:
    if value is None or value == "":
        return None
    if isinstance(value, dict):
        # a veces {amount, currency}
        for key in ("amount", "value", "spa"):
            if key in value:
                return _as_float(value[key])
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def align_multilot_awards(notice: dict[str, Any]) -> list[TedLotAward]:
    """Alinea arrays paralelos winner-name / winner-identifier / identifier-lot / tender-value."""
    pub = str(notice.get("publication-number") or notice.get("publicationNumber") or "")
    winners = _as_list(notice.get("winner-name"))
    identifiers = _as_list(notice.get("winner-identifier"))
    lots = _as_list(notice.get("identifier-lot")) or _as_list(notice.get("tender-lot-identifier"))
    values = _as_list(notice.get("tender-value"))
    n = max(len(winners), len(identifiers), len(lots), len(values), 1 if winners or identifiers else 0)
    awards: list[TedLotAward] = []
    for i in range(n):
        awards.append(
            TedLotAward(
                publication_number=pub,
                lot_id=_lang_value(lots[i]) if i < len(lots) else None,
                winner_name=_lang_value(winners[i]) if i < len(winners) else None,
                winner_identifier=_lang_value(identifiers[i]) if i < len(identifiers) else None,
                tender_value=_as_float(values[i]) if i < len(values) else None,
                raw_index=i,
            )
        )
    return awards


def awards_for_cif(lot_awards: list[TedLotAward], cif: str) -> list[TedLotAward]:
    target = cif.upper().replace("-", "").replace(" ", "")
    return [
        a
        for a in lot_awards
        if a.winner_identifier and target in a.winner_identifier.upper().replace("-", "").replace(" ", "")
    ]


def search_ted_notices(
    query: str,
    *,
    limit: int = 50,
    page: int = 1,
    timeout: float = 20.0,
    guard: SourceGuard | None = None,
    client: httpx.Client | None = None,
) -> TedSearchResult:
    assert_ft_query_allowed(query)
    body = build_ted_body(query, limit=limit, page=page)
    # Body serializado explícitamente (no curl -d interpolado)
    serialized = json.dumps(body)
    guard = guard or SourceGuard()
    owns_client = client is None
    http = client or httpx.Client(timeout=timeout, follow_redirects=True)

    try:
        guard.assert_allowed(TED_SEARCH_URL)
        try:
            resp = http.post(
                TED_SEARCH_URL,
                content=serialized,
                headers={"Content-Type": "application/json", "Accept": "application/json"},
            )
        except httpx.HTTPError as exc:
            guard.record_failure(TED_SEARCH_URL, str(exc))
            raise TedError(f"Error de red TED: {exc}") from exc

        if resp.status_code != 200:
            guard.record_failure(TED_SEARCH_URL, f"HTTP {resp.status_code}")
            raise TedError(f"Error HTTP {resp.status_code} en TED API v3")

        guard.record_success(TED_SEARCH_URL)
        payload = resp.json()
        notices = payload.get("notices") or []
        if not isinstance(notices, list):
            raise TedError("notices TED no es una lista")

        lot_awards: list[TedLotAward] = []
        for notice in notices:
            if isinstance(notice, dict):
                lot_awards.extend(align_multilot_awards(notice))

        return TedSearchResult(
            query=query,
            total_notice_count=int(payload.get("totalNoticeCount") or 0),
            notices=notices,
            lot_awards=lot_awards,
            request_body=json.loads(serialized),
        )
    finally:
        if owns_client:
            http.close()
