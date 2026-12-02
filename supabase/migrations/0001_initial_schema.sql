create table if not exists public.entities (
  id uuid primary key default gen_random_uuid(),
  external_id text,
  name text not null,
  source text,
  metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (source, external_id)
);

create table if not exists public.relationships (
  id uuid primary key default gen_random_uuid(),
  from_entity_id uuid not null references public.entities(id) on delete cascade,
  to_entity_id uuid not null references public.entities(id) on delete cascade,
  relationship_type text not null,
  weight numeric not null default 1,
  metadata jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  unique (from_entity_id, to_entity_id, relationship_type)
);

create table if not exists public.entity_scores (
  id uuid primary key default gen_random_uuid(),
  entity_id uuid not null references public.entities(id) on delete cascade,
  score_version text not null,
  score numeric not null,
  details jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  unique (entity_id, score_version)
);

alter table public.entities enable row level security;
alter table public.relationships enable row level security;
alter table public.entity_scores enable row level security;

create policy "entities are readable by authenticated users"
  on public.entities for select
  to authenticated
  using (true);

create policy "relationships are readable by authenticated users"
  on public.relationships for select
  to authenticated
  using (true);

create policy "entity_scores are readable by authenticated users"
  on public.entity_scores for select
  to authenticated
  using (true);

create or replace function public.entity_graph(start_entity uuid, max_depth integer default 3)
returns table (
  entity_id uuid,
  depth integer,
  path uuid[]
)
language sql
stable
as $$
  with recursive graph(entity_id, depth, path) as (
    select start_entity, 0, array[start_entity]
    union all
    select r.to_entity_id, graph.depth + 1, graph.path || r.to_entity_id
    from public.relationships r
    join graph on r.from_entity_id = graph.entity_id
    where graph.depth < max_depth
      and not r.to_entity_id = any(graph.path)
  )
  select distinct graph.entity_id, graph.depth, graph.path
  from graph
$$;
