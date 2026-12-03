import { z } from "zod";

export const LEAD_STATUSES = [
  "detectado",
  "enriquecido",
  "ruta_identificada",
  "contactado",
  "diagnostico",
  "propuesta",
  "cliente",
  "descartado",
] as const;

export const leadStatusSchema = z.enum(LEAD_STATUSES);

export type LeadStatus = z.infer<typeof leadStatusSchema>;

export const PIPELINE_COLUMNS = LEAD_STATUSES.filter(
  (status) => status !== "descartado"
);

export const LEAD_STATUS_LABEL: Record<LeadStatus, string> = {
  detectado: "Detectado",
  enriquecido: "Enriquecido",
  ruta_identificada: "Ruta identificada",
  contactado: "Contactado",
  diagnostico: "Diagnóstico",
  propuesta: "Propuesta",
  cliente: "Cliente",
  descartado: "Descartado",
};

export function moveLeadStatus<T extends { id: string; status: string }>(
  leads: T[],
  leadId: string,
  nextStatus: string
): T[] {
  const parsed = leadStatusSchema.safeParse(nextStatus);
  if (!parsed.success) {
    throw new Error("Estado no válido.");
  }

  const current = leads.find((lead) => lead.id === leadId);
  if (!current) {
    throw new Error("Lead no encontrado.");
  }
  if (current.status === parsed.data) {
    return leads;
  }

  return leads.map((lead) =>
    lead.id === leadId ? { ...lead, status: parsed.data } : lead
  );
}
