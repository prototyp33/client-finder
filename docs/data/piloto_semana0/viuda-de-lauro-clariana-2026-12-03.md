---
schema_version: 1
branch_id: "5sentits"
entity_type: company
network_role: prospect
name: "VIUDA DE LAURO CLARIANA S.L."
normalized_name: "VIUDA DE LAURO CLARIANA SL"
cif: "B60156163"
cif_verification_status: verified
vertical_key: ingenieria_industria_tecnico
founded_year: 1956
postal_code: "08750"
location_label: "Pol. Ind. Riera del Molí, Molins de Rei"
website: "https://www.viudaclariana.com"
estimated_size: large_40_plus
data_origin: manual_voluntary
web_status: ok
admin_maturity:
  has_auditor: true
  has_internal_hr: true
  employee_band: "50_99"
  employee_band_source: "linkedin_autodeclarado"
signals:
  - signal_type: subvencion_minimis
    summary: "Préstamo ICF 700000 EUR, ayudaEquivalente 32050"
    source_url: "https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&nifCif=B60156163"
    dedupe_key: "B60156163|subvencion_minimis|826688"
  - signal_type: bdns_subvencion
    summary: "Fundación Biodiversidad 277221 EUR"
    source_url: "https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&nifCif=B60156163"
    dedupe_key: "B60156163|bdns_subvencion|768798"
  - signal_type: relevo_grupo_familiar
    summary: "Relevo familiar Alegria en consejo 2025"
    source_url: "https://www.boe.es/borme/dias/2025/08/29/pdfs/BORME-A-2025-164-08.pdf"
    dedupe_key: "B60156163|relevo_grupo_familiar|BORME-A-2025-164-08"
relationships:
  - target_normalized_name: "ASSOCIACIO POL IND RIERA DEL MOLI"
    relationship_type: miembro_asociacion
    layer: 4
    public_source: "https://rieradelmoli.com/fitxa-lauro-clariana.html"
ecosystem_nodes:
  - "ASSOCIACIO POL IND RIERA DEL MOLI"
---
# VIUDA DE LAURO CLARIANA, S.L. — ficha 2026-12-03
<!-- Resumen (máx. 10 líneas) -->
1. Gestor de residuos y recuperador de metales férricos y no férricos, centro VFU, RAEE, cables, CDR, derribos. Fundada en 1956, con 9 plantas (8 en Cataluña y 1 en Gallur, Zaragoza) y oficina central en Ponts de Can Baruta s/n, Pol. Ind. Riera del Molí.
2. CIF B60156163 VERIFICADO en el aviso legal y en la política de protección de datos (coincide con el facilitado). RM Barcelona T 24161, F 38, H B65293, que coincide con la hoja del BORME.
3. Empresa grande y con gobierno corporativo: consejo de administración con cambios en 2025 (relevo familiar Alegria) y auditor PROAUDIT SLP nombrado en mayo de 2026.
4. BDNS: 277.221 € de la Fundación Biodiversidad (economía circular, sector del plástico, PRTR, 2026-03-30); préstamo bonificado ICF Ecoverda de 700.000 € (2026-03-19, minimis; ayuda equivalente 32.050 €); ayudas de flotas 20.000 € (2026-07-28) y 5.000+10.000+5.000 € (2023-05-31).
5. Tiene RRHH y administración propios (formulario de empleo: administrativos, administrativos de báscula, maquinistas, palistas, sopletistas, chóferes).
6. Señal laboral: en 2022 pasó del convenio siderometalúrgico al de reciclaje y hubo protesta de la plantilla (Viu Molins de Rei).
7. Socio de Riera del Molí (mismo polígono que Cribilles y Llorilaser). Sin vínculo con anclas.
8. Ángulo: no es un cliente de "gestoría integral". Entrada especializada: justificación y control de ayudas, minimis e IS de subvenciones; laboral multicentro y convenio; IVA de chatarra (ISP).

## Capa 1. Identidad, estructura societaria y legal
- **Razón social:** VIUDA DE LAURO CLARIANA, SL — aviso legal: https://www.viudaclariana.com/wp-content/uploads/2023/12/AVISO-LEGAL.pdf
- **CIF:** B60156163, **VERIFICADO** (coincide con el facilitado):
  - Aviso legal: "VIUDA DE LAURO CLARIANA, SL, con CIF B60156163" → https://www.viudaclariana.com/wp-content/uploads/2023/12/AVISO-LEGAL.pdf
  - Protección de datos: "Viuda Lauro Clariana, SL, CIF B60156163" → https://www.viudaclariana.com/wp-content/uploads/2023/12/PROTECCION-DE-DATOS.pdf
  - BDNS (API oficial): beneficiario "B60156163 VIUDA DE LAURO CLARIANA,S.L." → https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B60156163
