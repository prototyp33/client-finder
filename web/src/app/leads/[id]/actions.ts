"use server";

import { revalidatePath } from "next/cache";
import { z } from "zod";
import { createClient } from "@/lib/supabase/server";

const statusSchema = z.object({
  leadId: z.string().uuid(),
  status: z.enum([
    "detectado",
    "enriquecido",
    "ruta_identificada",
    "contactado",
    "diagnostico",
    "propuesta",
    "cliente",
    "descartado",
  ]),
});

const relationshipSchema = z.object({
  leadId: z.string().uuid(),
  sourceEntityId: z.string().uuid("Selecciona un contacto o cliente origen"),
  targetEntityId: z.string().uuid(),
  relationType: z.string().trim().min(2, "Indica el tipo de relación"),
  notes: z.string().max(300).optional(),
});

export type ActionFeedback = { ok?: boolean; message?: string } | null;

export async function updateLeadStatusAction(
  _prev: ActionFeedback,
  formData: FormData
): Promise<ActionFeedback> {
  const parsed = statusSchema.safeParse({
    leadId: formData.get("leadId"),
    status: formData.get("status"),
  });

  if (!parsed.success) {
    return { ok: false, message: "Estado no válido." };
  }

  const supabase = await createClient();
  const {
    data: { user },
    error: authError,
  } = await supabase.auth.getUser();

  if (authError && authError.name !== "AuthSessionMissingError") {
    return { ok: false, message: "No se pudo verificar la sesión." };
  }
  if (!user) {
    return { ok: false, message: "Inicia sesión para actualizar el lead." };
  }

  const { data, error } = await supabase
    .from("leads")
    .update({ status: parsed.data.status })
    .eq("id", parsed.data.leadId)
    .select("id")
    .maybeSingle();

  if (error) {
    return { ok: false, message: "No se pudo actualizar el estado del lead." };
  }
  if (!data) {
    return { ok: false, message: "Lead no encontrado o sin permisos." };
  }

  revalidatePath(`/leads/${parsed.data.leadId}`);
  revalidatePath("/");
  return { ok: true, message: "Estado actualizado." };
}

export async function addWarmRelationAction(
  _prev: ActionFeedback,
  formData: FormData
): Promise<ActionFeedback> {
  const parsed = relationshipSchema.safeParse({
    leadId: formData.get("leadId"),
    sourceEntityId: formData.get("sourceEntityId"),
    targetEntityId: formData.get("targetEntityId"),
    relationType: formData.get("relationType"),
    notes: formData.get("notes") || undefined,
  });

  if (!parsed.success) {
    return {
      ok: false,
      message:
        parsed.error.issues[0]?.message ?? "Datos de relación inválidos.",
    };
  }
  if (parsed.data.sourceEntityId === parsed.data.targetEntityId) {
    return { ok: false, message: "Una entidad no puede relacionarse consigo misma." };
  }

  const supabase = await createClient();
  const {
    data: { user },
    error: authError,
  } = await supabase.auth.getUser();

  if (authError && authError.name !== "AuthSessionMissingError") {
    return { ok: false, message: "No se pudo verificar la sesión." };
  }
  if (!user) {
    return { ok: false, message: "Inicia sesión para registrar una relación." };
  }

  const { data: lead, error: leadError } = await supabase
    .from("leads")
    .select("branch_id,entity_id")
    .eq("id", parsed.data.leadId)
    .maybeSingle();
  if (leadError) {
    return { ok: false, message: "No se pudo verificar el lead." };
  }
  if (!lead || lead.entity_id !== parsed.data.targetEntityId) {
    return { ok: false, message: "Lead no encontrado o sin permisos." };
  }

  const { data: branchEntities, error: entitiesError } = await supabase
    .from("entities")
    .select("id")
    .in("id", [parsed.data.sourceEntityId, parsed.data.targetEntityId])
    .eq("branch_id", lead.branch_id)
  if (entitiesError) {
    return { ok: false, message: "No se pudieron verificar las entidades." };
  }
  const branchEntityIds = new Set(branchEntities.map((entity) => entity.id));
  if (
    !branchEntityIds.has(parsed.data.sourceEntityId) ||
    !branchEntityIds.has(parsed.data.targetEntityId)
  ) {
    return {
      ok: false,
      message: "Las entidades deben existir y pertenecer a esta sede.",
    };
  }

  const { error } = await supabase.from("relationships").insert({
    branch_id: lead.branch_id,
    source_entity_id: parsed.data.sourceEntityId,
    target_entity_id: lead.entity_id,
    relationship_type: parsed.data.relationType,
    layer: 4,
    confidence_score: 1,
    public_source: "voluntary_team_note",
    verified_by_human: true,
    notes: parsed.data.notes?.trim() || null,
  });

  if (error) {
    return { ok: false, message: "No se pudo guardar la relación." };
  }

  revalidatePath(`/leads/${parsed.data.leadId}`);
  revalidatePath("/");
  return {
    ok: true,
    message:
      "Relación de Capa 4 registrada. Recalcula el score para actualizar el grafo.",
  };
}
