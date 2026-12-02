# Client Finder

Sistema de identificación y priorización de clientes mediante datos públicos y
auditorías reproducibles.

## Estructura

- `workers/`: carril B, procesamiento Python para BORME, BDNS y scoring.
- `web/`: carril C, interfaz Next.js con Tailwind y shadcn/ui.
- `supabase/`: migraciones y seguridad de datos.
- `docs/`: PRD, checklist de tareas y datos públicos de auditoría.

## Configuración

1. Copia `.env.example` a `.env` y rellena únicamente valores locales válidos.
2. Levanta las migraciones desde Supabase antes de ejecutar servicios.
3. Instala y arranca cada carril desde su directorio cuando se incorporen sus
   respectivos archivos de dependencias.

## Datos

No añadas al repositorio información privada de clientes. El archivo
`docs/data/audit_semana0_solfico_5sentits.json` contiene únicamente datos
mock/seed públicos.
