"use client";

import { useMemo, useState, type DragEvent } from "react";
import Link from "next/link";
import { Building2, LogOut, Network } from "lucide-react";
import { logoutAction } from "@/app/login/actions";
import { updateLeadStatusAction } from "@/app/leads/[id]/actions";
import type { LeadRow } from "@/components/LeadsDashboard";
import { CifMark, ServiceFitBadge, TierBadge } from "@/components/PilotBadges";
import {
  LEAD_STATUSES,
  LEAD_STATUS_LABEL,
  PIPELINE_COLUMNS,
  type LeadStatus,
  moveLeadStatus,
} from "@/lib/pipeline";

interface BranchOption {
  id: string;
  display_name: string;
  municipality: string;
}

interface Props {
  userEmail: string;
  branches: BranchOption[];
  leads: LeadRow[];
}

const DEGREE_LABEL: Record<number, string> = {
  1: "Grado 1",
  2: "Grado 2",
  3: "Grado 3",
};

function isLeadStatus(status: string): status is LeadStatus {
  return LEAD_STATUSES.some((value) => value === status);
}

export function PipelineBoard({ userEmail, branches, leads: initialLeads }: Props) {
  const [selectedBranch, setSelectedBranch] = useState(
    branches[0]?.id ?? "all"
  );
  const serverKey = initialLeads
    .map((lead) => `${lead.id}:${lead.status}`)
    .join("|");
  const [draft, setDraft] = useState<{ key: string; leads: LeadRow[] } | null>(
    null
  );
  const [pendingId, setPendingId] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const leads = draft?.key === serverKey ? draft.leads : initialLeads;

  const visible = useMemo(
    () =>
      leads.filter(
        (lead) => selectedBranch === "all" || lead.branch_id === selectedBranch
      ),
    [leads, selectedBranch]
  );

  async function moveLead(leadId: string, nextStatus: string) {
    if (pendingId) return;
    const current = leads.find((lead) => lead.id === leadId);
    if (!current || current.status === nextStatus) return;

    try {
      setDraft({
        key: serverKey,
        leads: moveLeadStatus(leads, leadId, nextStatus),
      });
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Estado no válido.");
      return;
    }

    setPendingId(leadId);
    setError(null);
    const formData = new FormData();
    formData.set("leadId", leadId);
    formData.set("status", nextStatus);
    const result = await updateLeadStatusAction(null, formData);
    setPendingId(null);

    if (!result?.ok) {
      setDraft(null);
      setError(result?.message ?? "No se pudo actualizar el estado del lead.");
    }
  }

  function onDrop(status: LeadStatus, event: DragEvent<HTMLElement>) {
    event.preventDefault();
    const leadId = event.dataTransfer.getData("text/plain");
    if (leadId) void moveLead(leadId, status);
  }

  return (
    <div className="min-h-screen bg-[#F0EFE3] text-[#232323]">
      <header className="flex flex-wrap items-center justify-between gap-4 border-b border-[#232323]/15 bg-white px-6 py-4">
        <div className="flex flex-wrap items-center gap-6">
          <div>
            <p className="font-mono text-[11px] uppercase tracking-widest text-[#232323]/60">
              Warm Intro Engine
            </p>
            <h1 className="text-lg font-semibold leading-tight">
              Pipeline comercial
            </h1>
          </div>
          <nav aria-label="Vistas" className="flex border border-[#232323]/20 text-xs">
            <Link href="/" className="px-3 py-1.5 hover:bg-[#F0EFE3]">
              Radar
            </Link>
            <Link
              href="/pipeline"
              aria-current="page"
              className="border-l border-[#232323]/15 bg-[#232323] px-3 py-1.5 text-white"
            >
              Pipeline
            </Link>
          </nav>
          <div
            aria-label="Filtrar por sede"
            className="flex border border-[#232323]/20 bg-[#F0EFE3]/50"
          >
            {branches.length > 1 && (
              <button
                type="button"
                aria-pressed={selectedBranch === "all"}
                onClick={() => setSelectedBranch("all")}
                className={`px-3 py-1.5 text-xs font-medium ${
                  selectedBranch === "all"
                    ? "bg-[#232323] text-white"
                    : "hover:bg-white"
                }`}
              >
                Todas
              </button>
            )}
            {branches.map((branch) => (
              <button
                key={branch.id}
                type="button"
                aria-pressed={selectedBranch === branch.id}
                onClick={() => setSelectedBranch(branch.id)}
                className={`border-l border-[#232323]/15 px-3 py-1.5 text-xs font-medium ${
                  selectedBranch === branch.id
                    ? "bg-[#0B4FFF] text-white"
                    : "hover:bg-white"
                }`}
              >
                {branch.display_name}
              </button>
            ))}
          </div>
        </div>
        <div className="flex items-center gap-4 text-xs">
          <span className="font-mono text-[#232323]/70">{userEmail}</span>
          <form action={logoutAction}>
            <button
              type="submit"
              className="inline-flex items-center gap-1.5 border border-[#232323]/25 px-3 py-1.5 hover:bg-[#232323] hover:text-white"
            >
              <LogOut aria-hidden="true" className="h-3.5 w-3.5" />
              Salir
            </button>
          </form>
        </div>
      </header>

      <main className="space-y-4 p-6">
        {error && (
          <p role="alert" className="border border-red-300 bg-red-50 px-3 py-2 text-sm text-red-700">
            {error}
          </p>
        )}
        <div className="flex gap-4 overflow-x-auto pb-4">
          {PIPELINE_COLUMNS.map((status) => (
            <PipelineColumn
              key={status}
              status={status}
              leads={visible.filter((lead) => lead.status === status)}
              pendingId={pendingId}
              onDrop={onDrop}
              onMove={moveLead}
            />
          ))}
          <PipelineColumn
            status="descartado"
            leads={visible.filter((lead) => lead.status === "descartado")}
            pendingId={pendingId}
            onDrop={onDrop}
            onMove={moveLead}
            aside
          />
        </div>
      </main>
    </div>
  );
}

