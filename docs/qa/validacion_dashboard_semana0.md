# Validación en vivo del dashboard — piloto Semana 0

## Segunda pasada (5 dic 2026, después de purgar el seed)

Playwright volvió a entrar en el radar y en Gesman, Liana, Ideal Térmica e Ibertecnic. Sigue en 0 `console.error`, 0 `pageerror` y 0 HTTP `>= 400`.

| Punto | Estado tras la limpieza |
| --- | --- |
| 15 leads, 7 Tier 1 con badge, sin `Score 0` | PASS |
| Liana sin CIF verificado; candidatos «Aviso legal» y «Agregador (secundaria)» | PASS |
| Cribilles y Centre Dental: `facilitado · sin verificar` | PASS |
| Tier 1 visibles: 4 en 5 Sentits, 3 en Solfico | PASS |
| Rutas cálidas G1–G2 | PASS, contador **0** |
| Señales del 02/12/2026, InfoJobs y «Adjudicataria habitual» | PASS, ya no están |
| Ibertecnic: AEBALL y El Pla con `https://` | PASS |
| Gesman: hecho separado del título, sin `**`, banda «Más de 40 empleados» | PASS |
| Ideal: hipótesis separada; ya no es socia de El Pla por `elplamolins.org` | PASS |
| Kanban sin desbordamiento | PASS |
| Capa 4 en Solfico | PASS vacío: los únicos orígenes eran entidades Demo. En 5 Sentits quedan 1978 Buildings, Instain y Murotech como «Cliente promotor» |

El resto de este archivo es el registro de la primera pasada, cuando el seed todavía estaba mezclado.

Fecha: 5 de diciembre de 2026  
Entorno: `http://localhost:3000` (Next.js 16.4.6 en `npm run dev`)  
Navegador: Playwright Chromium, viewport 1440×900, headless  
Capturas: `cache/qa/` (ignorada por Git)

## Cómo se abrió la sesión

`web/.env.local` solo contiene `NEXT_PUBLIC_SUPABASE_URL` y `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY`. No existen `QA_EMAIL` ni `QA_PASSWORD` en ese archivo, en `.env` ni en el entorno del proceso. El formulario de login no se envió.

La sesión usada es la del usuario administrador que ya pertenece a Solfico y a 5 Sentits. Se inyectó la cookie de Supabase en el contexto de Playwright y, a partir de ahí, el recorrido es el de un usuario autenticado: el radar carga, el enlace de una empresa navega a `/leads/[id]` y las peticiones a PostgREST responden 200.

No hay `console.error`, `pageerror` ni respuestas HTTP con estado `>= 400` en todo el recorrido, incluidas las llamadas a Supabase.

## Resumen

| # | Punto | Estado |
| --- | --- | --- |
| 1a | Formulario de login con `QA_EMAIL` / `QA_PASSWORD` | WARNING |
| 1b | El radar deja de mostrar «Cargando panel multi-sede...» y lista 15 leads | PASS |
| 1c | Orden de los 7 Tier 1, con badge de tier y de `service_fit`, sin `Score 0` | PASS |
| 1d | Liana Deco Lab sin número de CIF en la tabla | PASS |
| 1e | Cribilles en la tabla, marcado como facilitado y sin verificar | WARNING |
| 2 | Filtro de sede: Tier 1 visibles = 4 en 5 Sentits y 3 en Solfico | PASS |
| 3a | Ficha Ibertecnic: AEBALL y Pol. Ind. El Pla con `public_source` | PASS |
| 3b | Ficha Gesman: GFS, banda `100_249` con BOE y señales en castellano | PASS |
| 3c | Ficha Gesman: ángulos en dos columnas Hechos / Hipótesis | WARNING |
| 3d | Ficha Liana: candidatos de CIF etiquetados como no verificados | PASS |
| 3e | Ficha Ideal Térmica: el layout de los bloques nuevos no se rompe | PASS |
| 4 | Kanban: badges de tier y `service_fit`, sin `Score 0` ni desbordamiento | PASS |

## 1. Radar

Capturas: `cache/qa/00-login.png`, `01-radar-inicial.png`, `02-radar-todas.png`.

Con «Todas (15)» el contador marca 15 leads y 7 Tier 1. El texto de carga no permanece. Ninguna fila muestra `Score 0` ni un score v1: la columna Prioridad es el badge de tier más el de encaje.

Orden real de los Tier 1, de arriba abajo:

| Orden | Empresa | Encaje | Sede |
| --- | --- | --- | --- |
| 1 | GESMAN SERVEIS DE MANTENIMENT S.L. | Apoyo especializado | solfico |
| 2 | LLORILASER S.L. | Gestoría integral | 5sentits |
| 3 | NOUCLIMA S.L. | Gestoría integral | solfico |
| 4 | IDEAL TERMICA MODULAR S.L. | Gestoría integral | 5sentits |
| 5 | CRIBILLES S.L. | Gestoría integral | 5sentits |
| 6 | STRATENEX S.L. | Gestoría integral | 5sentits |
| 7 | LIANA DECO LAB S.L. | Gestoría integral | solfico |

Liana, en la tabla: `CIF discrepante · no verificado`. No aparece `B22793797` ni `B22703797`.

Cribilles, en la tabla: `B61688008 · sin verificar`. El número está y queda marcado como no verificado, pero la fila no dice «facilitado». Esa palabra solo sale en la etiqueta larga de la ficha (`CIF facilitado, sin verificar`), no en el radar.

## 2. Filtro por sede

Capturas: `cache/qa/03-radar-sentits.png`, `03-radar-solfico.png`.

