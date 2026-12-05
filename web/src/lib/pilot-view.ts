import { z } from "zod";
import type { Database } from "@/types/database.types";

export type SignalType = Database["public"]["Enums"]["signal_type"];

const SIGNAL_TYPES = [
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
] as const satisfies readonly SignalType[];

const nullableBoolean = z.boolean().nullable().optional().catch(null);
const nullableString = z.string().nullable().optional().catch(null);

const adminMaturitySchema = z.object({
  has_auditor: nullableBoolean,
  has_internal_accounting: nullableBoolean,
  has_internal_hr: nullableBoolean,
  has_dpd: nullableBoolean,
  employee_band: nullableString,
  employee_band_source: nullableString,
});

const commercialAngleSchema = z.object({
  title: z.string().catch(""),
  facts: z.array(z.string()).catch([]),
  hypotheses: z.array(z.string()).catch([]),
  offer: z.string().nullable().optional().catch(null),
});

const fieldSourceSchema = z.object({
  value: z.unknown(),
  url: z.string().nullable().optional().catch(null),
  source_kind: z.string().nullable().optional().catch(null),
});

export interface AdminMaturityView {
  has_auditor: boolean | null;
  has_internal_accounting: boolean | null;
  has_internal_hr: boolean | null;
  has_dpd: boolean | null;
  employee_band: string | null;
  employee_band_source: string | null;
}

export interface CommercialAngleView {
  title: string;
  facts: string[];
  hypotheses: string[];
  offer: string | null;
}

export interface FieldSourceView {
  value: string;
  url: string | null;
  source_kind: string | null;
}

export interface PilotLeadSortKey {
  priority_tier: string | null;
  priority_score: number | null;
}

const EMPTY_MATURITY: AdminMaturityView = {
  has_auditor: null,
  has_internal_accounting: null,
  has_internal_hr: null,
  has_dpd: null,
  employee_band: null,
  employee_band_source: null,
};

function isSignalType(value: string): value is SignalType {
  return (SIGNAL_TYPES as readonly string[]).includes(value);
}

export function signalLabel(value: string): string {
  if (!isSignalType(value)) {
    return value.replaceAll("_", " ");
  }
  switch (value) {
    case "borme_incumplimiento_cuentas":
      return "Incumplimiento de depósito de cuentas";
    case "empleo_administrativo":
      return "Empleo administrativo";
    case "borme_cambio_admin":
      return "Cambio de administrador";
    case "borme_ampliacion_capital":
      return "Ampliación de capital";
    case "borme_constitucion":
      return "Constitución";
    case "bdns_subvencion":
      return "Subvención BDNS";
    case "contrato_publico":
      return "Contrato público";
    case "expansion_digital":
      return "Expansión digital";
    case "inbound_verifactu":
      return "Inbound VeriFactu";
    case "compliance_web_roto":
      return "Compliance web roto";
    case "cambio_denominacion_control":
      return "Cambio de denominación o control";
    case "relevo_grupo_familiar":
      return "Relevo de grupo familiar";
    case "regimen_intermediacion":
      return "Régimen de intermediación";
    case "contratacion_cataluna":
      return "Contratación pública catalana";
    case "aval_ico_garantia":
      return "Aval ICO";
    case "subvencion_minimis":
      return "Ayuda de minimis";
    default: {
      const exhaustive: never = value;
      return exhaustive;
    }
  }
}

export function tierLabel(tier: string | null): string {
  switch (tier) {
    case "tier_1":
      return "Tier 1";
    case "tier_2":
      return "Tier 2";
    case "tier_3":
      return "Tier 3";
    default:
      return "Sin tier";
  }
}

export function serviceFitLabel(fit: string | null): string {
  switch (fit) {
    case "gestoria_integral":
      return "Gestoría integral";
    case "apoyo_especializado":
      return "Apoyo especializado";
    case "cualificar":
      return "Cualificar";
    case "descartar":
      return "Descartar";
    default:
      return "Sin encaje";
  }
}

export function cifStatusLabel(status: string | null): string {
  switch (status) {
    case "verified":
      return "CIF verificado";
    case "provided_unverified":
      return "CIF facilitado, sin verificar";
    case "discrepant":
      return "CIF discrepante";
    case "missing":
      return "CIF no localizado";
    default:
      return "CIF sin estado";
  }
}

export function isUnverifiedCif(status: string | null): boolean {
  return status === "missing" || status === "discrepant";
}

export function cifMarkText(cif: string | null, status: string | null): string {
  if (isUnverifiedCif(status)) {
    return `${cifStatusLabel(status)} · no verificado`;
  }
  if (status === "provided_unverified") {
    return cif ? `${cif} · facilitado · sin verificar` : "facilitado · sin verificar";
  }
  return cif ?? "CIF pendiente";
}

export function estimatedSizeLabel(size: string | null): string {
  switch (size) {
    case "micro_1_2":
      return "1–2 empleados";
    case "small_3_10":
      return "3–10 empleados";
    case "medium_10_40":
      return "10–40 empleados";
    case "large_40_plus":
      return "Más de 40 empleados";
    case null:
      return "—";
    default:
      return size.replaceAll("_", " ");
  }
}

export function sourceKindLabel(kind: string | null): string {
  switch (kind) {
    case "aviso_legal":
      return "Aviso legal";
    case "agregador_secundaria":
      return "Agregador (secundaria)";
    case null:
      return "Fuente";
    default:
      return kind.replaceAll("_", " ");
  }
}

