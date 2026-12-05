from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any, Literal
from urllib.parse import urlparse

import yaml
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from workers.borme_parser import normalize_text
from workers.validators import validate_spanish_cif

HUBS_CONFIG_PATH = Path(__file__).resolve().parent / "config" / "ecosystem_hubs.yaml"

BranchId = Literal["solfico", "5sentits"]
CifVerificationStatus = Literal[
    "verified",
    "provided_unverified",
    "discrepant",
    "missing",
]
ServiceFit = Literal[
    "gestoria_integral",
    "apoyo_especializado",
    "cualificar",
    "descartar",
]
PriorityTier = Literal["tier_1", "tier_2", "tier_3"]
EmployeeBand = Literal[
    "0_2",
    "3_9",
    "10_49",
    "50_99",
    "100_249",
    "250_plus",
    "unknown",
]
NetworkRole = Literal[
    "internal_team",
    "promoter_client",
    "active_client",
    "prospect",
    "decisor",
    "association_hub",
]
EntityType = Literal["company", "person", "association"]
WebStatus = Literal["ok", "blocked", "down", "parking", "compromised", "unknown"]
EstimatedSize = Literal["micro_1_2", "small_3_10", "medium_10_40", "large_40_plus"]
DataOrigin = Literal[
    "borme_public",
    "bdns_public",
    "placsp_contractes",
    "google_places",
    "job_board_public",
    "association_directory",
    "inbound_diagnostic",
    "manual_voluntary",
]
SignalType = Literal[
    "borme_incumplimiento_cuentas",
    "empleo_administrativo",
    "borme_cambio_admin",
    "borme_ampliacion_capital",
    "borme_constitucion",
    "bdns_subvencion",
    "contrato_publico",
    "expansion_digital",
    "inbound_verifactu",
    "compliance_web_roto",
    "cambio_denominacion_control",
    "relevo_grupo_familiar",
    "regimen_intermediacion",
    "contratacion_cataluna",
    "aval_ico_garantia",
    "subvencion_minimis",
]
RelationshipType = Literal[
    "administrador_de",
    "apoderado_previo",
    "miembro_asociacion",
    "mismo_poligono",
    "conocido_equipo",
    "domicilio_compartido",
    "telefono_compartido",
]

BLOCKED_WEB_STATUSES = frozenset({"blocked", "down", "parking", "compromised"})


def _validate_http_url(value: str) -> str:
    parsed = urlparse(value.strip())
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError(f"Se requiere una URL HTTP/HTTPS verificada, recibido: '{value}'")
    return value.strip()


def _validate_and_normalize_cif(
    cif: str | None,
    status: CifVerificationStatus,
    field_sources: dict[str, FieldSource] | None = None,
) -> tuple[str | None, CifVerificationStatus]:
    if status in {"missing", "discrepant"}:
        return None, status

    if cif is None:
        return None, status

    # Si el único origen declarado del CIF es un agregador secundario, forzar null
    if field_sources:
        cif_src = field_sources.get("cif")
        if cif_src is not None and cif_src.source_kind.lower().startswith("agregador"):
            return None, "missing"

    check = validate_spanish_cif(cif)
    if not check.is_valid or not check.normalized_cif:
        raise ValueError(f"CIF español inválido '{cif}': {check.reason}")
    return check.normalized_cif, status


class FieldSource(BaseModel):
    model_config = ConfigDict(extra="forbid")

    value: Any
    url: str | None = None
    source_kind: str


class AdminMaturity(BaseModel):
    model_config = ConfigDict(extra="forbid")

    has_auditor: bool | None = None
    has_internal_accounting: bool | None = None
    has_internal_hr: bool | None = None
    has_dpd: bool | None = None
    employee_band: EmployeeBand = "unknown"
    employee_band_source: str | None = None


class CommercialAngle(BaseModel):
    title: str
    facts: list[str] = Field(default_factory=list)
    hypotheses: list[str] = Field(default_factory=list)
    offer: str | None = None


class PilotSignal(BaseModel):
    model_config = ConfigDict(extra="forbid")

    signal_type: SignalType
    summary: str
    source_url: str | None = None
    dedupe_key: str
    raw_payload: dict[str, Any] = Field(default_factory=dict)