| Sede | Leads visibles | Tier 1 visibles | Empresas Tier 1 |
| --- | --- | --- | --- |
| 5 Sentits | 8 | 4 | Llorilaser, Ideal Térmica Modular, Cribilles, Stratenex |
| Solfico | 7 | 3 | Gesman, Nouclima, Liana Deco Lab |

8 + 7 = 15. El filtro no pierde ni duplica leads.

## 3. Fichas

El clic en «IBERTECNIC S.L.» desde el radar (con «Todas» activo) cambia la URL a `/leads/0656a6be-c1e7-448c-931c-94adbb1e22c2`. Las cuatro fichas muestran su `h1` y no la página 404. No hubo 401/403 de PostgREST: las relaciones y los hubs se leen con esta sesión.

### Ibertecnic (Tier 2)

Captura: `cache/qa/04-ficha-ibertecnic.png`.

Relaciones visibles, con nombre de hub (no «Nodo sin nombre»):

- Miembro de asociación · Associació Pol. Ind. El Pla → `https://elplamolins.org/empresa/ibertecnic/`
- Miembro de asociación · AEBALL → `https://www.aeball.com/es/empresas-asociadas`

No hay indicios de RLS ocultando `relationships` ni `entities`.

### Gesman (Tier 1)

Captura: `cache/qa/04-ficha-gesman.png`.

- Domicilio compartido · GESMAN FACILITY SERVICES S.L. → `https://www.boe.es/borme/dias/2025/09/09/pdfs/BORME-A-2025-171-08.pdf`
- Mismo polígono · NOUCLIMA S.L. → `https://www.boe.es/borme/dias/2025/08/05/pdfs/BORME-A-2025-147-08.pdf`
- Banda: «100 a 249 empleados». Fuente visible: `BOE-B-2024-45269` con el enlace al BOE.
- Señales con etiqueta en castellano: Compliance web roto, Subvención BDNS, Contratación pública catalana, Contrato público. No queda el `signal_type` en `snake_case`.

Los ángulos sí se parten en dos columnas («Hechos verificados» a la izquierda, «Hipótesis» a la derecha, misma altura). En los tres ángulos las dos columnas dicen «Sin hechos en este ángulo» y «Sin hipótesis en este ángulo». El hecho va dentro del título («Hecho: GSM y GFS en la nave 44…») y el texto accionable va en «Oferta:». La maquetación aguanta; el contenido estructurado de hechos e hipótesis llega vacío.

La nota de la arista con GFS muestra el literal `sin_evidencia`.

### Liana (Tier 1)

Captura: `cache/qa/04-ficha-liana.png`.

La cabecera no enseña un CIF como verificado. Debajo aparecen:

- Candidato no verificado (`aviso_legal`): `B22793797`, con enlace al aviso legal.
- Candidato no verificado (`agregador_secundaria`): `B22703797`, con enlace a datoscif.

El estado de la esquina es «CIF discrepante». El tipo de fuente sigue en `snake_case` dentro del paréntesis.

### Ideal Térmica Modular (Tier 1)

Captura: `cache/qa/04-ficha-ideal.png`.

Cabecera, madurez, ángulos y relaciones caben en la página. `main` no hace scroll horizontal (`scrollWidth` no supera a `clientWidth`) y las columnas Hechos / Hipótesis quedan una al lado de la otra (x ≈ 101 y x ≈ 465).

Observaciones que no rompen el layout:

- Varios títulos de ángulo se pintan con los asteriscos de Markdown (`**…**`).
- Una arista con El Pla muestra `elplamolins.org` como texto, porque no lleva `https://`. La otra arista sí tiene enlace «Fuente pública» al aviso legal.
- El tamaño estimado de Gesman y de Liana sale en crudo (`large_40_plus`, `micro_1_2`) en sus fichas, no en la de Ideal.

## 4. Kanban

Capturas: `cache/qa/08-pipeline.png`, `09-kanban-card.png`.

Las 15 tarjetas están en Detectado. Cada una lleva badge de tier y de encaje. No aparece `Score 0`.

Medición en las 15 tarjetas: `scrollWidth === clientWidth` y ningún `span`, enlace o párrafo sale del borde de la tarjeta. La tarjeta de Gesman mide 268×268 px; «TIER 1» y «APOYO ESPECIALIZADO» quedan dentro. Los nombres largos parten línea dentro de la tarjeta.

El selector de origen de la ficha muestra el rol tal cual llega de la base: `promoter_client` e `internal_team`.

## Consola y red

| Tipo | Resultado |
| --- | --- |
| `console.error` | Ninguno |
| `pageerror` | Ninguno |
| HTTP `>= 400` (app, estáticos y PostgREST) | Ninguno |

No hace falta diagnosticar un bloqueo RLS: AEBALL, El Pla y GESMAN FACILITY SERVICES se resuelven con nombre y enlace.

## Qué miraría antes de tocar código

1. Añadir `QA_EMAIL` y `QA_PASSWORD` a `web/.env.local` y repetir el login por el formulario. Esta pasada no lo cubre.
2. En el radar, Cribilles dice «sin verificar» y no «facilitado, sin verificar».
3. En Gesman (y el mismo patrón en Liana) los ángulos dejan vacíos los arrays de hechos e hipótesis y meten el hecho en el título. Ibertecnic e Ideal, además, enseñan `**` sin renderizar.
4. Etiquetas crudas: `aviso_legal`, `agregador_secundaria`, `large_40_plus`, `micro_1_2`, `promoter_client`, `internal_team`, `sin_evidencia`.
5. La arista de Ideal con El Pla cuyo `public_source` es `elplamolins.org` no es un enlace.
