from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import yaml
from pydantic import ValidationError

from workers.pilot_models import (
    CommercialAngle,
    FichaFrontmatter,
    PilotEntity,
    PilotPayload,
    load_ecosystem_hubs,
)
from workers.scoring_engine import WeightConfig, classify_pilot

FICHA_DIR = Path(__file__).resolve().parents[1] / "docs" / "data" / "piloto_semana0"

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", re.DOTALL)

DEFAULT_V2_WEIGHTS: dict[str, WeightConfig] = {
    "control_change": WeightConfig(feature_key="control_change", max_weight=28.0, decay_lambda=0.005),
    "family_succession": WeightConfig(feature_key="family_succession", max_weight=24.0, decay_lambda=0.005),
    "compliance_rot": WeightConfig(feature_key="compliance_rot", max_weight=18.0, decay_lambda=0.008),
    "public_contracts": WeightConfig(feature_key="public_contracts", max_weight=16.0, decay_lambda=0.002),
    "grant_signal": WeightConfig(feature_key="grant_signal", max_weight=12.0, decay_lambda=0.003),
    "newco_compliance": WeightConfig(feature_key="newco_compliance", max_weight=14.0, decay_lambda=0.004),
    "size_band_bonus": WeightConfig(feature_key="size_band_bonus", max_weight=10.0, decay_lambda=0.0),
    "service_complexity": WeightConfig(feature_key="service_complexity", max_weight=8.0, decay_lambda=0.0),
}


class PilotParseError(RuntimeError):
    """Error explícito al parsear una ficha del piloto."""


def _section(text: str, heading: str) -> str:
    pattern = re.compile(
        rf"^##\s+{re.escape(heading)}.*?\n(.*?)(?=^##\s+|\Z)",
        re.MULTILINE | re.DOTALL | re.IGNORECASE,
    )
    match = pattern.search(text)
    return match.group(1).strip() if match else ""


def extract_frontmatter(markdown: str, source_name: str = "<memory>") -> tuple[dict[str, Any], str]:
    """Separa el bloque YAML frontmatter del cuerpo Markdown."""
    match = FRONTMATTER_RE.match(markdown)
    if not match:
        raise PilotParseError(f"Falta bloque YAML frontmatter en {source_name}")
    raw_yaml = match.group(1)
    body = markdown[match.end() :]
    try:
        parsed = yaml.safe_load(raw_yaml)
    except yaml.YAMLError as exc:
        raise PilotParseError(f"YAML inválido en {source_name}: {exc}") from exc
    if not isinstance(parsed, dict):
        raise PilotParseError(f"Frontmatter YAML debe ser un objeto en {source_name}")
    return parsed, body


def _plain_angle_text(value: str) -> str:
    """Quita Markdown y deja el texto del ángulo en una sola línea."""
    without_marks = value.replace("**", "")
    collapsed = re.sub(r"\s+", " ", without_marks).strip(" \t-")
    return collapsed.strip()


def _captures(pattern: re.Pattern[str], text: str) -> list[str]:
    found: list[str] = []
    for match in pattern.finditer(text):
        piece = _plain_angle_text(match.group(1)).strip(" .")
        if piece:
            found.append(piece)
    return list(dict.fromkeys(found))


def parse_commercial_angles(markdown: str) -> list[CommercialAngle]:
    """Extrae hechos vs hipótesis de Capa 5 (no inventa).

    Acepta el hecho entre paréntesis, `(hecho: ...)`, y el hecho en línea,
    `Hecho: ...`, sin arrastrar el párrafo entero al título ni a las hipótesis.
    """
    for heading in (
        "Capa 5. Ángulos consultivos para 5 Sentits",
        "Capa 5. Ángulos comerciales para 5 Sentits",
        "Capa 5. Ángulos para Solfico",
        "Capa 5. Ángulos consultivos",
    ):
        body = _section(markdown, heading)
        if body:
            break
    else:
        body = ""

    hecho_paren = re.compile(r"\(hecho:\s*(.*?)\)", re.IGNORECASE | re.DOTALL)
    hipo_paren = re.compile(r"\(hip[oó]tesis:\s*(.*?)\)", re.IGNORECASE | re.DOTALL)
    hecho_inline = re.compile(
        r"(?:^|\s)Hecho:\s*(.+?)(?=\s+Ofrecer:|\s+Hip[oó]tesis:|$)",
        re.IGNORECASE | re.DOTALL,
    )
    hipo_inline = re.compile(
        r"Hip[oó]tesis:\s*(.+?)(?=\s+Ofrecer:|$)",
        re.IGNORECASE | re.DOTALL,
    )
    offer_re = re.compile(
        r"Ofrecer:\s*(.+?)(?=\s+Hip[oó]tesis:|$)",
        re.IGNORECASE | re.DOTALL,
    )

    angles: list[CommercialAngle] = []
    blocks = re.split(r"^\d+\.\s+", body, flags=re.MULTILINE)
    for block in blocks:
        block = block.strip()
        if not block or block.startswith("<!--"):
            continue
        lines = [
            ln
            for ln in block.splitlines()
            if "SECUNDARIA" not in ln.upper() and "agregador" not in ln.lower()
        ]
        text = _plain_angle_text(" ".join(lines))
        if not text:
            continue

        title_source = re.split(r"\(hecho:|\sHecho:", text, maxsplit=1, flags=re.IGNORECASE)[0]
        title = _plain_angle_text(title_source).strip(" .")
        if not title:
            continue

        uses_paren = "(hecho" in text.lower()
        facts = _captures(hecho_paren if uses_paren else hecho_inline, text)
        uses_hipo_paren = "(hipótesis" in text.lower() or "(hipotesis" in text.lower()
        hypotheses = _captures(hipo_paren if uses_hipo_paren else hipo_inline, text)
        offer_match = offer_re.search(text)
        offer = _plain_angle_text(offer_match.group(1)).strip(" .") if offer_match else ""

        angles.append(
            CommercialAngle(
                title=title[:200],
                facts=facts[:10],
                hypotheses=hypotheses[:10],
                offer=offer[:500] or None,
            )
        )
    return angles


