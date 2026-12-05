-- =============================================================================
-- 0003_pilot_enrichment.sql
-- Enriquecimiento aditivo a partir del piloto Semana 0 (mapa de fuentes vivas).
-- No modifica 0001_initial_schema.sql ni 0002_relationship_notes.sql.
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. Nuevos valores de signal_type (solo ADD VALUE; sin inserts en esta migración)
-- -----------------------------------------------------------------------------
alter type public.signal_type add value if not exists 'compliance_web_roto';
alter type public.signal_type add value if not exists 'cambio_denominacion_control';
alter type public.signal_type add value if not exists 'relevo_grupo_familiar';
alter type public.signal_type add value if not exists 'regimen_intermediacion';
alter type public.signal_type add value if not exists 'contratacion_cataluna';
alter type public.signal_type add value if not exists 'aval_ico_garantia';
alter type public.signal_type add value if not exists 'subvencion_minimis';

-- -----------------------------------------------------------------------------
-- 2. Columnas de entidades (piloto comercial)
-- -----------------------------------------------------------------------------
alter table public.entities
  add column if not exists cif_verification_status text
    check (
      cif_verification_status is null
      or cif_verification_status in (
        'verified',
        'provided_unverified',
        'discrepant',
        'missing'
      )
    ),
  add column if not exists service_fit text
    check (
      service_fit is null
      or service_fit in (
        'gestoria_integral',
        'apoyo_especializado',
        'cualificar',
        'descartar'
      )
    ),
  add column if not exists admin_maturity jsonb not null default '{}'::jsonb,
  add column if not exists field_sources jsonb not null default '{}'::jsonb,
  add column if not exists commercial_angles jsonb not null default '[]'::jsonb;

comment on column public.entities.admin_maturity is
  'Madurez administrativa: has_auditor, has_internal_accounting, has_internal_hr, has_dpd, employee_band, employee_band_source';
comment on column public.entities.field_sources is
  'Trazabilidad URL-por-campo: {field: {value, url, source_kind}}';
comment on column public.entities.commercial_angles is
  'Ángulos comerciales estructurados: [{title, facts[], hypotheses[], offer}]';

-- El UNIQUE de cif admite varios NULL. Sin este índice, dos ingests de la misma
-- entidad sin CIF (Liana, Veterinaris, anclas, hubs) insertarían filas duplicadas.
create unique index if not exists idx_entities_branch_norm_name_null_cif
  on public.entities (branch_id, normalized_name)
  where cif is null;

-- -----------------------------------------------------------------------------
-- 3. Señales: clave de deduplicación idempotente
-- -----------------------------------------------------------------------------
alter table public.signals
  add column if not exists dedupe_key text;

create unique index if not exists idx_signals_entity_type_dedupe
  on public.signals (entity_id, signal_type, dedupe_key)
  where dedupe_key is not null;

-- -----------------------------------------------------------------------------
-- 4. Leads: doble eje (prioridad piloto) sin tocar score_total v1
-- -----------------------------------------------------------------------------
alter table public.leads
  add column if not exists priority_tier text
    check (
      priority_tier is null
      or priority_tier in ('tier_1', 'tier_2', 'tier_3')
    ),
  add column if not exists priority_score numeric(5,2)
    check (priority_score is null or (priority_score >= 0 and priority_score <= 100));

-- -----------------------------------------------------------------------------
-- 5. Pesos scoring v2_pilot (intensidad de señal; no hardcodeados en Python)
-- -----------------------------------------------------------------------------
insert into public.scoring_weights (version, feature_key, max_weight, decay_lambda, rationale) values
  ('v2_pilot', 'control_change',       28.00, 0.0050, 'Cambio de denominacion / control / unipersonalidad'),
  ('v2_pilot', 'family_succession',    24.00, 0.0050, 'Relevo familiar o cooperativa a SL'),
  ('v2_pilot', 'compliance_rot',       18.00, 0.0080, 'CIF discrepante, LOPD derogada, web caida o hackeada'),
  ('v2_pilot', 'public_contracts',     16.00, 0.0020, 'Volumen Socrata / TED alineado por NIF'),
  ('v2_pilot', 'grant_signal',         12.00, 0.0030, 'BDNS subvencion / minimis / aval (ayudaEquivalente)'),
  ('v2_pilot', 'newco_compliance',     14.00, 0.0040, 'Constitucion reciente (>=2023) con compliance_web_roto'),
  ('v2_pilot', 'size_band_bonus',      10.00, 0.0000, 'Tramo plantilla oficial Kit Digital / Kit Consulting'),
  ('v2_pilot', 'service_complexity',    8.00, 0.0000, 'Auditor, RRHH, DPD, e-commerce o grupo declarado')
on conflict (version, feature_key) do update
set
  max_weight = excluded.max_weight,
  decay_lambda = excluded.decay_lambda,
  rationale = excluded.rationale,
  is_active = true;
