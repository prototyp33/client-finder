"use client";

import { useMemo, useState } from "react";
import { Building2, LogOut, Network, Search, Zap } from "lucide-react";
import Link from "next/link";
import { logoutAction } from "@/app/login/actions";

export interface LeadRow {
  id: string;
  branch_id: string;
  status: string;
  score_total: number;
  best_graph_degree: number | null;
  is_vetoed: boolean;
  entity: {
    id: string;
    name: string;
    cif: string | null;
    vertical_key: string | null;
    location_label: string | null;
    estimated_size: string | null;
    contact_phone: string | null;
    contact_email: string | null;
    signals: {
      id: string;
      signal_type: string;
      summary: string;
      is_active: boolean;
    }[];
  };
}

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
  1: "Grado 1 · Directo",
  2: "Grado 2 · Puente",
  3: "Grado 3 · Entorno",
};

export function LeadsDashboard({ userEmail, branches, leads }: Props) {
  const [selectedBranch, setSelectedBranch] = useState<string>(
    branches[0]?.id ?? "all"
  );
  const [verticalFilter, setVerticalFilter] = useState<string>("all");
  const [degreeFilter, setDegreeFilter] = useState<string>("all");
  const [onlyWithSignal, setOnlyWithSignal] = useState<boolean>(false);
  const [query, setQuery] = useState<string>("");

  const verticals = useMemo(() => {
    const values = new Set<string>();
    leads.forEach((lead) => {
      if (lead.entity.vertical_key) values.add(lead.entity.vertical_key);
    });
    return Array.from(values).sort();
  }, [leads]);

  const filtered = useMemo(() => {
    const normalizedQuery = query.trim().toLowerCase();
    return leads
      .filter(
        (lead) =>
          selectedBranch === "all" || lead.branch_id === selectedBranch
      )
      .filter(
        (lead) =>
          verticalFilter === "all" ||
          lead.entity.vertical_key === verticalFilter
      )
      .filter((lead) => {
        if (degreeFilter === "all") return true;
        if (degreeFilter === "none") return lead.best_graph_degree === null;
        return String(lead.best_graph_degree) === degreeFilter;
      })
      .filter(
        (lead) =>
          !onlyWithSignal ||
          lead.entity.signals.some((signal) => signal.is_active)
      )
      .filter((lead) => {
        if (!normalizedQuery) return true;
        return (
          lead.entity.name.toLowerCase().includes(normalizedQuery) ||
          (lead.entity.cif ?? "").toLowerCase().includes(normalizedQuery) ||
          (lead.entity.location_label ?? "")
            .toLowerCase()
            .includes(normalizedQuery)
        );
      })
      .sort((a, b) => b.score_total - a.score_total);
  }, [
    leads,
    selectedBranch,
    verticalFilter,
    degreeFilter,
    onlyWithSignal,
    query,
  ]);

  const avgScore =
    filtered.length > 0
      ? (
          filtered.reduce((total, lead) => total + lead.score_total, 0) /
          filtered.length
        ).toFixed(1)
      : "0.0";

  return (
    <div className="min-h-screen bg-[#F0EFE3] text-[#232323]">
      <header className="flex flex-wrap items-center justify-between gap-4 border-b border-[#232323]/15 bg-white px-6 py-4">
        <div className="flex items-center gap-6">
          <div>
            <p className="font-mono text-[11px] uppercase tracking-widest text-[#232323]/60">
              Warm Intro Engine
            </p>
            <h1 className="text-lg font-semibold leading-tight">
              Radar de Oportunidades
            </h1>
          </div>
          <nav aria-label="Vistas" className="flex border border-[#232323]/20 text-xs">
            <Link
              href="/"
              aria-current="page"
              className="bg-[#232323] px-3 py-1.5 text-white"
            >
              Radar
            </Link>
            <Link
              href="/pipeline"
              className="border-l border-[#232323]/15 px-3 py-1.5 hover:bg-[#F0EFE3]"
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
                className={`px-3 py-1.5 text-xs font-medium transition-colors ${
                  selectedBranch === "all"
                    ? "bg-[#232323] text-white"
                    : "hover:bg-white"
                }`}
              >
                Todas ({leads.length})
              </button>
            )}
            {branches.map((branch) => (
              <button
                key={branch.id}
                type="button"
                aria-pressed={selectedBranch === branch.id}
                onClick={() => setSelectedBranch(branch.id)}
                className={`border-l border-[#232323]/15 px-3 py-1.5 text-xs font-medium transition-colors ${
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
              className="inline-flex items-center gap-1.5 border border-[#232323]/25 px-3 py-1.5 transition-colors hover:bg-[#232323] hover:text-white"
            >
              <LogOut aria-hidden="true" className="h-3.5 w-3.5" />
              Salir
            </button>
          </form>
        </div>
      </header>

      <main className="mx-auto max-w-7xl space-y-6 p-6">
        <section
          aria-label="Resumen de leads"
          className="grid grid-cols-1 gap-4 sm:grid-cols-3"
        >
          <div className="border border-[#232323]/15 bg-white p-4">
            <p className="font-mono text-[11px] uppercase text-[#232323]/60">
              Leads visibles
            </p>
            <p className="mt-1 font-mono text-2xl font-semibold">
              {filtered.length}
            </p>
          </div>
          <div className="border border-[#232323]/15 bg-white p-4">
            <p className="font-mono text-[11px] uppercase text-[#232323]/60">
              Score medio (v1)
            </p>
            <p className="mt-1 font-mono text-2xl font-semibold text-[#0B4FFF]">
              {avgScore}
            </p>
          </div>
          <div className="border border-[#232323]/15 bg-white p-4">
            <p className="font-mono text-[11px] uppercase text-[#232323]/60">
              Con ruta cálida (G1–G2)
            </p>
            <p className="mt-1 font-mono text-2xl font-semibold">
              {
                filtered.filter(
                  (lead) =>
                    lead.best_graph_degree === 1 ||
                    lead.best_graph_degree === 2
                ).length
              }
            </p>
          </div>
        </section>

        <section
          aria-label="Filtros de leads"
          className="flex flex-wrap items-center gap-3 border border-[#232323]/15 bg-white p-4"
        >
          <div className="relative min-w-[220px] flex-1">
            <Search
              aria-hidden="true"
              className="absolute left-3 top-2.5 h-4 w-4 text-[#232323]/40"
            />
            <input
              type="search"
              aria-label="Buscar empresa, CIF o ubicación"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="Buscar empresa, CIF o polígono..."
              className="w-full border border-[#232323]/20 py-1.5 pl-9 pr-3 text-sm focus:border-[#0B4FFF] focus:outline-none"
            />
          </div>

          <select
            aria-label="Filtrar por vertical"
            value={verticalFilter}
            onChange={(event) => setVerticalFilter(event.target.value)}
            className="border border-[#232323]/20 bg-white px-3 py-1.5 text-xs focus:border-[#0B4FFF] focus:outline-none"
          >
            <option value="all">Todos los verticales</option>
            {verticals.map((vertical) => (
              <option key={vertical} value={vertical}>
                {vertical.replaceAll("_", " ")}
              </option>
            ))}
          </select>

          <select
            aria-label="Filtrar por grado de grafo"
            value={degreeFilter}
            onChange={(event) => setDegreeFilter(event.target.value)}
            className="border border-[#232323]/20 bg-white px-3 py-1.5 text-xs focus:border-[#0B4FFF] focus:outline-none"
          >
            <option value="all">Cualquier grado</option>
            <option value="1">Grado 1 (Directo)</option>
            <option value="2">Grado 2 (Puente)</option>
            <option value="3">Grado 3 (Entorno)</option>
            <option value="none">Sin ruta detectada</option>
          </select>

          <label className="inline-flex cursor-pointer select-none items-center gap-2 border border-[#232323]/20 px-3 py-1.5 text-xs">
            <input
              type="checkbox"
              checked={onlyWithSignal}
              onChange={(event) => setOnlyWithSignal(event.target.checked)}
              className="accent-[#0B4FFF]"
            />
            Solo con señal activa
          </label>
        </section>

        <section
          aria-label="Leads"
          className="overflow-x-auto border border-[#232323]/15 bg-white"
        >
          <table className="w-full border-collapse text-left text-sm">
            <thead>
              <tr className="border-b border-[#232323]/15 bg-[#F0EFE3]/60 font-mono text-[11px] uppercase text-[#232323]/70">
                <th scope="col" className="px-4 py-3">Score</th>
                <th scope="col" className="px-4 py-3">Empresa / CIF</th>
                <th scope="col" className="px-4 py-3">Vertical y Ubicación</th>
                <th scope="col" className="px-4 py-3">Señales activas</th>
                <th scope="col" className="px-4 py-3">Grafo</th>
                <th scope="col" className="px-4 py-3">Estado</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[#232323]/10">
              {filtered.map((lead) => {
                const activeSignals = lead.entity.signals.filter(
                  (signal) => signal.is_active
                );
                return (
                  <tr
                    key={lead.id}
                    className="transition-colors hover:bg-[#F0EFE3]/40"
                  >
                    <td className="align-top px-4 py-3">
                      <span
                        className={`inline-block border px-2 py-0.5 font-mono text-sm font-semibold ${
                          lead.score_total >= 65
                            ? "border-[#0B4FFF] bg-[#0B4FFF]/5 text-[#0B4FFF]"
                            : "border-[#232323]/25 text-[#232323]"
                        }`}
                      >
                        {lead.score_total.toFixed(1)}
                      </span>
                    </td>
                    <td className="align-top px-4 py-3">
                      <div className="flex items-center gap-1.5 font-medium">
                        <Building2
                          aria-hidden="true"
                          className="h-3.5 w-3.5 shrink-0 text-[#232323]/40"
                        />
                        <Link
                          href={`/leads/${lead.id}`}
                          className="hover:text-[#0B4FFF] hover:underline"
                        >
                          {lead.entity.name}
                        </Link>
                      </div>
                      <div className="mt-0.5 font-mono text-xs text-[#232323]/60">
                        {lead.entity.cif ?? "CIF pendiente"} · {lead.branch_id}
                      </div>
                    </td>
                    <td className="align-top px-4 py-3">
                      <div className="text-xs font-medium">
                        {(lead.entity.vertical_key ?? "generico_otros").replaceAll(
                          "_",
                          " "
                        )}
                      </div>
                      <div className="mt-0.5 text-xs text-[#232323]/60">
                        {lead.entity.location_label ?? "—"}
                      </div>
                    </td>
                    <td className="max-w-xs align-top px-4 py-3">
                      {activeSignals.length > 0 ? (
                        <ul className="space-y-1">
                          {activeSignals.map((signal) => (
                            <li
                              key={signal.id}
                              className="flex items-start gap-1.5 text-xs"
                            >
                              <Zap
                                aria-hidden="true"
                                className="mt-0.5 h-3.5 w-3.5 shrink-0 text-[#0B4FFF]"
                              />
                              <span>{signal.summary}</span>
                            </li>
                          ))}
                        </ul>
                      ) : (
                        <span className="text-xs text-[#232323]/40">
                          Sin señal activa
                        </span>
                      )}
                    </td>
                    <td className="align-top px-4 py-3">
                      {lead.best_graph_degree ? (
                        <span className="inline-flex items-center gap-1 border border-[#232323]/25 bg-[#F0EFE3]/60 px-2 py-0.5 font-mono text-xs">
                          <Network
                            aria-hidden="true"
                            className="h-3 w-3 text-[#0B4FFF]"
                          />
                          {DEGREE_LABEL[lead.best_graph_degree] ??
                            `G${lead.best_graph_degree}`}
                        </span>
                      ) : (
                        <span className="font-mono text-xs text-[#232323]/40">
                          Frío
                        </span>
                      )}
                    </td>
                    <td className="align-top px-4 py-3">
                      <span className="border border-[#232323]/20 px-2 py-0.5 font-mono text-xs uppercase">
                        {lead.status.replaceAll("_", " ")}
                      </span>
                    </td>
                  </tr>
                );
              })}

              {filtered.length === 0 && (
                <tr>
                  <td
                    colSpan={6}
                    className="py-10 text-center text-sm text-[#232323]/60"
                  >
                    No hay leads que coincidan con los filtros actuales.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </section>
      </main>
    </div>
  );
}
