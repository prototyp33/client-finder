-- =============================================================================
-- supabase/tests/smoke_tests.sql
-- T1.3 (Aislamiento RLS multi-sede) + T1.4 (Grafo recursivo sin bucles)
-- =============================================================================

begin;

-- -----------------------------------------------------------------------------
-- TEST 1 (T1.4): Grafo recursivo — Grado 1, Grado 2 (cross-branch) y anti-ciclo
-- -----------------------------------------------------------------------------
do $$
declare
  v_deg1 int;
  v_deg2 int;
begin
  -- Debe encontrar Grado 1 directo hacia Centre Dental Vilanova
  select min(degree) into v_deg1
  from public.find_warm_paths('10000000-0000-0000-0000-000000000006', 'solfico', 2, true);

  if v_deg1 is distinct from 1 then
    raise exception 'FALLO T1.4 (Grado 1): se esperaba degree=1, obtenido=%', v_deg1;
  end if;

  -- Debe encontrar Grado 2 (Cliente Promotor Solfico -> Admin Puente -> Cribilles) sin bucle infinito
  select min(degree) into v_deg2
  from public.find_warm_paths('20000000-0000-0000-0000-000000000001', '5sentits', 2, true);

  if v_deg2 is distinct from 2 then
    raise exception 'FALLO T1.4 (Grado 2 cross-branch): se esperaba degree=2, obtenido=%', v_deg2;
  end if;

  raise notice 'OK T1.4: Grafo recursivo verificado (Grado 1 = %, Grado 2 = %, sin ciclos).', v_deg1, v_deg2;
end $$;

-- -----------------------------------------------------------------------------
-- TEST 2 (T1.3): Aislamiento estricto RLS por sede (Solfico vs 5 Sentits)
-- -----------------------------------------------------------------------------
-- Insertamos 2 usuarios temporales en auth.users (se borrarán con el ROLLBACK)
insert into auth.users (id, instance_id, aud, role, email, encrypted_password, created_at, updated_at) values
  ('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', '00000000-0000-0000-0000-000000000000', 'authenticated', 'authenticated', 'test_solfico@local.dev', 'x', now(), now()),
  ('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', '00000000-0000-0000-0000-000000000000', 'authenticated', 'authenticated', 'test_5sentits@local.dev', 'x', now(), now());

insert into public.branch_members (user_id, branch_id, role) values
  ('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa', 'solfico',  'member'),
  ('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb', '5sentits', 'member');

-- Simulamos sesión autenticada como usuario SOLO de Solfico
set local role authenticated;
set local request.jwt.claims = '{"sub":"aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa","role":"authenticated"}';

do $$
declare
  v_solfico_count int;
  v_sentits_count int;
  v_insert_blocked boolean := false;
begin
  select count(*) into v_solfico_count from public.leads where branch_id = 'solfico';
  select count(*) into v_sentits_count from public.leads where branch_id = '5sentits';

  if v_solfico_count <> 7 then
    raise exception 'FALLO T1.3: Usuario Solfico debería ver 7 leads propios, vio %', v_solfico_count;
  end if;

  if v_sentits_count <> 0 then
    raise exception 'FALLO T1.3: FUGA RLS — Usuario Solfico vio % leads de 5 Sentits', v_sentits_count;
  end if;

  -- Intentar escribir una entidad en 5 Sentits debe fallar por RLS
  begin
    insert into public.entities (branch_id, entity_type, name, normalized_name, data_origin)
    values ('5sentits', 'company', 'Intruso S.L.', 'INTRUSO SL', 'manual_voluntary');
  exception when insufficient_privilege then
    v_insert_blocked := true;
  end;

  if not v_insert_blocked then
    raise exception 'FALLO T1.3: FUGA RLS — Usuario Solfico pudo insertar en 5 Sentits';
  end if;

  raise notice 'OK T1.3: Aislamiento RLS verificado (Solfico ve % propios, % ajenos, escritura cruzada bloqueada).', v_solfico_count, v_sentits_count;
end $$;

rollback;