def _frontmatter_to_score_dict(fm: FichaFrontmatter) -> dict[str, Any]:
    admin = fm.admin_maturity.model_dump()
    return {
        "network_role": fm.network_role,
        "cif": fm.cif,
        "admin_maturity": admin,
        "employee_band": admin.get("employee_band"),
        "founded_year": fm.founded_year,
        "activity_confirmed": fm.flags.activity_confirmed,
        "web_blocked": fm.web_blocked,
        "has_primary_registry": fm.flags.has_primary_registry,
        "zero_public_traction": fm.traction.zero_public_traction,
        "declared_group": fm.flags.declared_group,
        "active_ecommerce": fm.flags.active_ecommerce,
        "minor_contract_count": fm.traction.minor_contract_count,
        "open_procedure_contracts": fm.traction.open_procedure_contracts,
        "open_contracts_amount_eur": fm.traction.open_contracts_amount_eur,
    }


def parse_ficha_file(
    path: Path,
    weights: dict[str, WeightConfig] | None = None,
) -> PilotEntity:
    """Parsea una ficha .md (1 ficha = 1 entidad) desde YAML frontmatter + Capa 5."""
    if not path.exists():
        raise PilotParseError(f"Ficha no encontrada: {path}")

    markdown = path.read_text(encoding="utf-8")
    raw_yaml, body = extract_frontmatter(markdown, path.name)

    try:
        fm = FichaFrontmatter.model_validate(raw_yaml)
    except ValidationError as exc:
        raise PilotParseError(f"Frontmatter inválido en {path.name}: {exc}") from exc

    angles = parse_commercial_angles(body)
    classification = classify_pilot(
        _frontmatter_to_score_dict(fm),
        [s.signal_type for s in fm.signals],
        weights or DEFAULT_V2_WEIGHTS,
    )

    return PilotEntity(
        branch_id=fm.branch_id,
        entity_type=fm.entity_type,
        network_role=fm.network_role,
        name=fm.name,
        normalized_name=fm.normalized_name,
        cif=fm.cif,
        cif_verification_status=fm.cif_verification_status,
        vertical_key=fm.vertical_key,
        founded_year=fm.founded_year,
        estimated_size=fm.estimated_size,
        postal_code=fm.postal_code,
        location_label=fm.location_label,
        website=fm.website,
        contact_phone=fm.contact_phone,
        contact_email=fm.contact_email,
        data_origin=fm.data_origin,
        web_status=fm.web_status,
        service_fit=classification.service_fit,
        priority_tier=classification.priority_tier,
        priority_score=classification.priority_score,
        admin_maturity=fm.admin_maturity,
        field_sources=fm.field_sources,
        commercial_angles=angles,
        signals=fm.signals,
        relationships=fm.relationships,
        ecosystem_nodes=fm.ecosystem_nodes,
        activity_confirmed=fm.flags.activity_confirmed,
        web_blocked=fm.web_blocked,
        has_primary_registry=fm.flags.has_primary_registry,
        zero_public_traction=fm.traction.zero_public_traction,
        declared_group=fm.flags.declared_group,
        active_ecommerce=fm.flags.active_ecommerce,
        minor_contract_count=fm.traction.minor_contract_count,
        open_procedure_contracts=fm.traction.open_procedure_contracts,
        open_contracts_amount_eur=fm.traction.open_contracts_amount_eur,
        source_ficha=path.name,
    )


def build_pilot_payload(
    ficha_dir: Path | None = None,
    weights: dict[str, WeightConfig] | None = None,
) -> PilotPayload:
    root = ficha_dir or FICHA_DIR
    if not root.exists():
        raise PilotParseError(f"Directorio de fichas inexistente: {root}")

    hubs = load_ecosystem_hubs()
    ecosystem = [
        PilotEntity(
            branch_id=hub.branch_id,
            entity_type=hub.entity_type,
            network_role=hub.network_role,
            name=hub.name,
            normalized_name=hub.normalized_name,
            cif=hub.cif,
            cif_verification_status=hub.cif_verification_status,
            location_label=hub.location_label,
            data_origin=hub.data_origin,
            website=hub.website,
        )
        for hub in hubs.values()
    ]

    entities: list[PilotEntity] = []
    for path in sorted(root.glob("*.md")):
        if path.name.lower().startswith(("mapa", "readme")):
            continue
        entities.append(parse_ficha_file(path, weights=weights))

    if not entities:
        raise PilotParseError("No se parseó ninguna entidad del piloto")

    return PilotPayload(ecosystem_nodes=ecosystem, entities=entities)
