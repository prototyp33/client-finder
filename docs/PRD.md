# PRD: Plataforma de Inteligencia Comercial y Grafo de Relaciones

**Ámbito:** Captación B2B inteligente y automatizada para **Solfico S.L.** y **5 Sentits**  
**Versión:** 1.0 (Post-Auditoría Semana 0 y Calibración Histórica)  
**Objetivo:** Pasar de la prospección pasiva o en frío a un sistema estructurado que detecte pymes en momentos de cambio, identifique rutas de confianza (*boca a boca*) y convierta oportunidades en reuniones cualificadas mediante herramientas de diagnóstico.

---

## 1. Contexto y Problema a Resolver

En el sector de la asesoría fiscal, contable y laboral, cambiar de gestoría implica una fricción elevada: miedo a errores ante Hacienda, pereza administrativa y alta dependencia de la confianza personal. Por este motivo, las tácticas de captación en frío tradicionales (envíos masivos ofreciendo bajar la cuota) presentan tasas de conversión muy bajas y atraen perfiles de cliente poco rentables.

El grupo cuenta con una ventaja competitiva diferencial frente a las gestorías tradicionales: **herramientas a medida, automatizaciones integradas con Hacienda y aplicación de IA para estructurar y mejorar la gestión diaria del cliente**.

El reto consiste en construir un software propio que:
1. **Localice pymes con fricción administrativa real** y capacidad de pago, descartando micro-leads de bajo margen.
2. **Explote el activo más valioso del sector (el boca a boca)** mapeando conexiones públicas y relaciones existentes antes de iniciar cualquier contacto.
3. **Demuestre solvencia tecnológica desde el primer minuto** mediante ganchos interactivos en lugar de promesas genéricas.

---

## 2. Estrategia Multi-Sede (`branch_id`)

La plataforma se diseña como un **único motor de datos con operativa multi-marca** (`'solfico'` | `'5sentits'`), adaptado a la realidad comercial de cada oficina:

| Dimensión | **Solfico S.L.** (Vilanova i la Geltrú) | **5 Sentits** (Molins de Rei) |
| :--- | :--- | :--- |
| **Posición actual** | Sede principal con cartera consolidada y marca reconocida | Sede con alto potencial de crecimiento y expansión de cartera |
| **Radio de acción** | Garraf y Alt/Baix Penedès (Vilanova, Sitges, Sant Pere de Ribes, Cubelles, Vilafranca) | Corredor del Baix Llobregat y Vallès cercano (Molins, Sant Feliu, El Papiol, Sant Vicenç dels Horts, Pallejà, Sant Joan Despí) |
| **Tejido objetivo** | Empresas de servicios, clínicas (dental/veterinaria/fisio), instalaciones técnicas, inmobiliarias, náutica y comercio consolidado | Industria ligera, logística, distribuidoras, almacenes y pymes B2B en polígonos (*El Pla*, *Riera del Molí*, eje A-2 / AP-7) |
| **Palanca comercial** | **Autoridad local y modernización:** captar empresas locales en crecimiento a las que su gestoría tradicional se les ha quedado pequeña | **Prospección activa (Outbound):** penetración sistemática por polígonos industriales con alto volumen documental y procesos manuales |
| **Rol del software** | Detección de hitos locales, activación de referencias de cartera actual y cualificación *inbound* | Motor intensivo de mapeo de polígonos, detección de cuellos de botella administrativos y apertura de mercado |

---

## 3. Arquitectura Funcional (Los 4 Módulos Core)

### 3.1. Radar de Señales de Compra (*Trigger Events*)
Monitorización automatizada de eventos públicos en ambas zonas geográficas:
* **BORME (Registro Mercantil):** Constituciones de SL, **cambios de administrador** (relevo generacional / nuevos socios), **ampliaciones de capital** e **incumplimiento de depósito de cuentas**.
* **Ofertas de empleo administrativas:** Detección de pymes locales buscando *"administrativo/a de facturación"* o *"auxiliar contable"* (cuello de botella manual absorbible mediante automatización).
* **Mapeo de polígonos y directorios:** Google Places + directorios oficiales locales (`elplamolins.org`, `rieradelmoli.com`).
* **Tracción pública y contratación:** `contractes.cat`, `openmercantil.es`, `contractaciopublica.cat` y **BDNS** (subvenciones).
* **Presión normativa (VeriFactu):** Negocios tradicionales con procesos documentales obsoletos.

