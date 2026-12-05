# TASKS — Hoja de Ruta Atómica (Vibe Coding)

> **Regla operativa:** Seleccionar **1 sola tarea** por sesión. No mezclar carriles (`supabase/`, `workers/`, `web/`) en el mismo commit. Cerrar cada tarea con su test de humo antes de marcar `[x]`.

---

## Semana 0 — Cimientos y Validación (Completada)
- [x] **T0.1** Auditoría empírica de 15 empresas reales de Vilanova y Molins (`docs/data/audit_semana0_solfico_5sentits.json`).
- [x] **T0.2** Calibración estadística de retención y WoE/IV sobre histórico de cartera (545 clientes).
- [x] **T0.3** Estructura de repositorio, `.gitignore`, `.cursorrules`, `docs/PRD.md` y `0001_initial_schema.sql`.

---

## Semana 1 — Base de Datos Multi-Sede y Grafo `[Carril A: supabase/]`
- [x] **T1.1** Crear proyecto en Supabase, configurar variables `.env` locales y aplicar `supabase/migrations/0001_initial_schema.sql`.
- [x] **T1.2** Crear script SQL de prueba (`supabase/seed_dev.sql`) que cargue las 15 empresas públicas de `audit_semana0_solfico_5sentits.json` + 3 entidades puente ficticias para validar el grafo.
- [x] **T1.3** Test de humo RLS: verificar que un usuario asignado solo a `solfico` no puede leer ni escribir leads de `5sentits` (y viceversa).
- [x] **T1.4** Test de humo Grafo: ejecutar `select * from public.find_warm_paths(...)` y verificar que devuelve correctamente rutas de Grado 1 y Grado 2 sin bucles infinitos.
- [x] **T1.5** Generar tipos TypeScript oficiales (`supabase gen types typescript`) para congelar el contrato con `web/`.

---

## Semana 2 — Radar de Datos y Motor de Scoring v1 `[Carril B: workers/]`
- [x] **T2.1** Inicializar entorno Python 3.11+ en `workers/` con `pydantic`, `httpx`, `supabase` y `pytest`.
- [x] **T2.2** Implementar validador estricto de CIF español (`workers/validators.py`) con comprobación del dígito de control oficial + tests unitarios (incluir el caso real de Nouclima).
- [x] **T2.3** Construir `workers/borme_parser.py`: descarga diaria de la Sección Primera de Barcelona (`boe.es`), filtrado por códigos postales de Garraf/Penedès y Baix Llobregat, y extracción de constituciones, cambios de admin, ampliaciones e incumplimientos de depósito de cuentas.
- [x] **T2.4** Test de humo BORME: guardar 1 PDF/XML real del BORME en `workers/tests/fixtures/` y validar extracción limpia con `pytest`.
- [x] **T2.5** Construir `workers/public_traction.py`: enriquecimiento de contratos públicos y subvenciones (`contractes.cat` / `openmercantil.es` / BDNS).
- [x] **T2.6** Construir `workers/scoring_engine.py`: leer pesos dinámicamente desde `public.scoring_weights` y `public.vertical_priors`, calcular $S(x)$ con decaimiento exponencial $e^{-\lambda \Delta t}$ y escribir `score_total` + `score_breakdown` en `public.leads`.
- [x] **T2.7** Aterrizar piloto Semana 0: mapa de fuentes vivas, fichas en `docs/data/piloto_semana0/`, migración `0003_pilot_enrichment.sql`, workers BDNS/TED/Socrata endurecidos, scoring doble eje y parser `--dry-run` + pytest offline.
- [x] **T2.8** Ingesta determinista: YAML frontmatter + `FichaFrontmatter` (Pydantic), hubs en `workers/config/ecosystem_hubs.yaml`, 18 fichas (15 prospectos + 3 anclas), golden set solo en pytest. `service_fit` y tier los calcula `classify_pilot`, no el YAML.
- [x] **T2.9** `parse_commercial_angles` lee `(hecho: ...)` y `Hecho: ...` sin mezclar el párrafo en el título ni en las hipótesis. Test con las Capas 5 de Gesman, Liana e Ideal.

---

## Semana 3 — Dashboard Operativo Multi-Sede `[Carril C: web/]`
- [x] **T3.1** Inicializar Next.js (App Router), Tailwind CSS, shadcn/ui, Zod y cliente Supabase en `web/` usando los tipos autogenerados en T1.5.
- [x] **T3.2** Implementar autenticación de equipo interno y selector de sede activa (`Solfico` / `5 Sentits`) respetando RLS.
- [x] **T3.3** Construir vista principal de Leads: tabla filtrable por sede, vertical, señal activa, grado de grafo y ordenada por `score_total`.
- [x] **T3.4** Construir Ficha de Empresa con bloque visual de **Ruta de Entrada** (resultado de `find_warm_paths`) y formulario rápido de 10 segundos para añadir relaciones manuales de Capa 4.
- [x] **T3.5** Construir vista Kanban del pipeline (`detectado` -> `propuesta` -> `cliente`) con actualización optimista y validación Zod.
- [x] **T3.6** Etiquetas en castellano para tamaño, tipo de fuente CIF, rol de red y CIF facilitado sin verificar. El render de ángulos no deja `**` ni `sin_evidencia`.

---

## Semana 4 — Gancho Inbound y Outreach Human-in-the-Loop `[Carril C: web/]`
- [x] **T4.1** Construir landing pública `/diagnostico/[branch]` (marca dinámica Solfico / 5 Sentits): Test de Fricción Administrativa y VeriFactu (6–8 preguntas) con detección automática de las 4 *red flags* y consentimiento LSSI obligatorio.
- [ ] **T4.2** Conectar envío del test a `public.inbound_diagnostics`, generar informe inmediato en pantalla (horas perdidas/mes + nivel de riesgo) y crear el lead en Supabase.
- [ ] **T4.3** Implementar botón **«Generar borrador de contacto»** en la ficha del CRM (diferenciando mensaje a prospecto vs. petición de presentación a cliente puente) guardando en `public.outreach_drafts` como `pending_review`.
- [ ] **T4.4** Implementar aprobación humana en 1 clic (`approved_by`, `approved_at`) antes de permitir copiar/enviar el mensaje.

---

## Semana 5 — Polígonos Molins, Cron Diario y Seguimiento `[Carril B + Ops]`
- [ ] **T5.1** Construir `workers/poligonos_molins.py`: ingesta de directorios públicos (`elplamolins.org`, `rieradelmoli.com`) y enriquecimiento con Google Places API (creando aristas de Grado 3 automáticamente).
- [ ] **T5.2** Configurar ejecución automática diaria a las 07:30 CET (GitHub Actions o n8n) para `borme_parser.py` + `scoring_engine.py`.
- [ ] **T5.3** Configurar resumen matinal Top 5 oportunidades por sede y alertas de seguimiento a los 3, 7 y 14 días (`next_followup_at`).
- [ ] **T5.4** Despliegue final en Vercel (`web/`) y arranque del experimento controlado de 60 contactos (Grupos A/B/C) para calibración Bayesiana (Etapa 2).