function PipelineColumn({
  status,
  leads,
  pendingId,
  onDrop,
  onMove,
  aside = false,
}: {
  status: LeadStatus;
  leads: LeadRow[];
  pendingId: string | null;
  onDrop: (status: LeadStatus, event: DragEvent<HTMLElement>) => void;
  onMove: (leadId: string, nextStatus: string) => Promise<void>;
  aside?: boolean;
}) {
  return (
    <section
      aria-label={LEAD_STATUS_LABEL[status]}
      onDragOver={(event) => event.preventDefault()}
      onDrop={(event) => onDrop(status, event)}
      className={`flex w-72 shrink-0 flex-col border bg-white ${
        aside ? "border-dashed border-[#232323]/30" : "border-[#232323]/15"
      }`}
    >
      <header className="flex items-center justify-between border-b border-[#232323]/10 px-3 py-2">
        <h2 className="font-mono text-[11px] uppercase tracking-wider text-[#232323]/70">
          {LEAD_STATUS_LABEL[status]}
        </h2>
        <span className="font-mono text-xs">{leads.length}</span>
      </header>
      <ul className="flex min-h-40 flex-1 flex-col gap-2 p-2">
        {leads.map((lead) => (
          <li key={lead.id}>
            <article
              draggable={pendingId === null}
              onDragStart={(event) => {
                event.dataTransfer.setData("text/plain", lead.id);
                event.dataTransfer.effectAllowed = "move";
              }}
              className={`border border-[#232323]/15 bg-[#F0EFE3]/40 p-3 ${
                pendingId === lead.id ? "opacity-60" : "cursor-grab"
              }`}
            >
              <div className="flex items-start justify-between gap-2">
                <Link
                  href={`/leads/${lead.id}`}
                  className="inline-flex min-w-0 items-start gap-1.5 text-sm font-medium hover:text-[#0B4FFF] hover:underline"
                >
                  <Building2 aria-hidden="true" className="mt-0.5 h-3.5 w-3.5 shrink-0" />
                  <span className="break-words">{lead.entity.name}</span>
                </Link>
                {lead.score_version === "v2_pilot" ? (
                  <span className="flex max-w-[9.5rem] shrink-0 flex-col items-end gap-1 text-right">
                    <TierBadge tier={lead.priority_tier} />
                    <ServiceFitBadge fit={lead.entity.service_fit} />
                  </span>
                ) : (
                  <span className="font-mono text-xs text-[#0B4FFF]">
                    {lead.score_total.toFixed(0)}
                  </span>
                )}
              </div>
              <p className="mt-1">
                <CifMark
                  cif={lead.entity.cif}
                  status={lead.entity.cif_verification_status}
                />
              </p>
              <p className="mt-1 text-xs text-[#232323]/60">
                {(lead.entity.vertical_key ?? "generico").replaceAll("_", " ")}
              </p>
              <p className="mt-1 inline-flex items-center gap-1 font-mono text-[11px] text-[#232323]/70">
                <Network aria-hidden="true" className="h-3 w-3" />
                {lead.best_graph_degree
                  ? (DEGREE_LABEL[lead.best_graph_degree] ?? `G${lead.best_graph_degree}`)
                  : "Frío"}
              </p>
              <label className="mt-2 block font-mono text-[10px] uppercase text-[#232323]/50">
                Mover a
                <select
                  aria-label={`Mover ${lead.entity.name}`}
                  value={isLeadStatus(lead.status) ? lead.status : "detectado"}
                  disabled={pendingId !== null}
                  onChange={(event) => void onMove(lead.id, event.target.value)}
                  className="mt-1 w-full border border-[#232323]/20 bg-white px-2 py-1 text-xs normal-case"
                >
                  {LEAD_STATUSES.map((option) => (
                    <option key={option} value={option}>
                      {LEAD_STATUS_LABEL[option]}
                    </option>
                  ))}
                </select>
              </label>
            </article>
          </li>
        ))}
      </ul>
    </section>
  );
}
