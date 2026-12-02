# AGENTS.md

Resumen operativo para agentes de Claude Code y herramientas CLI.

## Carriles

- `workers/`: ingesta y procesamiento en Python (BORME, BDNS y scoring).
- `web/`: aplicación Next.js, Tailwind CSS y componentes shadcn/ui.
- `supabase/`: esquema PostgreSQL, migraciones y políticas RLS.
- `docs/`: producto, planificación y datos públicos de auditoría.

## Reglas

1. Lee `docs/PRD.md` antes de implementar cambios funcionales.
2. Actualiza `docs/TASKS.md` al completar una micro-tarea.
3. Nunca incluyas secretos, datos privados o identificadores personales reales.
4. Usa migraciones para todos los cambios de base de datos.
5. Ejecuta las pruebas o validaciones relevantes antes de entregar.
