import {
  cifMarkText,
  serviceFitLabel,
  tierLabel,
} from "@/lib/pilot-view";

export function TierBadge({ tier }: { tier: string | null }) {
  const emphasis = tier === "tier_1";
  return (
    <span
      className={`inline-block border px-1.5 py-0.5 font-mono text-[10px] uppercase ${
        emphasis
          ? "border-[#0B4FFF] bg-[#0B4FFF]/10 text-[#0B4FFF]"
          : "border-[#232323]/25 text-[#232323]"
      }`}
    >
      {tierLabel(tier)}
    </span>
  );
}

export function ServiceFitBadge({ fit }: { fit: string | null }) {
  return (
    <span className="inline-block max-w-full border border-[#232323]/20 px-1.5 py-0.5 text-right font-mono text-[10px] uppercase leading-tight text-[#232323]/80">
      {serviceFitLabel(fit)}
    </span>
  );
}

export function CifMark({
  cif,
  status,
}: {
  cif: string | null;
  status: string | null;
}) {
  const unverified = status === "missing" || status === "discrepant";
  return (
    <span
      className={
        unverified
          ? "font-mono text-xs font-medium text-[#9A3412]"
          : "font-mono text-xs text-[#232323]/60"
      }
    >
      {cifMarkText(cif, status)}
    </span>
  );
}
