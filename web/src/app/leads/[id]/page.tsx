import { Suspense } from "react";
import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { z } from "zod";
import { LeadDetailActions } from "@/components/LeadDetailActions";
import { CifMark, ServiceFitBadge, TierBadge } from "@/components/PilotBadges";
import {
  cifStatusLabel,
  employeeBandLabel,
  estimatedSizeLabel,
  isHttpUrl,
  isUnverifiedCif,
  layerLabel,
  parseAdminMaturity,
  parseCommercialAngles,
  parseFieldSources,
  plainCommercialText,
  relationshipLabel,
  signalLabel,
  sourceKindLabel,
  triStateLabel,
} from "@/lib/pilot-view";
import { createClient } from "@/lib/supabase/server";

interface Props {
  params: Promise<{ id: string }>;
}

function formatUtcDate(value: string): string {
  const match = /^(\d{4})-(\d{2})-(\d{2})/.exec(value);
  if (!match) return value;
  return `${match[3]}/${match[2]}/${match[1]}`;
}

async function LeadDetailLoader({ params }: Props) {
  const { id } = await params;
  const supabase = await createClient();
  const {
    data: { user },
    error: authError,
  } = await supabase.auth.getUser();

  if (authError && authError.name !== "AuthSessionMissingError") {
    throw new Error(`No se pudo verificar la sesión: ${authError.message}`);
  }
  if (!user) redirect("/login");

  const { data: lead, error: leadError } = await supabase
    .from("leads")
    .select(
      "id,branch_id,status,score_total,score_version,priority_tier,priority_score,best_graph_degree,is_vetoed,entity_id,created_at,next_followup_at,notes"
    )
    .eq("id", id)
    .maybeSingle();

  if (leadError) {
    throw new Error(`No se pudo cargar el lead: ${leadError.message}`);
  }
  if (!lead) notFound();

  const entityId = z.guid().safeParse(lead.entity_id);
  if (!entityId.success) notFound();

  const [
    { data: entity, error: entityError },
    { data: signals, error: signalsError },
    { data: anchors, error: anchorsError },
    { data: paths, error: pathsError },
    { data: branch, error: branchError },
    { data: edges, error: edgesError },
  ] = await Promise.all([
    supabase
      .from("entities")
      .select(
        "id,name,cif,cif_verification_status,service_fit,admin_maturity,commercial_angles,field_sources,vertical_key,location_label,estimated_size,digital_maturity,contact_phone,contact_email,website,network_role"
      )
      .eq("id", lead.entity_id)
      .maybeSingle(),
    supabase
      .from("signals")
      .select("id,signal_type,summary,source_url,detected_at,is_active")
      .eq("entity_id", lead.entity_id)
      .order("detected_at", { ascending: false }),
    supabase
      .from("entities")
      .select("id,name,network_role")
      .eq("branch_id", lead.branch_id)
      .in("network_role", ["internal_team", "promoter_client"])
      .neq("id", lead.entity_id)
      .order("name"),
    supabase.rpc("find_warm_paths", {
      p_target_entity_id: lead.entity_id,
      p_branch_id: lead.branch_id,
      p_max_hops: 2,
      p_include_cross_branch: false,
    }),
    supabase
      .from("branches")
      .select("display_name,municipality")
      .eq("id", lead.branch_id)
      .maybeSingle(),
    supabase
      .from("relationships")
      .select(
        "id,relationship_type,layer,notes,public_source,source_entity_id,target_entity_id"
      )
      .or(
        `source_entity_id.eq.${entityId.data},target_entity_id.eq.${entityId.data}`
      ),
  ]);

  if (entityError) {
    throw new Error(`No se pudo cargar la empresa: ${entityError.message}`);
  }
  if (signalsError) {
    throw new Error(`No se pudieron cargar las señales: ${signalsError.message}`);
  }
  if (anchorsError) {
    throw new Error(`No se pudieron cargar los contactos: ${anchorsError.message}`);
  }
  if (pathsError) {
    throw new Error(`No se pudieron cargar las rutas: ${pathsError.message}`);
  }
  if (branchError) {
    throw new Error(`No se pudo cargar la sede: ${branchError.message}`);
  }
  if (edgesError) {
    throw new Error(`No se pudieron cargar las relaciones: ${edgesError.message}`);
  }
  if (!entity) notFound();

  const relationEdges = edges ?? [];
  const counterpartIds = [
    ...new Set(
      relationEdges.flatMap((edge) =>
        edge.source_entity_id === entity.id
          ? [edge.target_entity_id]
          : [edge.source_entity_id]
      )
    ),
  ];
  const { data: counterparts, error: counterpartsError } =
    counterpartIds.length === 0
      ? { data: [], error: null }
      : await supabase
          .from("entities")
          .select("id,name,network_role")
          .in("id", counterpartIds);
  if (counterpartsError) {
    throw new Error(
      `No se pudieron cargar los nodos relacionados: ${counterpartsError.message}`
    );
  }
  const counterpartById = new Map(
    (counterparts ?? []).map((node) => [node.id, node])
  );
  const maturity = parseAdminMaturity(entity.admin_maturity);
  const angles = parseCommercialAngles(entity.commercial_angles);
  const fieldSources = parseFieldSources(entity.field_sources);
  const unverifiedSources = isUnverifiedCif(entity.cif_verification_status)
    ? Object.entries(fieldSources)
    : [];

  return (
    <main className="min-h-screen bg-[#F0EFE3] p-6 text-[#232323]">
      <div className="mx-auto max-w-7xl space-y-6">
        <Link
          href="/"
          className="inline-block text-xs font-medium text-[#0B4FFF] hover:underline"
        >
          ← Volver al radar
        </Link>

        <header className="border border-[#232323]/15 bg-white p-6">
          <p className="font-mono text-[11px] uppercase tracking-widest text-[#232323]/60">
            {branch?.display_name ?? lead.branch_id}
            {branch?.municipality ? ` · ${branch.municipality}` : ""}
          </p>
          <div className="mt-2 flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-semibold">{entity.name}</h1>
              <div className="mt-2 flex flex-wrap items-center gap-2">
                {lead.score_version === "v2_pilot" ? (
                  <>
                    <TierBadge tier={lead.priority_tier} />
                    <ServiceFitBadge fit={entity.service_fit} />
                  </>
                ) : (
                  <span className="border border-[#0B4FFF]/30 bg-[#0B4FFF]/5 px-2 py-0.5 font-mono text-xs font-semibold text-[#0B4FFF]">
                    Score {lead.score_total.toFixed(1)}
                  </span>
                )}
                <CifMark
                  cif={entity.cif}
                  status={entity.cif_verification_status}
                />
              </div>
              <p className="mt-1 font-mono text-xs text-[#232323]/60">
                {(entity.vertical_key ?? "generico_otros").replaceAll("_", " ")}
                {entity.cif && !isUnverifiedCif(entity.cif_verification_status)
                  ? ` · ${entity.cif}`
                  : ""}
              </p>
              {unverifiedSources.length > 0 && (
                <ul className="mt-2 space-y-1 text-xs text-[#9A3412]">
                  {unverifiedSources.map(([key, source]) => (
                    <li key={key}>
                      Candidato no verificado ({sourceKindLabel(source.source_kind)}):{" "}
                      {source.value}
                      {isHttpUrl(source.url) && (
                        <>
                          {" "}
                          ·{" "}
                          <a
                            href={source.url}
                            target="_blank"
                            rel="noreferrer"
                            className="underline"
                          >
                            fuente
                          </a>
                        </>
                      )}
                    </li>
                  ))}
                </ul>
              )}
            </div>
            <p className="font-mono text-xs uppercase text-[#232323]/50">
              {cifStatusLabel(entity.cif_verification_status)}
            </p>
          </div>

          <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
            <div>
              <dt className="font-mono text-[10px] uppercase text-[#232323]/50">
                Ubicación
              </dt>
              <dd>{entity.location_label ?? "—"}</dd>
            </div>
            <div>
              <dt className="font-mono text-[10px] uppercase text-[#232323]/50">
                Tamaño estimado
              </dt>
              <dd>{estimatedSizeLabel(entity.estimated_size)}</dd>
            </div>
            <div>
              <dt className="font-mono text-[10px] uppercase text-[#232323]/50">
                Teléfono / email
              </dt>
              <dd>{entity.contact_phone ?? entity.contact_email ?? "—"}</dd>
            </div>
            <div>
              <dt className="font-mono text-[10px] uppercase text-[#232323]/50">
                Estado
              </dt>
              <dd className="capitalize">{lead.status.replaceAll("_", " ")}</dd>
            </div>
          </dl>
          {entity.website && (
            <a
              href={entity.website}
              target="_blank"
              rel="noreferrer"
              className="mt-4 inline-block text-xs text-[#0B4FFF] hover:underline"
            >
              Visitar sitio web
            </a>
          )}
        </header>

        <div className="grid gap-6 lg:grid-cols-[minmax(0,1.5fr)_minmax(320px,1fr)]">
          <div className="space-y-6">
            <section className="border border-[#232323]/15 bg-white p-5">
              <p className="font-mono text-[11px] uppercase tracking-widest text-[#0B4FFF]">
                Warm Intro Engine
              </p>
              <h2 className="mt-1 text-lg font-semibold">Rutas de entrada</h2>
              {paths.length > 0 ? (
                <ul className="mt-4 space-y-3">
                  {paths.map((path, index) => (
                    <li
                      key={`${path.path_entity_ids.join("-")}-${index}`}
                      className="border border-[#232323]/10 bg-[#F0EFE3]/40 p-3"
                    >
                      <p className="font-mono text-[11px] uppercase text-[#232323]/60">
                        Grado {path.degree} · Confianza mínima{" "}
                        {Math.round(path.min_confidence * 100)}%
                      </p>
                      <p className="mt-1 text-sm font-medium">
                        {path.path_names.join(" → ")}
                      </p>
                      {path.path_relations.length > 0 && (
                        <p className="mt-1 text-xs text-[#232323]/60">
                          Vínculos: {path.path_relations.join(" · ")}
                        </p>
                      )}
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="mt-3 text-sm text-[#232323]/60">
                  No se han encontrado rutas cálidas para esta empresa.
                </p>
              )}
            </section>

            <section className="border border-[#232323]/15 bg-white p-5">
              <h2 className="text-sm font-semibold">Señales detectadas</h2>
              {signals.length > 0 ? (
                <ul className="mt-3 divide-y divide-[#232323]/10">
                  {signals.map((signal) => (
                    <li key={signal.id} className="py-3 first:pt-0 last:pb-0">
                      <p className="text-sm">{signal.summary}</p>
                      <p className="mt-1 font-mono text-[11px] text-[#232323]/55">
                        {signalLabel(signal.signal_type)} ·{" "}
                        {formatUtcDate(signal.detected_at)}
                        {!signal.is_active && " · Inactiva"}
                      </p>
                      {signal.source_url && (
                        <a
                          href={signal.source_url}
                          target="_blank"
                          rel="noreferrer"
                          className="mt-1 inline-block text-xs text-[#0B4FFF] hover:underline"
                        >
                          Ver fuente
                        </a>
                      )}
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="mt-2 text-sm text-[#232323]/60">
                  Este lead todavía no tiene señales asociadas.
                </p>
              )}
            </section>

            <section className="border border-[#232323]/15 bg-white p-5">
              <h2 className="text-sm font-semibold">Madurez administrativa</h2>
              <dl className="mt-3 grid gap-3 text-sm sm:grid-cols-2">
                <div>
                  <dt className="font-mono text-[10px] uppercase text-[#232323]/50">
                    Banda de empleados
                  </dt>
                  <dd>{employeeBandLabel(maturity.employee_band)}</dd>
                  {maturity.employee_band_source && (
                    <dd className="mt-1 text-xs text-[#232323]/60">
                      Fuente: {maturity.employee_band_source}
                    </dd>
                  )}
                </div>
                <div>
                  <dt className="font-mono text-[10px] uppercase text-[#232323]/50">
                    Auditor
                  </dt>
                  <dd>{triStateLabel(maturity.has_auditor)}</dd>
                </div>
                <div>
                  <dt className="font-mono text-[10px] uppercase text-[#232323]/50">
                    Contable interna
                  </dt>
                  <dd>{triStateLabel(maturity.has_internal_accounting)}</dd>
                </div>
                <div>
                  <dt className="font-mono text-[10px] uppercase text-[#232323]/50">
                    RRHH interno
                  </dt>
                  <dd>{triStateLabel(maturity.has_internal_hr)}</dd>
                </div>
                <div>
                  <dt className="font-mono text-[10px] uppercase text-[#232323]/50">
                    DPD
                  </dt>
                  <dd>{triStateLabel(maturity.has_dpd)}</dd>
                </div>
              </dl>
            </section>

            <section className="border border-[#232323]/15 bg-white p-5">
              <h2 className="text-sm font-semibold">Ángulos comerciales</h2>
              {angles.length > 0 ? (
                <div className="mt-3 grid gap-4 md:grid-cols-2">
                  <div>
                    <h3 className="font-mono text-[11px] uppercase text-[#0B4FFF]">
                      Hechos verificados
                    </h3>
                    <ul className="mt-2 space-y-3 text-sm">
                      {angles.map((angle) => (
                        <li key={`hecho-${angle.title}`}>
                          <p className="font-medium">{plainCommercialText(angle.title)}</p>
                          {angle.facts.length > 0 ? (
                            <ul className="mt-1 list-disc pl-4 text-[#232323]/80">
                              {angle.facts.map((fact) => (
                                <li key={fact}>{plainCommercialText(fact)}</li>
                              ))}
                            </ul>
                          ) : (
                            <p className="mt-1 text-xs text-[#232323]/50">
                              Sin hechos en este ángulo
                            </p>
                          )}
                        </li>
                      ))}
                    </ul>
                  </div>
                  <div>
                    <h3 className="font-mono text-[11px] uppercase text-[#9A3412]">
                      Hipótesis
                    </h3>
                    <ul className="mt-2 space-y-3 text-sm">
                      {angles.map((angle) => (
                        <li key={`hipotesis-${angle.title}`}>
                          <p className="font-medium">{plainCommercialText(angle.title)}</p>
                          {angle.hypotheses.length > 0 ? (
                            <ul className="mt-1 list-disc pl-4 text-[#232323]/80">
                              {angle.hypotheses.map((item) => (
                                <li key={item}>{plainCommercialText(item)}</li>
                              ))}
                            </ul>
                          ) : (
                            <p className="mt-1 text-xs text-[#232323]/50">
                              Sin hipótesis en este ángulo
                            </p>
                          )}
                          {angle.offer && (
                            <p className="mt-1 text-xs text-[#232323]/60">
                              Oferta: {plainCommercialText(angle.offer)}
                            </p>
                          )}
                        </li>
                      ))}
                    </ul>
                  </div>
                </div>
              ) : (
                <p className="mt-2 text-sm text-[#232323]/60">
                  Esta ficha no tiene ángulos comerciales estructurados.
                </p>
              )}
            </section>

            <section className="border border-[#232323]/15 bg-white p-5">
              <h2 className="text-sm font-semibold">Relaciones</h2>
              <p className="mt-1 text-xs text-[#232323]/55">
                Aristas en las que esta entidad es origen o destino. Las rutas
                cálidas de arriba siguen saliendo de las anclas.
              </p>
              {relationEdges.length > 0 ? (
                <ul className="mt-3 divide-y divide-[#232323]/10">
                  {relationEdges.map((edge) => {
                    const outbound = edge.source_entity_id === entity.id;
                    const otherId = outbound
                      ? edge.target_entity_id
                      : edge.source_entity_id;
                    const other = counterpartById.get(otherId);
                    return (
                      <li key={edge.id} className="py-3 first:pt-0 last:pb-0">
                        <p className="text-sm font-medium">
                          {relationshipLabel(edge.relationship_type)}
                          {" · "}
                          {other?.name ?? "Nodo sin nombre"}
                        </p>
                        <p className="mt-1 font-mono text-[11px] text-[#232323]/55">
                          {layerLabel(edge.layer)} ·{" "}
                          {outbound ? "sale de esta ficha" : "entra en esta ficha"}
                        </p>
                        {edge.notes && (
                          <p className="mt-1 text-xs text-[#232323]/70">
                            {plainCommercialText(edge.notes)}
                          </p>
                        )}
                        {isHttpUrl(edge.public_source) ? (
                          <a
                            href={edge.public_source}
                            target="_blank"
                            rel="noreferrer"
                            className="mt-1 inline-block text-xs text-[#0B4FFF] hover:underline"
                          >
                            Fuente pública
                          </a>
                        ) : (
                          <p className="mt-1 text-xs text-[#232323]/60">
                            {edge.public_source}
                          </p>
                        )}
                      </li>
                    );
                  })}
                </ul>
              ) : (
                <p className="mt-2 text-sm text-[#232323]/60">
                  No hay relaciones públicas registradas.
                </p>
              )}
            </section>
          </div>

          <LeadDetailActions
            leadId={lead.id}
            targetEntityId={entity.id}
            currentStatus={lead.status}
            anchors={anchors}
          />
        </div>
      </div>
    </main>
  );
}

export default function LeadDetailPage({ params }: Props) {
  return (
    <Suspense
      fallback={
        <main className="flex min-h-screen items-center justify-center bg-[#F0EFE3] font-mono text-xs text-[#232323]/60">
          Cargando ficha de empresa...
        </main>
      }
    >
      <LeadDetailLoader params={params} />
    </Suspense>
  );
}
