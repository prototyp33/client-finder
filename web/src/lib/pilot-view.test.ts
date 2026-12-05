import assert from "node:assert/strict";
import test from "node:test";
import {
  cifMarkText,
  comparePilotLeads,
  estimatedSizeLabel,
  isUnverifiedCif,
  networkRoleLabel,
  parseAdminMaturity,
  parseCommercialAngles,
  parseFieldSources,
  plainCommercialText,
  signalLabel,
  sourceKindLabel,
} from "./pilot-view.ts";

test("ordena tier ascendente y deja los nulos al final", () => {
  const rows = [
    { priority_tier: null, priority_score: 90 },
    { priority_tier: "tier_2", priority_score: 10 },
    { priority_tier: "tier_1", priority_score: 20 },
    { priority_tier: "tier_1", priority_score: 80 },
    { priority_tier: "tier_1", priority_score: null },
  ];
  const ordered = [...rows].sort(comparePilotLeads);
  assert.deepEqual(
    ordered.map((row) => [row.priority_tier, row.priority_score]),
    [
      ["tier_1", 80],
      ["tier_1", 20],
      ["tier_1", null],
      ["tier_2", 10],
      [null, 90],
    ]
  );
});

test("tolera jsonb nulo o de filas v1", () => {
  assert.equal(parseAdminMaturity(null).employee_band, null);
  assert.equal(parseAdminMaturity([]).has_auditor, null);
  assert.deepEqual(parseCommercialAngles(null), []);
  assert.deepEqual(parseCommercialAngles({ title: "no es lista" }), []);
  assert.deepEqual(parseFieldSources(null), {});
});

test("separa hechos e hipótesis y no trata un CIF discrepante como verificado", () => {
  const angles = parseCommercialAngles([
    {
      title: "Web rota",
      facts: ["HTTP 500"],
      hypotheses: ["Posible hackeo"],
      offer: "Revisión LSSI",
    },
  ]);
  assert.equal(angles[0]?.facts[0], "HTTP 500");
  assert.equal(angles[0]?.hypotheses[0], "Posible hackeo");
  assert.equal(isUnverifiedCif("discrepant"), true);
  assert.equal(isUnverifiedCif("missing"), true);
  assert.equal(isUnverifiedCif("verified"), false);
  assert.equal(signalLabel("contratacion_cataluna"), "Contratación pública catalana");
  assert.equal(
    cifMarkText("B61688008", "provided_unverified"),
    "B61688008 · facilitado · sin verificar"
  );
  assert.equal(estimatedSizeLabel("large_40_plus"), "Más de 40 empleados");
  assert.equal(estimatedSizeLabel("micro_1_2"), "1–2 empleados");
  assert.equal(sourceKindLabel("aviso_legal"), "Aviso legal");
  assert.equal(sourceKindLabel("agregador_secundaria"), "Agregador (secundaria)");
  assert.equal(networkRoleLabel("promoter_client"), "Cliente promotor");
  assert.equal(networkRoleLabel("internal_team"), "Equipo interno");
  assert.equal(
    plainCommercialText("**Oferta** con sin_evidencia"),
    "Oferta con sin evidencia"
  );
});
