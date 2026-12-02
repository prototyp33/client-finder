-- =============================================================================
-- 0001_initial_schema.sql
-- Plataforma de Inteligencia Comercial y Grafo de Relaciones (Solfico & 5 Sentits)
-- =============================================================================

create extension if not exists "pgcrypto";

-- -----------------------------------------------------------------------------
-- 1. ENUMS
-- -----------------------------------------------------------------------------
create type public.entity_type as enum ('company', 'person', 'association');

create type public.network_role as enum (
  'internal_team',
  'promoter_client',
  'active_client',
  'prospect',
  'decisor',
  'association_hub'
);

create type public.data_origin as enum (
  'borme_public',
  'bdns_public',
  'placsp_contractes',
  'google_places',
  'job_board_public',
  'association_directory',
  'inbound_diagnostic',
  'manual_voluntary'
);

create type public.lead_status as enum (
  'detectado',
  'enriquecido',
  'ruta_identificada',
  'contactado',
  'diagnostico',
  'propuesta',
  'cliente',
  'descartado'
);

create type public.signal_type as enum (
  'borme_incumplimiento_cuentas',
  'empleo_administrativo',
  'borme_cambio_admin',
  'borme_ampliacion_capital',
  'borme_constitucion',
  'bdns_subvencion',
  'contrato_publico',
  'expansion_digital',
  'inbound_verifactu'
);

create type public.outreach_channel as enum (
  'warm_intro_request',
  'phone_call',
  'linkedin',
  'postal_mail',
  'in_person_visit',
  'email_with_consent'
);

create type public.draft_status as enum (
  'pending_review',
  'approved',
  'sent',
  'rejected'
);

-- -----------------------------------------------------------------------------
-- 2. SEDES Y CONTROL DE ACCESO MULTI-SEDE (RLS)
-- -----------------------------------------------------------------------------
create table public.branches (
  id text primary key check (id in ('solfico', '5sentits')),
  display_name text not null,
  municipality text not null,
  target_postal_prefixes text[] not null default '{}'
);

insert into public.branches (id, display_name, municipality, target_postal_prefixes) values
  ('solfico',  'Solfico S.L.', 'Vilanova i la Geltrú', array['08800','08810','08812','08870','08880','08720']),
  ('5sentits', '5 Sentits',    'Molins de Rei',        array['08750','08980','08754','08620','08780','08970']);

create table public.branch_members (
  user_id uuid not null references auth.users(id) on delete cascade,
  branch_id text not null references public.branches(id) on delete cascade,
  role text not null default 'member' check (role in ('admin', 'member', 'viewer')),
  created_at timestamptz not null default now(),
  primary key (user_id, branch_id)
);

create or replace function public.user_has_branch_access(target_branch text)
returns boolean
language sql
stable
security definer
set search_path = public
as $$select exists ( select 1 from public.branch_members bm where bm.user_id = auth.uid() and bm.branch_id = target_branch );$$;

-- -----------------------------------------------------------------------------
-- 3. PESOS DE SCORING V1 Y PRIORS HISTÓRICOS (CALIBRADOS CON CARTERA)
-- -----------------------------------------------------------------------------
create table public.scoring_weights (
  version text not null,
  feature_key text not null,
  max_weight numeric(5,2) not null check (max_weight >= 0),
  decay_lambda numeric(6,4) not null default 0.0000,
  rationale text,
  is_active boolean not null default true,
  primary key (version, feature_key)
);