class TargetEntityStub(BaseModel):
    """Submodelo estricto para crear nodos destino faltantes al ingestar relaciones."""

    model_config = ConfigDict(extra="forbid")

    branch_id: BranchId
    entity_type: EntityType = "company"
    network_role: NetworkRole = "prospect"
    name: str = Field(min_length=2)
    normalized_name: str = Field(min_length=2)
    cif: str | None = None
    cif_verification_status: CifVerificationStatus
    data_origin: DataOrigin = "borme_public"
    location_label: str | None = None
    website: str | None = None

    @model_validator(mode="after")
    def validate_identity(self) -> TargetEntityStub:
        self.normalized_name = normalize_text(self.normalized_name)
        self.cif, self.cif_verification_status = _validate_and_normalize_cif(
            self.cif, self.cif_verification_status
        )
        return self


class RelationshipSpec(BaseModel):
    model_config = ConfigDict(extra="forbid")

    target_normalized_name: str = Field(min_length=2)
    relationship_type: RelationshipType
    layer: int = Field(ge=1, le=4)
    public_source: str
    confidence_score: float = Field(default=0.85, gt=0.0, le=1.0)
    notes: str | None = None
    create_target_if_missing: TargetEntityStub | None = None

    @field_validator("public_source")
    @classmethod
    def require_verified_url(cls, value: str) -> str:
        return _validate_http_url(value)

    @model_validator(mode="after")
    def normalize_target(self) -> RelationshipSpec:
        self.target_normalized_name = normalize_text(self.target_normalized_name)
        return self


PilotRelationship = RelationshipSpec


class TractionMetrics(BaseModel):
    model_config = ConfigDict(extra="forbid")

    minor_contract_count: int = Field(default=0, ge=0)
    open_procedure_contracts: int = Field(default=0, ge=0)
    open_contracts_amount_eur: float = Field(default=0.0, ge=0.0)
    zero_public_traction: bool = False


class OperationalFlags(BaseModel):
    model_config = ConfigDict(extra="forbid")

    activity_confirmed: bool = True
    declared_group: bool = False
    active_ecommerce: bool = False
    has_primary_registry: bool = False


class EcosystemHubDefinition(BaseModel):
    model_config = ConfigDict(extra="forbid")

    branch_id: BranchId
    entity_type: Literal["association"] = "association"
    network_role: Literal["association_hub"] = "association_hub"
    name: str
    normalized_name: str
    cif: str | None = None
    cif_verification_status: CifVerificationStatus = "missing"
    location_label: str | None = None
    data_origin: DataOrigin = "association_directory"
    website: str | None = None

    @model_validator(mode="after")
    def normalize_hub(self) -> EcosystemHubDefinition:
        self.normalized_name = normalize_text(self.normalized_name)
        self.cif, self.cif_verification_status = _validate_and_normalize_cif(
            self.cif, self.cif_verification_status
        )
        return self


@lru_cache(maxsize=1)
def load_ecosystem_hubs(config_path: Path = HUBS_CONFIG_PATH) -> dict[str, EcosystemHubDefinition]:
    if not config_path.exists():
        raise RuntimeError(f"Registry de hubs no encontrado: {config_path}")
    raw = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    hubs_raw = raw.get("hubs") or {}
    hubs: dict[str, EcosystemHubDefinition] = {}
    for key, spec in hubs_raw.items():
        hub = EcosystemHubDefinition.model_validate(spec)
        norm_key = normalize_text(key)
        hubs[norm_key] = hub
    return hubs


