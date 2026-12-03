import { Suspense } from "react";
import { LeadsDashboard } from "@/components/LeadsDashboard";
import { loadCommercialBoard } from "@/lib/leads";

async function DashboardLoader() {
  const board = await loadCommercialBoard();
  return <LeadsDashboard {...board} />;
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
