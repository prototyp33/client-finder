"use client";

import { useState, type FormEvent } from "react";
import {
  RED_FLAGS,
  RED_FLAG_LABEL,
  detectRedFlags,
  diagnosticSchema,
  type DiagnosticAnswers,
  type RedFlag,
} from "@/lib/diagnostic";

const QUESTIONS: {
  name: keyof DiagnosticAnswers;
  legend: string;
  options: { value: string; label: string }[];
}[] = [
  {
    name: "invoicingMethod",
    legend: "¿Cómo emitís las facturas hoy?",
    options: [
      { value: "programa", label: "Con un programa de facturación" },
      { value: "excel_word", label: "Excel o Word" },
      { value: "papel", label: "Papel o talonario" },
    ],
  },
  {
    name: "verifactuAwareness",
    legend: "¿Tenéis un plan para adaptaros a VeriFactu?",
    options: [
      { value: "preparado", label: "Sí, ya está decidido y en marcha" },
      { value: "lo_ha_oido", label: "Lo hemos oído, sin fecha ni responsable" },
      { value: "no_lo_conoce", label: "No sabemos si nos afecta" },
    ],
  },
  {
    name: "monthClose",
    legend: "¿Quién cierra facturas, cobros e impuestos cada mes?",
    options: [
      { value: "gestoria", label: "La gestoría, con la documentación a tiempo" },
      { value: "equipo_interno", label: "Una persona del equipo" },
      { value: "propiedad", label: "La propiedad, fuera de horario" },
    ],
  },
  {
    name: "weeklyAdminHours",
    legend: "¿Cuántas horas semanales se van en ese trabajo?",
    options: [
      { value: "menos_de_2", label: "Menos de 2" },
      { value: "de_2_a_5", label: "Entre 2 y 5" },
      { value: "mas_de_5", label: "Más de 5" },
    ],
  },
  {
    name: "taxIncidents",
    legend: "En el último año, ¿ha habido retrasos, requerimientos o cuentas sin depositar?",
    options: [
      { value: "ninguno", label: "No" },
      { value: "uno", label: "Una vez" },
      { value: "varios", label: "Más de una vez" },
    ],
  },
  {
    name: "invoiceVolume",
    legend: "¿Cuántas facturas emitís al mes, aproximadamente?",
    options: [
      { value: "menos_de_20", label: "Menos de 20" },
      { value: "de_20_a_100", label: "Entre 20 y 100" },
      { value: "mas_de_100", label: "Más de 100" },
    ],
  },
  {
    name: "recordsLocation",
    legend: "¿Dónde está el archivo de facturas y justificantes?",
    options: [
      { value: "nube", label: "En la nube, ordenado" },
      { value: "ordenador_local", label: "En un ordenador de la oficina" },
      { value: "papel", label: "En carpetas de papel" },
    ],
  },
];

interface Props {
  displayName: string;
}

