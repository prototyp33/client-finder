import assert from "node:assert/strict";
import test from "node:test";
import {
  LEAD_STATUSES,
  PIPELINE_COLUMNS,
  leadStatusSchema,
  moveLeadStatus,
} from "./pipeline.ts";

const leads = [
  { id: "a", status: "detectado" },
  { id: "b", status: "propuesta" },
];

test("el esquema Zod acepta el enum comercial y rechaza valores ajenos", () => {
  assert.deepEqual(leadStatusSchema.options, [...LEAD_STATUSES]);
  assert.equal(leadStatusSchema.safeParse("cliente").success, true);
  assert.equal(leadStatusSchema.safeParse("frio").success, false);
});

test("las columnas del pipeline dejan descartado fuera del flujo", () => {
  assert.deepEqual(PIPELINE_COLUMNS, [
    "detectado",
    "enriquecido",
    "ruta_identificada",
    "contactado",
    "diagnostico",
    "propuesta",
    "cliente",
  ]);
  assert.equal(
    (PIPELINE_COLUMNS as readonly string[]).includes("descartado"),
    false
  );
});

test("mover un lead cambia solo su columna y conserva el resto", () => {
  const moved = moveLeadStatus(leads, "a", "contactado");
  assert.deepEqual(
    moved.map((lead) => lead.status),
    ["contactado", "propuesta"]
  );
  assert.equal(leads[0]?.status, "detectado");
});

test("un estado desconocido no mueve la tarjeta", () => {
  assert.throws(() => moveLeadStatus(leads, "a", "ganado"), /Estado no válido/);
});

test("mover a la misma columna devuelve la misma lista", () => {
  assert.equal(moveLeadStatus(leads, "b", "propuesta"), leads);
});