type NetworkRole = Database["public"]["Enums"]["network_role"];

function isNetworkRole(role: string): role is NetworkRole {
  switch (role) {
    case "internal_team":
    case "promoter_client":
    case "active_client":
    case "prospect":
    case "decisor":
    case "association_hub":
      return true;
    default:
      return false;
  }
}

export function networkRoleLabel(role: string): string {
  if (!isNetworkRole(role)) return role.replaceAll("_", " ");
  switch (role) {
    case "internal_team":
      return "Equipo interno";
    case "promoter_client":
      return "Cliente promotor";
    case "active_client":
      return "Cliente activo";
    case "prospect":
      return "Prospecto";
    case "decisor":
      return "Decisor";
    case "association_hub":
      return "Asociación";
    default: {
      const exhaustive: never = role;
      return exhaustive;
    }
  }
}

/** Quita Markdown residual y el literal `sin_evidencia` al pintar ángulos o notas. */
export function plainCommercialText(value: string): string {
  return value
    .replaceAll("**", "")
    .replaceAll("sin_evidencia", "sin evidencia")
    .replace(/\s+/g, " ")
    .trim();
}

export function employeeBandLabel(band: string | null): string {
  switch (band) {
    case "0_2":
      return "0 a 2 empleados";
    case "3_9":
      return "3 a 9 empleados";
    case "10_49":
      return "10 a 49 empleados";
    case "50_99":
      return "50 a 99 empleados";
    case "100_249":
      return "100 a 249 empleados";
    case "250_plus":
      return "250 empleados o más";
    case "unknown":
      return "Banda desconocida";
    default:
      return band ? band.replaceAll("_", " ") : "Sin banda";
  }
}

export function relationshipLabel(type: string): string {
  switch (type) {
    case "administrador_de":
      return "Administrador de";
    case "apoderado_previo":
      return "Apoderado previo";
    case "miembro_asociacion":
      return "Miembro de asociación";
    case "mismo_poligono":
      return "Mismo polígono";
    case "conocido_equipo":
      return "Conocido del equipo";
    case "domicilio_compartido":
      return "Domicilio compartido";
    case "telefono_compartido":
      return "Teléfono compartido";
    default:
      return type.replaceAll("_", " ");
  }
}

export function layerLabel(layer: number): string {
  switch (layer) {
    case 1:
      return "Capa 1 · Mercantil";
    case 2:
      return "Capa 2 · Profesional";
    case 3:
      return "Capa 3 · Social";
    case 4:
      return "Capa 4 · Asociación";
    default:
      return `Capa ${layer}`;
  }
}

export function triStateLabel(value: boolean | null): string {
  if (value === true) return "Sí";
  if (value === false) return "No";
  return "Sin evidencia";
}

export function parseAdminMaturity(value: unknown): AdminMaturityView {
  if (value == null || typeof value !== "object" || Array.isArray(value)) {
    return EMPTY_MATURITY;
  }
  const parsed = adminMaturitySchema.safeParse(value);
  if (!parsed.success) return EMPTY_MATURITY;
  return {
    has_auditor: parsed.data.has_auditor ?? null,
    has_internal_accounting: parsed.data.has_internal_accounting ?? null,
    has_internal_hr: parsed.data.has_internal_hr ?? null,
    has_dpd: parsed.data.has_dpd ?? null,
    employee_band: parsed.data.employee_band ?? null,
    employee_band_source: parsed.data.employee_band_source ?? null,
  };
}

export function parseCommercialAngles(value: unknown): CommercialAngleView[] {
  if (value == null) return [];
  const list = z.array(z.unknown()).safeParse(value);
  if (!list.success) return [];
  return list.data.flatMap((item) => {
    const angle = commercialAngleSchema.safeParse(item);
    if (!angle.success || angle.data.title.trim() === "") return [];
    return [
      {
        title: angle.data.title,
        facts: angle.data.facts,
        hypotheses: angle.data.hypotheses,
        offer: angle.data.offer ?? null,
      },
    ];
  });
}

export function parseFieldSources(
  value: unknown
): Record<string, FieldSourceView> {
  if (value == null || typeof value !== "object" || Array.isArray(value)) {
    return {};
  }
  const sources: Record<string, FieldSourceView> = {};
  for (const [key, raw] of Object.entries(value)) {
    const parsed = fieldSourceSchema.safeParse(raw);
    if (!parsed.success || parsed.data.value == null) continue;
    sources[key] = {
      value: String(parsed.data.value),
      url: parsed.data.url ?? null,
      source_kind: parsed.data.source_kind ?? null,
    };
  }
  return sources;
}

export function isHttpUrl(value: string | null): value is string {
  if (!value) return false;
  try {
    const url = new URL(value);
    return url.protocol === "http:" || url.protocol === "https:";
  } catch {
    return false;
  }
}

function tierRank(tier: string | null): number {
  switch (tier) {
    case "tier_1":
      return 1;
    case "tier_2":
      return 2;
    case "tier_3":
      return 3;
    default:
      return 99;
  }
}

/** priority_tier ASC NULLS LAST, priority_score DESC NULLS LAST. */
export function comparePilotLeads(a: PilotLeadSortKey, b: PilotLeadSortKey): number {
  const byTier = tierRank(a.priority_tier) - tierRank(b.priority_tier);
  if (byTier !== 0) return byTier;
  if (a.priority_score == null && b.priority_score == null) return 0;
  if (a.priority_score == null) return 1;
  if (b.priority_score == null) return -1;
  return b.priority_score - a.priority_score;
}
