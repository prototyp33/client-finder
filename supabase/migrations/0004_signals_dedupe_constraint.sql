-- =============================================================================
-- 0004_signals_dedupe_constraint.sql
-- El índice único parcial de 0003 (WHERE dedupe_key IS NOT NULL) no sirve como
-- árbitro de ON CONFLICT en PostgREST. Este índice único completo sí.
-- Varios dedupe_key NULL siguen permitidos: en PostgreSQL los NULL no colisionan.
-- =============================================================================

drop index if exists public.idx_signals_entity_type_dedupe;

create unique index if not exists idx_signals_entity_type_dedupe
  on public.signals (entity_id, signal_type, dedupe_key);