insert into public.scoring_weights (version, feature_key, max_weight, decay_lambda, rationale) values
  ('v1_historical_prior', 'trigger_event',     22.00, 0.0100, 'Multiplicador bayesiano de urgencia con semivida ~69 dias'),
  ('v1_historical_prior', 'graph_distance',    20.00, 0.0000, 'Decaimiento por saltos (G1=20, G2=12, G3=6)'),
  ('v1_historical_prior', 'vertical_woe',      18.00, 0.0000, 'Calibrado con IV=0.1696 sobre 295 sociedades historicas'),
  ('v1_historical_prior', 'estimated_size',    12.00, 0.0000, 'Funcion campana optima en 3-40 empleados (proxy LTV)'),
  ('v1_historical_prior', 'company_age',       10.00, 0.0000, 'Curva supervivencia DIRCE + filtro contra SL efimeras'),
  ('v1_historical_prior', 'digital_maturity',   8.00, 0.0000, 'Fit tecnologico y friccion VeriFactu'),
  ('v1_historical_prior', 'public_traction',    6.00, 0.0020, 'Bonus asimetrico BDNS / PLACSP (no penaliza nulidad)'),
  ('v1_historical_prior', 'accessibility',      4.00, 0.0000, 'CIF validado + contacto operativo + decisor');

create table public.vertical_priors (
  vertical_key text primary key,
  historical_n int not null,
  bayesian_retention numeric(5,4) not null,
  woe numeric(6,3) not null,
  is_vetoed boolean not null default false,
  base_points numeric(5,2) not null
);

insert into public.vertical_priors (vertical_key, historical_n, bayesian_retention, woe, is_vetoed, base_points) values
  ('construccion_instalaciones_sl', 28, 0.9140,  0.817, false, 18.00),
  ('logistica_automocion_nautica',  14, 0.9040,  0.653, false, 18.00),
  ('inmobiliaria_inversion',        19, 0.8820,  0.402, false, 16.00),
  ('salud_clinicas_bienestar',      31, 0.8660,  0.266, false, 16.00),
  ('tech_consultoria_prof',         30, 0.8620,  0.229, false, 15.00),
  ('ingenieria_industria_tecnico',  26, 0.8440,  0.066, false, 15.00),
  ('generico_otros',               107, 0.7870, -0.264, false,  8.00),
  ('audiovisual_eventos_medios',    19, 0.7150, -0.813, false,  2.00),
  ('hosteleria_pequena_bazar',       0, 0.0000, -9.999, true,   0.00),
  ('rebu_cripto_dropshipping',       0, 0.0000, -9.999, true,   0.00);

