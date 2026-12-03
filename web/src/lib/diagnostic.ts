import { z } from "zod";

export const BRANCH_IDS = ["solfico", "5sentits"] as const;

export const branchIdSchema = z.enum(BRANCH_IDS);

export type BranchId = z.infer<typeof branchIdSchema>;

export const BRANDS: Record<
  BranchId,
  { displayName: string; municipality: string; promise: string }
> = {
  solfico: {
    displayName: "Solfico S.L.",
    municipality: "Vilanova i la Geltrú",
    promise: "Moderniza la gestión de tu empresa sin salir del Garraf.",
  },
  "5sentits": {
    displayName: "5 Sentits",
    municipality: "Molins de Rei",
    promise: "Menos papel en el polígono y más control ante Hacienda.",
  },
};

export const RED_FLAGS = [
  "facturacion_manual",
  "desconoce_verifactu",
  "cuello_administrativo",
  "incumplimiento_plazos",
] as const;

export type RedFlag = (typeof RED_FLAGS)[number];

export const RED_FLAG_LABEL: Record<RedFlag, string> = {
  facturacion_manual: "Facturación o archivo todavía en Excel, Word o papel",
  desconoce_verifactu: "Sin un plan concreto para VeriFactu",
  cuello_administrativo: "El cierre mensual recae en la propiedad o satura al equipo",
  incumplimiento_plazos: "Retrasos, avisos de Hacienda o cuentas sin depositar",
};

export const diagnosticSchema = z.object({
  companyName: z.string().trim().min(2, "Indica el nombre de la empresa").max(160),
  cif: z.string().trim().max(12).optional().or(z.literal("")),
  contactName: z.string().trim().min(2, "Indica quién responde").max(120),
  contactEmail: z.string().trim().email("Introduce un email válido"),
  contactPhone: z.string().trim().max(30).optional().or(z.literal("")),
  invoicingMethod: z.enum(["programa", "excel_word", "papel"]),
  verifactuAwareness: z.enum(["preparado", "lo_ha_oido", "no_lo_conoce"]),
  monthClose: z.enum(["gestoria", "equipo_interno", "propiedad"]),
  weeklyAdminHours: z.enum(["menos_de_2", "de_2_a_5", "mas_de_5"]),
  taxIncidents: z.enum(["ninguno", "uno", "varios"]),
  invoiceVolume: z.enum(["menos_de_20", "de_20_a_100", "mas_de_100"]),
  recordsLocation: z.enum(["nube", "ordenador_local", "papel"]),
  lssiConsent: z.literal(true, { error: "El consentimiento LSSI es obligatorio." }),
});

export type DiagnosticAnswers = z.infer<typeof diagnosticSchema>;

export function detectRedFlags(answers: DiagnosticAnswers): RedFlag[] {
  const found = new Set<RedFlag>();

  if (answers.invoicingMethod !== "programa" || answers.recordsLocation === "papel") {
    found.add("facturacion_manual");
  }
  if (answers.verifactuAwareness !== "preparado") {
    found.add("desconoce_verifactu");
  }
  if (answers.monthClose === "propiedad" || answers.weeklyAdminHours === "mas_de_5") {
    found.add("cuello_administrativo");
  }
  if (answers.taxIncidents !== "ninguno") {
    found.add("incumplimiento_plazos");
  }

  return RED_FLAGS.filter((flag) => found.has(flag));
}

export function getBrand(branch: string) {
  const parsed = branchIdSchema.safeParse(branch);
  if (!parsed.success) return null;
  return { id: parsed.data, ...BRANDS[parsed.data] };
}
