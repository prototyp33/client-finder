import { Suspense } from "react";
import Link from "next/link";
import { notFound, redirect } from "next/navigation";
import { LeadDetailActions } from "@/components/LeadDetailActions";
import { createClient } from "@/lib/supabase/server";

interface Props {
  params: Promise<{ id: string }>;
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
      "id,branch_id,status,score_total,best_graph_degree,is_vetoed,entity_id,created_at,next_followup_at,notes"
    )
    .eq("id", id)
    .maybeSingle();

  if (leadError) {
    throw new Error(`No se pudo cargar el lead: ${leadError.message}`);
  }
  if (!lead) notFound();

  const [
    { data: entity, error: entityError },
    { data: signals, error: signalsError },
    { data: anchors, error: anchorsError },
    { data: paths, error: pathsError },
    { data: branch, error: branchError },
  ] = await Promise.all([
    supabase
      .from("entities")
      .select(
        "id,name,cif,vertical_key,location_label,estimated_size,digital_maturity,contact_phone,contact_email,website,network_role"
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
  if (!entity) notFound();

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
              <p className="mt-1 font-mono text-xs text-[#232323]/60">
                {entity.cif ?? "CIF pendiente"} ·{" "}
                {(entity.vertical_key ?? "generico_otros").replaceAll("_", " ")}
              </p>
            </div>
            <p className="border border-[#0B4FFF]/30 bg-[#0B4FFF]/5 px-3 py-2 font-mono text-sm font-semibold text-[#0B4FFF]">
              Score {lead.score_total.toFixed(1)}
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
              <dd>{entity.estimated_size ?? "—"}</dd>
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
                        {signal.signal_type.replaceAll("_", " ")} ·{" "}
                        {new Date(signal.detected_at).toLocaleDateString(
                          "es-ES",
                          { timeZone: "UTC" }
                        )}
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