-- -----------------------------------------------------------------------------
-- 4. GRAFO DE ENTIDADES Y RELACIONES (SOLO FUENTES PÚBLICAS Y VOLUNTARIAS)
-- -----------------------------------------------------------------------------
create table public.entities (
  id uuid primary key default gen_random_uuid(),
  branch_id text not null references public.branches(id),
  entity_type public.entity_type not null,
  network_role public.network_role not null default 'prospect',
  name text not null,
  normalized_name text not null,
  cif text unique, -- Solo empresas (validado con digito de control en Pydantic)
  vertical_key text references public.vertical_priors(vertical_key),
  founded_year int check (founded_year is null or (founded_year >= 1900 and founded_year <= 2100)),
  estimated_size text check (estimated_size in ('micro_1_2', 'small_3_10', 'medium_10_40', 'large_40_plus')),
  digital_maturity text check (digital_maturity in ('tecnofobica', 'clasica_modernizable', 'alta_erp')),
  postal_code text,
  location_label text, -- Poligono o direccion comercial publica
  website text,
  contact_phone text,
  contact_email text,
  data_origin public.data_origin not null,
  metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create index idx_entities_branch on public.entities(branch_id);
create index idx_entities_role on public.entities(network_role);
create index idx_entities_norm_name on public.entities(normalized_name);

create table public.relationships (
  id uuid primary key default gen_random_uuid(),
  branch_id text not null references public.branches(id),
  source_entity_id uuid not null references public.entities(id) on delete cascade,
  target_entity_id uuid not null references public.entities(id) on delete cascade,
  relationship_type text not null, -- ej: 'administrador_de', 'miembro_asociacion', 'mismo_poligono', 'conocido_equipo'
  layer smallint not null check (layer between 1 and 4), -- 1:Mercantil, 2:Profesional, 3:Social, 4:Personal/Asociacion
  confidence_score numeric(3,2) not null default 0.80 check (confidence_score > 0 and confidence_score <= 1),
  public_source text not null, -- URL BORME, directorio poligono o 'voluntary_team_note'
  verified_by_human boolean not null default false,
  created_at timestamptz not null default now(),
  constraint no_self_loop check (source_entity_id <> target_entity_id),
  constraint unique_edge unique (source_entity_id, target_entity_id, relationship_type)
);

create index idx_rel_source on public.relationships(source_entity_id);
create index idx_rel_target on public.relationships(target_entity_id);
create index idx_rel_branch on public.relationships(branch_id);

-- -----------------------------------------------------------------------------
-- 5. SEÑALES DE COMPRA, PIPELINE CRM Y OUTREACH HUMAN-IN-THE-LOOP
-- -----------------------------------------------------------------------------
create table public.signals (
  id uuid primary key default gen_random_uuid(),
  branch_id text not null references public.branches(id),
  entity_id uuid not null references public.entities(id) on delete cascade,
  signal_type public.signal_type not null,
  summary text not null,
  source_url text,
  detected_at timestamptz not null default now(),
  is_active boolean not null default true,
  raw_payload jsonb not null default '{}'::jsonb
);

create index idx_signals_entity on public.signals(entity_id);
create index idx_signals_branch_active on public.signals(branch_id, is_active);

create table public.leads (
  id uuid primary key default gen_random_uuid(),
  branch_id text not null references public.branches(id),
  entity_id uuid not null unique references public.entities(id) on delete cascade,
  status public.lead_status not null default 'detectado',
  is_vetoed boolean not null default false,
  score_total numeric(5,2) not null default 0.00 check (score_total >= 0 and score_total <= 100),
  score_version text not null default 'v1_historical_prior',
  score_breakdown jsonb not null default '{}'::jsonb,
  best_graph_degree smallint check (best_graph_degree in (1, 2, 3)),
  lssi_consent_at timestamptz, -- Obligatorio para email_with_consent
  lssi_consent_source text,
  next_followup_at timestamptz,
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create index idx_leads_branch_score on public.leads(branch_id, score_total desc);
create index idx_leads_status on public.leads(branch_id, status);

create table public.outreach_drafts (
  id uuid primary key default gen_random_uuid(),
  branch_id text not null references public.branches(id),
  lead_id uuid not null references public.leads(id) on delete cascade,
  channel public.outreach_channel not null,
  target_kind text not null check (target_kind in ('prospect', 'bridge_client')),
  subject text,
  draft_body text not null,
  status public.draft_status not null default 'pending_review',
  approved_by uuid references auth.users(id),
  approved_at timestamptz,
  sent_at timestamptz,
  created_at timestamptz not null default now(),
  constraint human_approval_before_send check (
    status <> 'sent' or (approved_by is not null and approved_at is not null)
  )
);

-- -----------------------------------------------------------------------------
-- 6. LEAD MAGNET INBOUND (TEST DE FRICCIÓN Y VERIFACTU)
-- -----------------------------------------------------------------------------
create table public.inbound_diagnostics (
  id uuid primary key default gen_random_uuid(),
  branch_id text not null references public.branches(id),
  company_name text not null,
  cif text,
  contact_name text not null,
  contact_email text not null,
  contact_phone text,
  lssi_consent_at timestamptz not null default now(), -- Consentimiento explicito obligatorio
  answers jsonb not null,
  red_flags_detected text[] not null default '{}', -- Las 4 banderas rojas operativas
  estimated_hours_lost_month numeric(5,1),
  verifactu_risk_level text check (verifactu_risk_level in ('bajo', 'medio', 'alto')),
  converted_lead_id uuid references public.leads(id),
  created_at timestamptz not null default now()
);

-- -----------------------------------------------------------------------------
-- 7. FUNCIÓN RECURSIVA DEL GRAFO (WARM INTRO ENGINE — HASTA 2 SALTOS)
-- -----------------------------------------------------------------------------
create or replace function public.find_warm_paths(
  p_target_entity_id uuid,
  p_branch_id text,
  p_max_hops int default 2,
  p_include_cross_branch boolean default true
)
returns table (
  degree int,
  path_entity_ids uuid[],
  path_names text[],
  path_relations text[],
  min_confidence numeric
)
language sql
stable
security definer
set search_path = public
as $$
  with recursive
  undirected_edges as (
    select source_entity_id as from_id, target_entity_id as to_id, relationship_type, confidence_score, branch_id
    from public.relationships
    union all
    select target_entity_id as from_id, source_entity_id as to_id, relationship_type, confidence_score, branch_id
    from public.relationships
  ),
  walk as (
    select
      e.id as current_id,
      0 as hops,
      array[e.id] as path_ids,
      array[e.name] as path_names,
      array[]::text[] as path_rels,
      1.00::numeric as min_conf
    from public.entities e
    where e.network_role in ('internal_team', 'promoter_client')
      and (p_include_cross_branch or e.branch_id = p_branch_id)

    union all

    select
      ue.to_id as current_id,
      w.hops + 1 as hops,
      array_append(w.path_ids, ue.to_id),
      array_append(w.path_names, e_next.name),
      array_append(w.path_rels, ue.relationship_type),
      least(w.min_conf, ue.confidence_score)
    from walk w
    join undirected_edges ue on ue.from_id = w.current_id
    join public.entities e_next on e_next.id = ue.to_id
    where w.hops < p_max_hops
      and not (ue.to_id = any(w.path_ids))
  )
  select
    hops as degree,
    path_ids as path_entity_ids,
    path_names,
    path_rels as path_relations,
    min_conf as min_confidence
  from walk
  where current_id = p_target_entity_id
    and hops > 0
  order by hops asc, min_conf desc
  limit 10;
$$;
-- -----------------------------------------------------------------------------
-- 8. ROW LEVEL SECURITY (AISLAMIENTO POR SEDE)
-- -----------------------------------------------------------------------------
alter table public.branches enable row level security;
alter table public.branch_members enable row level security;
alter table public.scoring_weights enable row level security;
alter table public.vertical_priors enable row level security;
alter table public.entities enable row level security;
alter table public.relationships enable row level security;
alter table public.signals enable row level security;
alter table public.leads enable row level security;
alter table public.outreach_drafts enable row level security;
alter table public.inbound_diagnostics enable row level security;

-- Lectura de tablas de configuracion para usuarios autenticados
create policy "auth_read_branches" on public.branches
  for select to authenticated using (true);
create policy "auth_read_weights" on public.scoring_weights
  for select to authenticated using (true);
create policy "auth_read_priors" on public.vertical_priors
  for select to authenticated using (true);
create policy "user_read_own_memberships" on public.branch_members
  for select to authenticated using (user_id = auth.uid());

-- Aislamiento estricto por branch_id en tablas operativas
create policy "branch_isolation_entities" on public.entities
  for all to authenticated
  using (public.user_has_branch_access(branch_id))
  with check (public.user_has_branch_access(branch_id));

create policy "branch_isolation_relationships" on public.relationships
  for all to authenticated
  using (public.user_has_branch_access(branch_id))
  with check (public.user_has_branch_access(branch_id));

create policy "branch_isolation_signals" on public.signals
  for all to authenticated
  using (public.user_has_branch_access(branch_id))
  with check (public.user_has_branch_access(branch_id));

create policy "branch_isolation_leads" on public.leads
  for all to authenticated
  using (public.user_has_branch_access(branch_id))
  with check (public.user_has_branch_access(branch_id));

create policy "branch_isolation_drafts" on public.outreach_drafts
  for all to authenticated
  using (public.user_has_branch_access(branch_id))
  with check (public.user_has_branch_access(branch_id));

create policy "branch_isolation_diagnostics_read" on public.inbound_diagnostics
  for select to authenticated
  using (public.user_has_branch_access(branch_id));

-- Permite que la web publica (anon) inserte el test inbound de VeriFactu
create policy "public_insert_inbound_diagnostics" on public.inbound_diagnostics
  for insert to anon, authenticated
  with check (lssi_consent_at is not null);