- **Discrepancias menores (hecho):** el documento de protección de datos dice "Viuda Lauro Clariana, SL" (sin "de"), escribe la calle "Pons de Can Baruta" frente a "Ponts" y remite a http://www.viudaclariana.com/protecciondedatos, que no está enlazada en el menú. No hay condiciones de compra porque no hay tienda online.
- **Datos registrales (web):** RM Barcelona, tomo 24161, folio 38, hoja B65293 (aviso legal). El BORME confirma la H B 65293, I/A 71 (20.05.26): https://www.boe.es/borme/dias/2026/05/27/pdfs/BORME-A-2026-99-08.pdf
- **Domicilio social / oficina central:** C/ Ponts de Can Baruta s/n, Pol. Ind. Riera del Molí, 08750 Molins de Rei (aviso legal; https://www.viudaclariana.com/contacto/). Tel. +34 936 80 36 76, viudaclariana@viudaclariana.com.
- **Centros operativos (hecho, https://www.viudaclariana.com/plantas/):** 9 plantas:
  - Molins de Rei: no férricos de fragmentación 50.000 t/año, VFU 300 uds/día, RAEE 30.000 t/año, gestor ARC E-302.96.
  - Castellbisbal (E-764.02), Sant Boi de Llobregat (35.000 t/año, E-742.00), Zona Franca (E-955.06), Santa Coloma de Gramenet (E-743.00), L'Arboç, Tarragona (E-1005.07), Palau d'Anglesola, Lleida (E-1175.10), Gallur, Zaragoza (INAGA AR/AAI-1182) y Celrà, Girona (E-1578.15).
- **Actividad real (hecho):** recuperación y reciclaje de metales férricos y no férricos; descontaminación de VFU con tramitación de bajas; RAEE; cables; transformadores con PCB; neumáticos; baterías; preparación de CDR (combustible para cementeras); derribos y demoliciones industriales; flota de camiones grúa, prensas móviles y contenedores. Suministra materia prima a acerías, fundiciones y refinerías. Fundada en 1956. Fuentes: https://www.viudaclariana.com/, https://www.viudaclariana.com/procesos-industriales/, https://www.viudaclariana.com/materiales-y-servicios/
- **Certificaciones y asociaciones (hecho, https://www.viudaclariana.com/sostenibilidad/):** ISO 9001 e ISO 14001 (oficina central), ISO 45001 (Sant Boi), EMAS, homologación Ecoembes y pertenencia a la asociación de VFU, la FER, el Gremi de Recuperació de Catalunya y AETRAC.
- **CNAE:** sin_evidencia en fuente primaria.

## Capa 2. Estructura interna y madurez administrativa
- **RRHH propio (hecho):** "nuestro equipo de Recursos Humanos se pondrá en contacto contigo". El formulario permite elegir departamento: Producción (MAQUINISTAS, PALISTAS, SOPLETISTAS), Logística (CHÓFERS) y Administración (ADM BÁSCULA, ADMINISTRATIVOS). https://www.viudaclariana.com/trabaja-con-nosotros/ (versión catalana: https://www.viudaclariana.com/language/ca/carrecs/)
- **Gobierno corporativo (hecho BORME):** consejo de administración con consejeros, vicepresidente, secretario y vicesecretario; auditor de cuentas PROAUDIT SLP (2026). Ver Capa 3.
- **Canal de denuncias (hecho):** enlazado en la home, https://app.whistletrack.com/company/viuda-clariana. Hipótesis: lo obliga la Ley 2/2023 por tener 50 o más trabajadores.
- **Tamaño:** LinkedIn autodeclara "51-200 employees", fundada en 1956, 248 seguidores: https://www.linkedin.com/company/viudadelauroclariana-sl/ (autodeclarado).
- **E-commerce:** no hay.
- **Import/export:** sin_evidencia directa. Vende materia prima a acerías, fundiciones y refinerías, pero la web no indica países. Hipótesis: el mercado de chatarra suele tener operaciones intracomunitarias o de exportación.
- **Red territorial:** 9 plantas propias en 4 provincias catalanas más Zaragoza → plantilla multicentro (hecho: plantas; hipótesis: complejidad laboral).
- **Gestión de datos:** la cláusula de protección de datos prevé cesión "en la facultad de contratación y subcontratación... con los fines administrativos internos, incluido el tratamiento de datos de empleados" (PDF de protección de datos). Hipótesis: hay proveedores externos administrativos o laborales.

## Capa 3. Registros públicos y señales transaccionales
- **BORME (hecho, PDFs oficiales):**
  - 09/04/2025, BORME-A-2025-69-08, anuncio 166433: nombramientos de CONSEJERO y VICESECRETARIO (Pons Pujol, Toni) y VICEPRESIDENTE (Alegria Hermosilla, Francisco Javier); modificación del art. 15 de los estatutos. I/A 69 (2.04.25). https://www.boe.es/borme/dias/2025/04/09/pdfs/BORME-A-2025-69-08.pdf
  - 29/08/2025, BORME-A-2025-164-08, anuncio 388669: revoca a Alegria Bilhere, José María (apoderado y secretario no consejero) y nombra a Alegria Hermosilla, José María como CONSEJERO y SECRETARIO. I/A 70. https://www.boe.es/borme/dias/2025/08/29/pdfs/BORME-A-2025-164-08.pdf → **relevo generacional en la familia de control (inferencia por apellidos; hipótesis).**
  - 27/05/2026, BORME-A-2026-99-08, anuncio 252520: AUDIT.CUENT. PROAUDIT SLP. I/A 71 (20.05.26). https://www.boe.es/borme/dias/2026/05/27/pdfs/BORME-A-2026-99-08.pdf
  - Capital social: según un índice secundario, 15.080.960 € (https://openmercantil.es/empresa/viuda-de-lauro-clariana-sl). NO verificado en PDF oficial.
- **BDNS (hecho, API oficial, 6 concesiones):**
  - 2026-07-28: 20.000 €. Generalitat (Departament de Territori, Habitatge i Transició Ecològica), convocatoria 614414, transformación de flotas de transporte (RESVPD/664/2022).
  - 2026-03-30: 277.221 €. Fundación Biodiversidad (MITECO), conv. 768798, economía circular en el sector del plástico (PRTR).
  - 2026-03-19: préstamo de 700.000 € (no es subvención). Institut Català de Finances, conv. 826688, línea "ICF Ecoverda Canvi Climàtic", minimis. Ayuda equivalente declarada en BDNS: 32.050 €.
  - 2023-05-31: 5.000 € + 10.000 € + 5.000 €, conv. 660908 (flotas).
  - Fuente: https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B60156163
  - Detalle del proyecto de la Fundación Biodiversidad: "La línea de recuperación de Fluff". Molins de Rei, ejecución 10/03/2025-31/12/2025, presupuesto total 1.290.000 €, ayuda 277.221 €, estado "Finalizado". https://fundacion-biodiversidad.es/proyecto_prtr/investigacion-y-desarrollo-de-componentes-de-refrigeracion-sostenibles-a-partir-de-materiales-reciclados-para-fomentar-la-economia-circular-2/
  - La web declara: "adjudicataria de las ayudas para la transformación de flotas de transporte según el Real Decreto 983/2021" (https://www.viudaclariana.com/).
- **Contratación pública:** TED API FT~"LAURO CLARIANA" → 0 anuncios. PLACSP: no consultable por curl → `bloqueado`. Según un índice secundario, "PLACSP: sin adjudicaciones" (no verificado).
- **Empleo:** formulario abierto de candidaturas (hecho), sin vacantes fechadas publicadas. Vacantes en InfoJobs, Indeed o LinkedIn: sin_evidencia.

## Capa 4. Ecosistema local y rutas cálidas
- **Riera del Molí (hecho):** socio en "Empreses associades" (Metal·lúrgia) de https://rieradelmoli.com/, con ficha https://rieradelmoli.com/fitxa-lauro-clariana.html ("Instal·lacions autoritzades a Girona, Tarragona, Lleida i cinc a Barcelona").
- **mismo_poligono (verificado):** con CRIBILLES S.L. y LLORILASER S.L. (https://rieradelmoli.com/).
- **El Pla / AEBALL:** no aparece (https://elplamolins.org/empresas-el-pla-molins-de-rei/, https://www.aeball.com/es/empresas-asociadas). Comprobado sin resultado.
- **Prensa local (hecho):**
  - 14/01/2022: "Els treballadors de Viuda de Lauro Clariana protesten contra un canvi de conveni que els perjudica salarialment". La empresa pasó del convenio siderometalúrgico al de reciclaje; la plantilla habla de "uns 100 euros menys"; la empresa asegura que "s'ha respectat el salari". https://viumolinsderei.com/2022/01/14/els-treballadors-duna-empresa-de-la-riera-del-moli-protesten-contra-un-canvi-de-conveni-que-els-perjudica-salarialment/
  - 15/01/2019, titular: "Mor un treballador al caure-li un sac a sobre a l'empresa Viuda de Lauro Clariana" (accidente laboral). https://viumolinsderei.com/2019/01/15/mor-un-home-al-caure-li-un-sac-a-sobre-a-lempresa-viuda-de-lauro-clariana/ (titular visto en la búsqueda del diario; artículo no abierto).
- **PIMEC / Fòrum:** sin_evidencia.
- **Cruce con anclas y Lote #1:** sin coincidencia de domicilio, teléfono ni administradores → sin_evidencia.

## Capa 5. Ángulos comerciales para 5 Sentits
1. **Ayudas públicas en curso** (hecho BDNS): FB 277.221 €; préstamo ICF de 700.000 € con ayuda equivalente minimis de 32.050 €; flotas 2023 y 2026. Hipótesis: necesidad de soporte en la cuenta justificativa y el seguimiento de reintegros, el control de acumulación de minimis y la imputación fiscal de subvenciones en el IS. Venta consultiva puntual, no gestoría integral.
2. **Laboral multicentro con conflicto de convenio** (hecho: cambio a convenio de reciclaje en 2022 con protesta; 9 plantas en 2 CCAA; RRHH propio). Hipótesis: apoyo externo en convenios, plantilla de conductores y operarios, PRL documental (antecedente de accidente 2019, ISO 45001 solo en Sant Boi) y auditoría salarial o igualdad.
3. **IVA sectorial** (hipótesis basada en la actividad verificada): las entregas de chatarra y residuos están sujetas a inversión del sujeto pasivo (art. 84.Uno.2º.c LIVA), las compras VFU a particulares y las ventas a acerías y fundiciones pueden ser intracomunitarias. Ofrecer una revisión de IVA o SII como "segunda opinión". Interlocutor: administración o dirección financiera (auditada por PROAUDIT).

## Capa 6. Auditoría de búsquedas sin resultado
- TED API FT~"LAURO CLARIANA" → 0.
- PLACSP (https://contrataciondelestado.es/wps/portal/plataforma/buscadores/busqueda/) → no consultable por curl → `bloqueado`.
- Condiciones de compra / tienda → no existen.
- https://elplamolins.org/empresas-el-pla-molins-de-rei/ → no aparece. https://www.aeball.com/es/empresas-asociadas → no aparece.
- Búsqueda web PIMEC/Fòrum Empresarial del Llobregat + Clariana → sin resultado.
- Vacantes InfoJobs/Indeed/LinkedIn (vía buscador) → sin vacantes verificables.
- Certificados ISO (PDF https://www.viudaclariana.com/wp-content/uploads/2023/09/Certificados-todas-las-ISO-vigentes.pdf) → PDF escaneado sin texto extraíble, no se pudieron leer fechas de vigencia.
- X: no consultado.

## URLs verificadas en vivo
- https://www.viudaclariana.com/wp-content/uploads/2023/12/AVISO-LEGAL.pdf
- https://www.viudaclariana.com/wp-content/uploads/2023/12/PROTECCION-DE-DATOS.pdf
- https://www.viudaclariana.com/
- https://www.viudaclariana.com/plantas/
- https://www.viudaclariana.com/procesos-industriales/
- https://www.viudaclariana.com/materiales-y-servicios/
- https://www.viudaclariana.com/sostenibilidad/
- https://www.viudaclariana.com/trabaja-con-nosotros/
- https://www.viudaclariana.com/language/ca/carrecs/
- https://www.viudaclariana.com/contacto/
- https://fundacion-biodiversidad.es/proyecto_prtr/investigacion-y-desarrollo-de-componentes-de-refrigeracion-sostenibles-a-partir-de-materiales-reciclados-para-fomentar-la-economia-circular-2/
- https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B60156163
- https://www.boe.es/borme/dias/2025/04/09/pdfs/BORME-A-2025-69-08.pdf
- https://www.boe.es/borme/dias/2025/08/29/pdfs/BORME-A-2025-164-08.pdf
- https://www.boe.es/borme/dias/2026/05/27/pdfs/BORME-A-2026-99-08.pdf
- https://rieradelmoli.com/ y https://rieradelmoli.com/fitxa-lauro-clariana.html
- https://viumolinsderei.com/2022/01/14/els-treballadors-duna-empresa-de-la-riera-del-moli-protesten-contra-un-canvi-de-conveni-que-els-perjudica-salarialment/
- https://www.linkedin.com/company/viudadelauroclariana-sl/
- https://openmercantil.es/empresa/viuda-de-lauro-clariana-sl — SECUNDARIA (solo capital, no verificado).
