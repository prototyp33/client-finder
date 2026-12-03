import { Suspense } from "react";
import { PipelineBoard } from "@/components/PipelineBoard";
import { loadCommercialBoard } from "@/lib/leads";

async function PipelineLoader() {
  const board = await loadCommercialBoard();
  return <PipelineBoard {...board} />;
}

export default function PipelinePage() {
  return (
    <Suspense
      fallback={
        <div className="flex min-h-screen items-center justify-center bg-[#F0EFE3] font-mono text-xs text-[#232323]/60">
          Cargando pipeline...
        </div>
      }
    >
      <PipelineLoader />
    </Suspense>
  );
}