### 3.2. Enriquecimiento y *Lead Scoring* Calibrado (0–100)
* Validación estricta del dígito de control oficial del **CIF español** (Pydantic) para filtrar errores de avisos legales.
* Puntuación determinista v1 basada en pesos calibrados con histórico (ver Sección 7), evolucionando a Bayes (30–100 leads) y Regresión Logística Regularizada L2 ($N > 150$).

### 3.3. Motor de Relaciones y Boca a Boca (*Warm Intro Engine*)
Responde antes de cada contacto: **«¿Cuál es la ruta más corta y de mayor confianza para llegar a esta empresa?»**.

| Capa de relación | Qué identifica el sistema | Automatización | Fuente de datos |
| :--- | :--- | :--- | :--- |
| **1. Mercantil** | Administradores comunes, apoderados compartidos o empresas en la misma nave/edificio | 100% automático | BORME y Registro Mercantil |
| **2. Profesional** | Conexiones comunes en LinkedIn entre equipo, clientes promotores y directivo objetivo | Semi-automático | LinkedIn y directorios sectoriales |
| **3. Social local** | Negocios que se siguen o comentan en redes (**Descartado en 5 Sentits** por cobertura 12,5% en auditoría; opcional en Solfico) | Bajo demanda (solo Top Leads Solfico) | Perfiles públicos de Instagram/LinkedIn |
| **4. Personal y local** | Asociaciones de polígonos (*El Pla*, *Riera del Molí*, ADEG) y registro manual rápido del equipo | Híbrido | CRM interno y directorios asociativos |

**Niveles de «Ruta de Entrada»:**
* **Grado 1 (Conexión directa):** Vínculo directo con el equipo interno o administrador ya cliente en otra sociedad.
* **Grado 2 (Puente vía cliente):** `[Equipo] -> [Cliente Promotor A] -> [Vínculo detectado] -> [Prospecto B]`.
* **Grado 3 (Entorno hiperlocal):** Comparte polígono, asociación o sector con clientes actuales.

### 3.4. Motor de Conversión y Mini-CRM Multi-Sede
* **Gancho *Inbound*:** Test web de **Fricción Administrativa y Riesgo VeriFactu (3 min)** bajo marca Solfico y 5 Sentits (incluye preguntas filtro para detectar las 4 *red flags* operativas).
* **Outreach *Human-in-the-Loop*:** Borradores generados por IA con aprobación manual obligatoria en un clic.
* **Pipeline:** `Detectado -> Enriquecido -> Ruta identificada -> Contactado -> Diagnóstico -> Propuesta -> Cliente` con recordatorios a los 3, 7 y 14 días.

---

## 4. Marco Legal, Ético y Líneas Rojas (RGPD / LSSI)

1. **Prohibición absoluta de cruzar datos contables o fiscales de clientes:** Nunca se usarán libros de facturas, Modelo 347 ni datos privados de cartera para alimentar el grafo. Solo fuentes públicas y relaciones voluntarias.
2. **Cumplimiento LSSI:** Prohibido el envío masivo de correos fríos sin consentimiento previo.
3. **Separación de canales:** *Outbound* individualizado (presentación Grado 2, LinkedIn, llamada, visita local o carta postal) vs. *Inbound* con consentimiento explícito vía test web.

---

## 5. Arquitectura Técnica (Carriles Aislados)

* **Carril A (`supabase/`):** PostgreSQL + RLS multi-sede (`branch_id`), tablas `entities`, `relationships`, `leads`, `signals`, `scoring_weights`, `vertical_priors` y función SQL `find_warm_paths` (`WITH RECURSIVE` hasta 2 saltos).
* **Carril B (`workers/`):** Python 3.11+ con Pydantic (parsers BORME/BDNS/polígonos y motor de scoring).
* **Carril C (`web/`):** Next.js (App Router), TypeScript estricto, Tailwind CSS, shadcn/ui y Zod.

---

## 6. Hoja de Ruta de Implementación