class FichaFrontmatter(BaseModel):
    """Contrato estricto del bloque YAML al inicio de cada ficha .md.

    Prohíbe campos extra (p.ej. service_fit o priority_tier): se calculan
    dinámicamente en classify_pilot().
    """

    model_config = ConfigDict(extra="forbid")

    schema_version: Literal[1] = 1

    branch_id: BranchId
    entity_type: EntityType = "company"
    network_role: NetworkRole = "prospect"
    name: str = Field(min_length=2)
    normalized_name: str = Field(min_length=2)
    cif: str | None = None
    cif_verification_status: CifVerificationStatus
    vertical_key: str | None = None
    founded_year: int | None = Field(default=None, ge=1900, le=2100)
    estimated_size: EstimatedSize | None = None
    postal_code: str | None = None
    location_label: str | None = None
    website: str | None = None
    contact_phone: str | None = None
    contact_email: str | None = None
    data_origin: DataOrigin = "manual_voluntary"

    web_status: WebStatus = "unknown"
    admin_maturity: AdminMaturity = Field(default_factory=AdminMaturity)
    signals: list[PilotSignal] = Field(default_factory=list)
    traction: TractionMetrics = Field(default_factory=TractionMetrics)
    flags: OperationalFlags = Field(default_factory=OperationalFlags)

    field_sources: dict[str, FieldSource] = Field(default_factory=dict)
    relationships: list[RelationshipSpec] = Field(default_factory=list)
    ecosystem_nodes: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_frontmatter(self) -> FichaFrontmatter:
        self.normalized_name = normalize_text(self.normalized_name)
        self.cif, self.cif_verification_status = _validate_and_normalize_cif(
            self.cif, self.cif_verification_status, self.field_sources
        )

        registry = load_ecosystem_hubs()
        normalized_hubs: list[str] = []
        for hub_name in self.ecosystem_nodes:
            norm = normalize_text(hub_name)
            if norm not in registry:
                raise ValueError(
                    f"Hub de ecosistema desconocido '{hub_name}' "
                    f"(válidos: {', '.join(sorted(registry))})"
                )
            normalized_hubs.append(norm)
        self.ecosystem_nodes = normalized_hubs
        return self

    @property
    def web_blocked(self) -> bool:
        return self.web_status in BLOCKED_WEB_STATUSES


class PilotEntity(BaseModel):
    branch_id: BranchId
    entity_type: EntityType = "company"
    network_role: NetworkRole = "prospect"
    name: str
    normalized_name: str
    cif: str | None = None
    cif_verification_status: CifVerificationStatus
    vertical_key: str | None = None
    founded_year: int | None = None
    estimated_size: EstimatedSize | None = None
    postal_code: str | None = None
    location_label: str | None = None
    website: str | None = None
    contact_phone: str | None = None
    contact_email: str | None = None
    data_origin: DataOrigin = "manual_voluntary"
    web_status: WebStatus = "unknown"
    # Calculados dinámicamente por classify_pilot() (nunca leídos del YAML)
    service_fit: ServiceFit | None = None
    priority_tier: PriorityTier | None = None
    priority_score: float | None = None
    admin_maturity: AdminMaturity = Field(default_factory=AdminMaturity)
    field_sources: dict[str, FieldSource] = Field(default_factory=dict)
    commercial_angles: list[CommercialAngle] = Field(default_factory=list)
    signals: list[PilotSignal] = Field(default_factory=list)
    relationships: list[RelationshipSpec] = Field(default_factory=list)
    ecosystem_nodes: list[str] = Field(default_factory=list)
    # Inputs de scoring piloto (no columnas SQL)
    activity_confirmed: bool = True
    web_blocked: bool = False
    has_primary_registry: bool = False
    zero_public_traction: bool = False
    declared_group: bool = False
    active_ecommerce: bool = False
    minor_contract_count: int = 0
    open_procedure_contracts: int = 0
    open_contracts_amount_eur: float = 0.0
    source_ficha: str | None = None

    @model_validator(mode="after")
    def validate_entity(self) -> PilotEntity:
        self.normalized_name = normalize_text(self.normalized_name)
        self.cif, self.cif_verification_status = _validate_and_normalize_cif(
            self.cif, self.cif_verification_status, self.field_sources
        )
        return self


class PilotPayload(BaseModel):
    generated_from: str = "docs/data/piloto_semana0"
    ecosystem_nodes: list[PilotEntity] = Field(default_factory=list)
    entities: list[PilotEntity] = Field(default_factory=list)

    def all_entities(self) -> list[PilotEntity]:
        return [*self.ecosystem_nodes, *self.entities]