export function DiagnosticForm({ displayName }: Props) {
  const [error, setError] = useState<string | null>(null);
  const [flags, setFlags] = useState<RedFlag[] | null>(null);

  function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    const parsed = diagnosticSchema.safeParse({
      companyName: form.get("companyName"),
      cif: form.get("cif"),
      contactName: form.get("contactName"),
      contactEmail: form.get("contactEmail"),
      contactPhone: form.get("contactPhone"),
      invoicingMethod: form.get("invoicingMethod"),
      verifactuAwareness: form.get("verifactuAwareness"),
      monthClose: form.get("monthClose"),
      weeklyAdminHours: form.get("weeklyAdminHours"),
      taxIncidents: form.get("taxIncidents"),
      invoiceVolume: form.get("invoiceVolume"),
      recordsLocation: form.get("recordsLocation"),
      lssiConsent: form.get("lssiConsent") === "on",
    });

    if (!parsed.success) {
      setFlags(null);
      setError(parsed.error.issues[0]?.message ?? "Revisa las respuestas.");
      return;
    }

    setError(null);
    setFlags(detectRedFlags(parsed.data));
  }

  return (
    <form onSubmit={onSubmit} className="space-y-8" noValidate>
      <fieldset className="space-y-4 border border-[#232323]/15 bg-white p-5">
        <legend className="px-1 font-mono text-[11px] uppercase tracking-wider text-[#232323]/60">
          Empresa y contacto
        </legend>
        <Field label="Empresa" name="companyName" required />
        <Field label="CIF" name="cif" />
        <Field label="Persona de contacto" name="contactName" required />
        <Field label="Email" name="contactEmail" type="email" required />
        <Field label="Teléfono" name="contactPhone" type="tel" />
      </fieldset>

      {QUESTIONS.map((question, index) => (
        <fieldset key={question.name} className="space-y-2 border border-[#232323]/15 bg-white p-5">
          <legend className="px-1 text-sm font-medium">
            {index + 1}. {question.legend}
          </legend>
          {question.options.map((option) => (
            <label key={option.value} className="flex items-start gap-2 text-sm">
              <input
                type="radio"
                name={question.name}
                value={option.value}
                required
                className="mt-1 accent-[#0B4FFF]"
              />
              <span>{option.label}</span>
            </label>
          ))}
        </fieldset>
      ))}

      <label className="flex items-start gap-3 border border-[#232323]/15 bg-white p-5 text-sm">
        <input
          type="checkbox"
          name="lssiConsent"
          required
          className="mt-1 accent-[#0B4FFF]"
        />
        <span>
          Acepto que {displayName} me contacte por email o teléfono sobre el
          resultado de este diagnóstico. Este consentimiento no autoriza envíos
          comerciales masivos.
        </span>
      </label>

      {error && (
        <p role="alert" className="border border-red-300 bg-red-50 px-3 py-2 text-sm text-red-700">
          {error}
        </p>
      )}

      <button
        type="submit"
        className="bg-[#232323] px-5 py-2.5 text-xs uppercase tracking-wider text-white hover:bg-[#0B4FFF]"
      >
        Detectar señales
      </button>

      {flags && (
        <section aria-label="Señales detectadas" className="border border-[#232323]/15 bg-white p-5">
          <h2 className="font-mono text-[11px] uppercase tracking-wider text-[#232323]/60">
            Señales detectadas
          </h2>
          <ul className="mt-3 space-y-2">
            {RED_FLAGS.map((flag) => {
              const active = flags.includes(flag);
              return (
                <li key={flag} className="flex items-start gap-2 text-sm">
                  <span
                    aria-hidden="true"
                    className={`mt-1 inline-block h-2.5 w-2.5 ${
                      active ? "bg-[#0B4FFF]" : "bg-[#232323]/20"
                    }`}
                  />
                  <span className={active ? "font-medium" : "text-[#232323]/45"}>
                    {RED_FLAG_LABEL[flag]}
                    <span className="sr-only">{active ? " (detectada)" : " (no detectada)"}</span>
                  </span>
                </li>
              );
            })}
          </ul>
          <p className="mt-4 text-xs text-[#232323]/60">
            {flags.length === 0
              ? "Ninguna de las cuatro señales operativas aparece en estas respuestas."
              : `${flags.length} de 4 señales operativas.`}
          </p>
        </section>
      )}
    </form>
  );
}

function Field({
  label,
  name,
  type = "text",
  required = false,
}: {
  label: string;
  name: string;
  type?: string;
  required?: boolean;
}) {
  return (
    <label className="block text-sm">
      <span className="mb-1 block text-xs uppercase tracking-wider text-[#232323]/60">
        {label}
      </span>
      <input
        name={name}
        type={type}
        required={required}
        className="w-full border border-[#232323]/25 px-3 py-2 focus:border-[#0B4FFF] focus:outline-none"
      />
    </label>
  );
}
