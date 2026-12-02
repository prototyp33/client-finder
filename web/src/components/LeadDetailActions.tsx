"use client";

import { useActionState } from "react";
import { Plus, RefreshCw } from "lucide-react";
import {
  addWarmRelationAction,
  updateLeadStatusAction,
  type ActionFeedback,
} from "@/app/leads/[id]/actions";

interface AnchorEntity {
  id: string;
  name: string;
  network_role: string;
}

interface Props {
  leadId: string;
  targetEntityId: string;
  currentStatus: string;
  anchors: AnchorEntity[];
}

const STATUS_OPTIONS = [
  { value: "detectado", label: "Detectado" },
  { value: "enriquecido", label: "Enriquecido" },
  { value: "ruta_identificada", label: "Ruta identificada" },
  { value: "contactado", label: "Contactado" },
  { value: "diagnostico", label: "Diagnóstico" },
  { value: "propuesta", label: "Propuesta" },
  { value: "cliente", label: "Cliente" },
  { value: "descartado", label: "Descartado" },
];

export function LeadDetailActions({
  leadId,
  targetEntityId,
  currentStatus,
  anchors,
}: Props) {
  const [statusState, statusAction, statusPending] = useActionState<
    ActionFeedback,
    FormData
  >(updateLeadStatusAction, null);
  const [relationState, relationAction, relationPending] = useActionState<
    ActionFeedback,
    FormData
  >(addWarmRelationAction, null);

  return (
    <div className="space-y-6">
      <section className="border border-[#232323]/15 bg-white p-5">
        <h2 className="mb-3 font-mono text-xs uppercase tracking-wider text-[#232323]/60">
          Estado comercial
        </h2>
        <form action={statusAction} className="flex items-center gap-2">
          <input type="hidden" name="leadId" value={leadId} />
          <select
            name="status"
            defaultValue={currentStatus}
            className="flex-1 border border-[#232323]/25 bg-white px-3 py-2 font-mono text-xs uppercase focus:border-[#0B4FFF] focus:outline-none"
          >
            {STATUS_OPTIONS.map((option) => (
              <option key={option.value} value={option.value}>
                {option.label}
              </option>
            ))}
          </select>
          <button
            type="submit"
            disabled={statusPending}
            className="inline-flex items-center gap-1.5 bg-[#232323] px-4 py-2 text-xs uppercase tracking-wider text-white transition-colors hover:bg-[#0B4FFF] disabled:opacity-50"
          >
            <RefreshCw aria-hidden="true" className="h-3.5 w-3.5" />
            {statusPending ? "Guardando..." : "Guardar"}
          </button>
        </form>
        {statusState?.message && (
          <p
            role="status"
            className={`mt-2 font-mono text-xs ${
              statusState.ok ? "text-[#0B4FFF]" : "text-red-700"
            }`}
          >
            {statusState.message}
          </p>
        )}
      </section>

      <section className="border border-[#232323]/15 bg-white p-5">
        <div className="mb-4 border-b border-[#232323]/10 pb-3">
          <p className="font-mono text-[11px] uppercase tracking-widest text-[#0B4FFF]">
            Capa 4 · Grafo humano
          </p>
          <h2 className="mt-0.5 text-sm font-semibold">
            Registrar conexión cálida
          </h2>
        </div>

        <form action={relationAction} className="space-y-3">
          <input type="hidden" name="leadId" value={leadId} />
          <input type="hidden" name="targetEntityId" value={targetEntityId} />

          <div>
            <label
              htmlFor="sourceEntityId"
              className="mb-1 block font-mono text-[11px] uppercase text-[#232323]/70"
            >
              Quién los conoce (equipo / cliente promotor)
            </label>
            <select
              id="sourceEntityId"
              name="sourceEntityId"
              required
              defaultValue=""
              className="w-full border border-[#232323]/25 bg-white px-3 py-2 text-xs focus:border-[#0B4FFF] focus:outline-none"
            >
              <option value="" disabled>
                Selecciona origen...
              </option>
              {anchors.map((anchor) => (
                <option key={anchor.id} value={anchor.id}>
                  {anchor.name} ({anchor.network_role})
                </option>
              ))}
            </select>
          </div>

          <div>
            <label
              htmlFor="relationType"
              className="mb-1 block font-mono text-[11px] uppercase text-[#232323]/70"
            >
              Tipo de vínculo
            </label>
            <select
              id="relationType"
              name="relationType"
              defaultValue="conocido_directo"
              className="w-full border border-[#232323]/25 bg-white px-3 py-2 text-xs focus:border-[#0B4FFF] focus:outline-none"
            >
              <option value="conocido_directo">
                Conocido directo / Amistad
              </option>
              <option value="proveedor_cliente">
                Relación cliente-proveedor
              </option>
              <option value="asociacion_local">
                Asociación / Polígono / Club
              </option>
              <option value="ex_companero">
                Ex-compañero / Antiguo socio
              </option>
            </select>
          </div>

          <div>
            <label
              htmlFor="notes"
              className="mb-1 block font-mono text-[11px] uppercase text-[#232323]/70"
            >
              Contexto breve (opcional)
            </label>
            <input
              id="notes"
              type="text"
              name="notes"
              maxLength={300}
              placeholder="Ej. Coinciden en pádel o trabajan juntos en el polígono"
              className="w-full border border-[#232323]/25 px-3 py-2 text-xs focus:border-[#0B4FFF] focus:outline-none"
            />
          </div>

          <button
            type="submit"
            disabled={relationPending || anchors.length === 0}
            className="inline-flex w-full items-center justify-center gap-1.5 bg-[#0B4FFF] py-2.5 text-xs font-medium uppercase tracking-wider text-white transition-colors hover:bg-[#232323] disabled:opacity-50"
          >
            <Plus aria-hidden="true" className="h-3.5 w-3.5" />
            {relationPending ? "Guardando..." : "Añadir al grafo"}
          </button>

          {anchors.length === 0 && (
            <p className="text-xs text-[#232323]/60">
              No hay contactos o clientes promotores disponibles en esta sede.
            </p>
          )}
          {relationState?.message && (
            <p
              role="status"
              className={`border p-2 font-mono text-xs ${
                relationState.ok
                  ? "border-[#0B4FFF]/30 bg-[#0B4FFF]/5 text-[#0B4FFF]"
                  : "border-red-300 bg-red-50 text-red-700"
              }`}
            >
              {relationState.message}
            </p>
          )}
        </form>
      </section>
    </div>
  );
}
