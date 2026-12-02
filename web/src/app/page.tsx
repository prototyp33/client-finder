import { Suspense } from "react";
import { redirect } from "next/navigation";
import { LeadsDashboard, type LeadRow } from "@/components/LeadsDashboard";
import { createClient } from "@/lib/supabase/server";

async function DashboardLoader() {
  const supabase = await createClient();
  const {
    data: { user },
    error: authError,
  } = await supabase.auth.getUser();

  if (authError && authError.name !== "AuthSessionMissingError") {
    throw new Error(`No se pudo verificar la sesión: ${authError.message}`);
  }
  if (!user) {
    redirect("/login");
  }

  const { data: memberships, error: membershipsError } = await supabase
    .from("branch_members")
    .select("branch_id")
    .eq("user_id", user.id);
  if (membershipsError) {
    throw new Error("No se pudieron cargar las sedes autorizadas.", {
      cause: membershipsError,
    });
  }

  const branchIds = memberships.map((membership) => membership.branch_id);
  let branches: { id: string; display_name: string; municipality: string }[] =
    [];
  let leads: LeadRow[] = [];

  if (branchIds.length > 0) {
    const { data: branchRows, error: branchesError } = await supabase
      .from("branches")
      .select("id,display_name,municipality")
      .in("id", branchIds);
    if (branchesError) {
      throw new Error("No se pudieron cargar las sedes.", {
        cause: branchesError,
      });
    }
    branches = branchRows;

    const { data: leadRows, error: leadsError } = await supabase
      .from("leads")
      .select(
        "id,branch_id,status,score_total,best_graph_degree,is_vetoed,entity_id"
      )
      .in("branch_id", branchIds)
      .order("score_total", { ascending: false });
    if (leadsError) {
      throw new Error("No se pudieron cargar los leads.", { cause: leadsError });
    }

    if (leadRows.length > 0) {
      const entityIds = leadRows.map((lead) => lead.entity_id);
      const [entitiesResult, signalsResult] = await Promise.all([
        supabase
          .from("entities")
          .select(
            "id,name,cif,vertical_key,location_label,estimated_size,contact_phone,contact_email"
          )
          .in("id", entityIds),
        supabase
          .from("signals")
          .select("id,entity_id,signal_type,summary,is_active")
          .in("entity_id", entityIds),
      ]);

      if (entitiesResult.error) {
        throw new Error("No se pudieron cargar las empresas de los leads.", {
          cause: entitiesResult.error,
        });
      }
      if (signalsResult.error) {
        throw new Error("No se pudieron cargar las señales de los leads.", {
          cause: signalsResult.error,
        });
      }

      const entitiesById = new Map(
        entitiesResult.data.map((entity) => [entity.id, entity])
      );
      const signalsByEntityId = new Map<
        string,
        (typeof signalsResult.data)[number][]
      >();
      for (const signal of signalsResult.data) {
        const entitySignals = signalsByEntityId.get(signal.entity_id) ?? [];
        entitySignals.push(signal);
        signalsByEntityId.set(signal.entity_id, entitySignals);
      }

      leads = leadRows.map((lead) => {
        const entity = entitiesById.get(lead.entity_id);
        if (!entity) {
          throw new Error(`No se encontró la empresa del lead ${lead.id}.`);
        }

        return {
          id: lead.id,
          branch_id: lead.branch_id,
          status: lead.status,
          score_total: lead.score_total,
          best_graph_degree: lead.best_graph_degree,
          is_vetoed: lead.is_vetoed,
          entity: {
            ...entity,
            signals: signalsByEntityId.get(entity.id) ?? [],
          },
        };
      });
    }
  }

  return (
    <LeadsDashboard
      userEmail={user.email ?? "usuario"}
      branches={branches}
      leads={leads}
    />
  );
}

export default function HomePage() {
  return (
    <Suspense
      fallback={
        <div className="flex min-h-screen items-center justify-center bg-[#F0EFE3] font-mono text-xs text-[#232323]/60">
          Cargando panel multi-sede...
        </div>
      }
    >
      <DashboardLoader />
    </Suspense>
  );
}
