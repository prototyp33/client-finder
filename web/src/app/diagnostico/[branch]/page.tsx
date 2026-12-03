import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { DiagnosticForm } from "@/components/DiagnosticForm";
import { BRANCH_IDS, getBrand } from "@/lib/diagnostic";

interface Props {
  params: Promise<{ branch: string }>;
}

export function generateStaticParams() {
  return BRANCH_IDS.map((branch) => ({ branch }));
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { branch } = await params;
  const brand = getBrand(branch);
  if (!brand) return { title: "Diagnóstico" };
  return {
    title: `Diagnóstico VeriFactu · ${brand.displayName}`,
    description: `Test de fricción administrativa y VeriFactu de ${brand.displayName}.`,
  };
}

export default async function DiagnosticPage({ params }: Props) {
  const { branch } = await params;
  const brand = getBrand(branch);
  if (!brand) notFound();

  return (
    <main className="min-h-screen bg-[#F0EFE3] px-4 py-10 text-[#232323]">
      <article className="mx-auto max-w-2xl">
        <header className="mb-8 border-b border-[#232323]/15 pb-6">
          <p className="font-mono text-[11px] uppercase tracking-widest text-[#232323]/60">
            {brand.displayName} · {brand.municipality}
          </p>
          <h1 className="mt-2 text-2xl font-semibold">
            Test de fricción administrativa y VeriFactu
          </h1>
          <p className="mt-3 max-w-xl text-sm leading-relaxed text-[#232323]/80">
            {brand.promise} Siete preguntas, unos tres minutos. El resultado
            señala cuatro situaciones que suelen trabar la gestión diaria.
          </p>
        </header>
        <DiagnosticForm displayName={brand.displayName} />
      </article>
    </main>
  );
}
