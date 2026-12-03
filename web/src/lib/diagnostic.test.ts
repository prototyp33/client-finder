import assert from "node:assert/strict";
import test from "node:test";
import {
  RED_FLAGS,
  detectRedFlags,
  diagnosticSchema,
  getBrand,
  type DiagnosticAnswers,
} from "./diagnostic.ts";

const cleanAnswers: DiagnosticAnswers = {
  companyName: "Taller Ejemplo SL",
  cif: "",
  contactName: "Ana Puig",
  contactEmail: "ana@example.com",
  contactPhone: "",
  invoicingMethod: "programa",
  verifactuAwareness: "preparado",
  monthClose: "gestoria",
  weeklyAdminHours: "menos_de_2",
  taxIncidents: "ninguno",
  invoiceVolume: "de_20_a_100",
  recordsLocation: "nube",
  lssiConsent: true,
};

test("solo acepta las sedes solfico y 5sentits", () => {
  assert.equal(getBrand("solfico")?.displayName, "Solfico S.L.");
  assert.equal(getBrand("5sentits")?.municipality, "Molins de Rei");
  assert.equal(getBrand("otra"), null);
});

test("sin fricción no marca ninguna bandera", () => {
  assert.deepEqual(detectRedFlags(cleanAnswers), []);
});

test("un perfil manual dispara las 4 banderas, sin duplicar la de facturación", () => {
  const flags = detectRedFlags({
    ...cleanAnswers,
    invoicingMethod: "excel_word",
    recordsLocation: "papel",
    verifactuAwareness: "no_lo_conoce",
    monthClose: "propiedad",
    weeklyAdminHours: "mas_de_5",
    taxIncidents: "varios",
  });
  assert.deepEqual(flags, [...RED_FLAGS]);
});

test("el consentimiento LSSI desmarcado no pasa la validación", () => {
  const parsed = diagnosticSchema.safeParse({
    ...cleanAnswers,
    lssiConsent: false,
  });
  assert.equal(parsed.success, false);
});

test("rechaza una respuesta fuera del cuestionario", () => {
  const parsed = diagnosticSchema.safeParse({
    ...cleanAnswers,
    invoicingMethod: "whatsapp",
  });
  assert.equal(parsed.success, false);
});