* **Semana 0 (Completada):** Auditoría empírica de 15 empresas reales (`docs/data/audit_semana0_solfico_5sentits.json`), matriz de exclusión y calibración estadística sobre 545 clientes históricos.
* **Semana 1 (Carril A):** Esquema SQL en Supabase, RLS multi-sede y función recursiva de grafo.
* **Semana 2 (Carril B):** Parser BORME (Barcelona), enriquecedor BDNS/contratos públicos y Scoring v1.
* **Semana 3 (Carril C):** Dashboard interno multi-sede (MVP usable) y registro rápido de vínculos.
* **Semana 4 (Conversión):** Test público de VeriFactu/Fricción y generador de borradores *Human-in-the-Loop*.
* **Semana 5 (Operación):** Mapeo de polígonos de Molins, cron diario y seguimiento automático.

---

## 7. Calibración Estadística y Pesos Iniciales ($w_i$) — Scoring v1

Calibración realizada sobre el histórico limpio de cartera (**545 clientes reales**; retención global 87,5%; **295 sociedades mercantiles** con retención base 83,4%, $\text{IV}_{\text{vertical}} = 0{,}1696$, $\text{IV}_{\text{forma jurídica}} = 0{,}1932$) combinado con la cobertura empírica ($c_i$) de la Semana 0.

Fórmula v1: $S(x) = V(x) \cdot \sum_{i=1}^{8} w_i \cdot f_i(x)$

| Componente | Peso ($w_i$) | Regla de puntuación $f_i(x)$ | Justificación cuantitativa |
| :--- | :---: | :--- | :--- |
| **Veto sectorial / cartera** | $V(x) \in \{0,1\}$ | `0` si cliente actual, REBU, cripto, bazar o hostelería pequeña; `1` resto | Evita margen negativo y colisiones con cartera |
| **$w_1$ Señal de compra (*Trigger*)** | **22** | Incumplimiento cuentas (`22`), Oferta admin (`20`), Cambio admin (`18`), Ampliación (`14`); decaimiento $e^{-0.01 \Delta t}$ | Mayor multiplicador bayesiano frente al *status quo bias* ($c_i = 53{,}3\%$) |
| **$w_2$ Distancia en Grafo ($d$)** | **20** | Grado 1 (`20`), Grado 2 puente cliente (`12`), Grado 3 polígono/asociación (`6`), Frío (`0`) | Decaimiento $\gamma \approx 0{,}55$ por salto ($c_i = 73{,}3\%$; $87{,}5\%$ en Molins) |
| **$w_3$ Vertical (WoE histórico)** | **18** | Tier 1 ($\text{WoE} > 0{,}4$: `18` — Instalaciones SL, Logística/Náutica, Inmobiliaria); Tier 2 (`15`–`16` — Salud, Tech, Industria); Genérico (`8`); Eventos/Productoras (`2`) | Calibrado con $\text{IV} = 0{,}1696$ (Instalaciones SL retiene 92,9%; Eventos 68,4%) |
| **$w_4$ Tamaño estimado (LTV)** | **12** | 10–40 emp (`12`), 3–10 emp (`9`), $<3$ o $>50$ emp (`3`) | Proxy de cuota recurrente + capacidad de pago IA ($c_i = 100\%$) |
| **$w_5$ Antigüedad societaria ($t$)** | **10** | $t \ge 3$ años (`10`), $1 \le t < 3$ (`5`), $t < 1$ (`2`) | Mitiga mortalidad temprana DIRCE y SL efímeras ($c_i = 66{,}7\%$) |
| **$w_6$ Madurez digital / VeriFactu** | **8** | Media/clásica modernizable (`8`), Alta/ERP moderno (`7`), Tecnofóbica (`0`) | Filtro de retención y encaje operativo ($c_i = 100\%$) |
| **$w_7$ Tracción pública (BDNS/PLACSP)** | **6** | Bonus asimétrico: `+6` si adjudicataria/subvencionada, `0` si nulo | Alta precisión, baja tasa base ($c_i = 20\%$); nunca penaliza |
| **$w_8$ Accesibilidad operativa** | **4** | CIF válido + contacto + decisor (`4`), parcial (`2`), sin contacto (`0`) | Garantiza ejecutabilidad comercial ($c_i = 86{,}7\%$) |