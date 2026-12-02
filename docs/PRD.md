# PRD

## Objetivo

Construir una plataforma para descubrir, auditar y priorizar oportunidades
comerciales con datos públicos y reglas de scoring reproducibles.

## Alcance inicial

- Ingesta de fuentes BORME y BDNS.
- Construcción de un grafo de relaciones entre entidades.
- Cálculo de pesos y scoring de candidatos.
- Interfaz web para revisar resultados y auditar decisiones.
- Seguridad mediante Row Level Security (RLS) en Supabase.

## Requisitos

- Los datos privados deben permanecer fuera del repositorio.
- Cada ejecución de ingesta debe ser auditable.
- Las migraciones deben aplicar el esquema de forma reproducible.
- El scoring v1 debe estar versionado y documentado.
