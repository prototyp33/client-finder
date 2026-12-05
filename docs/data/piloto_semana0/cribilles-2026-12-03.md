---
schema_version: 1
branch_id: "5sentits"
entity_type: company
network_role: prospect
name: "CRIBILLES S.L."
normalized_name: "CRIBILLES SL"
cif: "B61688008"
cif_verification_status: provided_unverified
vertical_key: ingenieria_industria_tecnico
founded_year: 1987
postal_code: "08750"
location_label: "Pol. Ind. Riera del Molí, Molins de Rei"
website: "https://cribilles.com"
contact_phone: "936688209"
estimated_size: small_3_10
data_origin: manual_voluntary
web_status: compromised
admin_maturity:
  employee_band: "3_9"
  employee_band_source: "linkedin_autodeclarado"
signals:
  - signal_type: relevo_grupo_familiar
    summary: "Relevo admin en CRIBILLES + MANUTENCION CRIBILLES + PACRI 2001"
    source_url: "https://www.boe.es/borme/dias/2024/07/31/pdfs/BORME-A-2024-146-08.pdf"
    dedupe_key: "B61688008|relevo_grupo_familiar|BORME-A-2024-146-08"
  - signal_type: compliance_web_roto
    summary: "Web caída HTTP 500 y aviso legal inyectado con spam casino"
    source_url: "https://cribilles.com/aviso-legal/"
    dedupe_key: "B61688008|compliance_web_roto|web-hack"
traction:
  zero_public_traction: true
relationships:
  - target_normalized_name: "ASSOCIACIO POL IND RIERA DEL MOLI"
    relationship_type: miembro_asociacion
    layer: 4
    public_source: "https://rieradelmoli.com/fitxa-cribilles.html"
ecosystem_nodes:
  - "ASSOCIACIO POL IND RIERA DEL MOLI"
---
# CRIBILLES S.L. — ficha 2026-12-03
<!-- Resumen (máx. 10 líneas) -->
1. Taller de construcciones mecánicas y montajes industriales (manutención, automatización, soldadura, logística) en C/ Can Rabella 1, Pol. Ind. Riera del Molí. Fundada en 1987 (ficha del polígono).
2. Web oficial cribilles.com CAÍDA hoy (HTTP 500 "error crítico" de WordPress) y /aviso-legal/ INYECTADA con spam de casino ("Best Online Casino 2026" + script externo) → aviso legal LSSI inaccesible y web comprometida.
3. BORME 31/07/2024: relevo generacional. Rafael Cribilles Pesarrodona sale y entra Rafael Cribilles Padilla como administrador único en 3 sociedades: CRIBILLES SL, MANUTENCION CRIBILLES SL y PACRI 2001 SL.
4. CIF B61688008: facilitado, no verificado en fuente primaria (la web está caída; la BDNS no da resultados con ese NIF). Solo un índice secundario (OpenMercantil) lo asocia a Cribilles, S.L.
5. Socio de la Associació d'Empresaris Polígon Industrial Riera del Molí. Es del mismo polígono que Llorilaser y Viuda de Lauro Clariana (Lote #2).
6. BDNS: 0 concesiones con B61688008. TED: 0. Empleo: sin_evidencia. LinkedIn: 2-10 empleados (autodeclarado).
7. Ángulos: grupo familiar de 3 sociedades tras el relevo (planificación mercantil/fiscal, operaciones vinculadas), web legal caída (LSSI) y taller metal con proyectos de automatización (I+D+i, hipótesis).

## Capa 1. Identidad, estructura societaria y legal
- **Razón social:** CRIBILLES S.L. — ficha de socio: https://rieradelmoli.com/fitxa-cribilles.html (verificada hoy). En el BORME figura como "CRIBILLES SL", H B 183259, Sección 8 (Barcelona): https://www.boe.es/borme/dias/2024/07/31/pdfs/BORME-A-2024-146-08.pdf
- **CIF/NIF:** `B61688008`, **facilitado, no verificado** en fuente primaria. Sin aviso legal accesible (ver abajo). La consulta de la API BDNS con B61688008 devuelve 0 resultados, así que tampoco lo confirma. Contraste secundario (no válido como prueba): OpenMercantil indexa "Cribilles, S.L. · CIF B61688008", https://openmercantil.es/empresa/cribilles-sl
- **Aviso legal / Política de privacidad / Condiciones:** NO VERIFICABLES.
  - https://cribilles.com/ → HTTP 500 "Ha habido un error crítico en esta web" (WordPress), consultado 2026-12-03 18:39 CET, también en www. y http://.
  - https://cribilles.com/aviso-legal/ y /avis-legal/ → HTTP 200, pero el contenido es una página de spam: `<title>Best Online Casino 2026</title>` y un script base64 que llama a `gamblersrules.com` y `counter.yadro.ru`. **Web comprometida.**
  - /politica-de-privacidad/, /contacto/, /empresa/, /contactar/, sitemap y wp-json → HTTP 500.
  - Wayback Machine (snapshots 2026-07 de /contactar/ y /empresa/) → HTTP 500 → `bloqueado`.
- **Domicilio / centro operativo:** C/ Can Rabella, 1, Pol. Ind. Riera del Molí, 08750 Molins de Rei; T. +34 93 668 82 09; cribilles@cribilles.com, según https://rieradelmoli.com/fitxa-cribilles.html. Domicilio social registral: sin_evidencia (el BORME de 2024 no lo publica).
- **Datos registrales:** H B 183259, I/A 4 (23.07.24), según BORME-A-2024-146-08. Tomo y folio: sin_evidencia.
- **Actividad real (hecho, ficha del polígono):** "Construcciones mecánicas y montajes industriales"; gestión, diseño, desarrollo, fabricación, instalación y mantenimiento de sistemas y maquinaria para manutención, automatización, soldadura, manipulación y logística; proyectos "llave en mano"; fundación en Barcelona en 1987. Fuente: https://rieradelmoli.com/fitxa-cribilles.html
- **Solo snippet de buscador (NO verificado en vivo, la web está caída):** taller e ingeniería propios, orientación a manutención y automoción, documentos "Certificado ISO 14001 CRIBILLES S.L." y "Certificado ISO 14001 emplazamiento MANUTENCIÓN CRIBILLES S.L.", "Código de conducta para proveedores" y "Certificado de la huella de carbono". Tratar como pista, no como hecho.
- **CNAE:** sin_evidencia en fuente primaria. No se usan agregadores.

## Capa 2. Estructura interna y madurez administrativa
- **Grupo de sociedades (hecho, BORME):** el mismo acto del 23.07.24 afecta a tres sociedades con el mismo administrador entrante: CRIBILLES SL (H B 183259), MANUTENCION CRIBILLES SL (H B 442162) y PACRI 2001 SL (H B 183257). https://www.boe.es/borme/dias/2024/07/31/pdfs/BORME-A-2024-146-08.pdf
  - Hipótesis: PACRI 2001 podría ser patrimonial o holding familiar y Manutención Cribilles una sociedad operativa hermana (el snippet ISO menciona un "emplazamiento Manutención Cribilles"). No verificado.
- **Tamaño:** LinkedIn autodeclara "2-10 employees", 7 perfiles vinculados y 17 seguidores: https://www.linkedin.com/company/cribilles-sl/ (dato autodeclarado, no registral).
- **Departamento administrativo / RRHH propio:** sin_evidencia (web caída).
- **E-commerce:** sin_evidencia; no es una actividad de venta online por su naturaleza (proyectos a medida).
- **Import/export, intra-UE:** sin_evidencia. El snippet menciona certificados ISO en ES/EN/DE (pista de clientes germanohablantes o del sector automoción: hipótesis).
- **Red de agentes/delegaciones:** sin_evidencia.

## Capa 3. Registros públicos y señales transaccionales
- **BORME (hecho):** BORME-A-2024-146-08, 31/07/2024, anuncios 336865-336867: "Revocaciones. ADMINISTR.: CRIBILLES PESARRODONA RAFAEL. Nombramientos. ADM.UNICO: CRIBILLES PADILLA RAFAEL" en CRIBILLES SL, MANUTENCION CRIBILLES SL y PACRI 2001 SL. https://www.boe.es/borme/dias/2024/07/31/pdfs/BORME-A-2024-146-08.pdf → **relevo generacional en la administración de las 3 sociedades.**
  - Actos posteriores a 31/07/2024: sin evidencia en lo consultado. Según el índice secundario, la última publicación es de 31/07/2024: https://openmercantil.es/empresa/cribilles-sl
  - Un agregador menciona un nombramiento de apoderados mancomunados en 2013 (BORME-A-2013-109-08). No verificado en el PDF oficial; es antiguo.
- **BDNS:** 0 concesiones para B61688008, https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B61688008 (NIF no verificado: con otro NIF podría haber resultados).
- **Contratación pública:** TED (API oficial, búsqueda de texto completo "CRIBILLES") → 0 anuncios. PLACSP: buscador no consultable por curl (formulario dinámico) → `bloqueado`.
- **Empleo:** sin_evidencia. Un snippet de un agregador de empleo (jobatus) sugería una oferta de tornero; la página no cargó (HTTP 000) → `bloqueado`, no verificada.

## Capa 4. Ecosistema local y rutas cálidas
- **Polígon Industrial Riera del Molí (hecho):** aparece en "Empreses associades" (Metal·lúrgia: "Cribillés"), https://rieradelmoli.com/, y tiene ficha propia en https://rieradelmoli.com/fitxa-cribilles.html. Contacto de la asociación: admin@rieradelmoli.com, tel. 691 348 044 (https://rieradelmoli.com/).
- **mismo_poligono (verificado):** con **LLORILASER S.L.** (C/ Can Rabella 6-8, misma calle) y **VIUDA DE LAURO CLARIANA S.L.**, ambas en "Empreses associades" de https://rieradelmoli.com/. Ningún otro vínculo (cliente, proveedor, administrador): sin_evidencia.
- **El Pla:** no aparece en https://elplamolins.org/empresas-el-pla-molins-de-rei/ (Comprobado sin resultado).
- **AEBALL:** no aparece en https://www.aeball.com/es/empresas-asociadas (Comprobado sin resultado).
- **PIMEC / Fòrum Empresarial del Llobregat:** sin_evidencia.
- **Prensa local:** https://viumolinsderei.com/?s=Cribilles devuelve un artículo de 2022 sobre una exposición del artista "Cribillés" (https://viumolinsderei.com/2022/03/17/cribilles-reflexiona-sobre-el-paper-social-de-lart-a-ca-nametller-molins-de-rei/). Es un homónimo cultural, NO la empresa.
- **Cruce con anclas:** 1978 Buildings / Instain Systems (Verge del Pilar 2, 4-2; tel. 625 594 820) y Murotech: sin coincidencia de domicilio ni teléfono → sin_evidencia. Lote #1 (Aldingás, Ibertecnic, MEIG): sin_evidencia.

## Capa 5. Ángulos comerciales para 5 Sentits
1. **Relevo generacional y grupo de 3 sociedades** (hecho BORME 2024). Hipótesis de venta: revisar la estructura del grupo familiar (holding o patrimonial, operaciones vinculadas entre las sociedades y su documentación, exenciones de empresa familiar en IP/ISD tras el cambio de administrador) y ofrecer la secretaría mercantil de las 3 sociedades (cuentas anuales, libros, actas).
2. **Web legal caída y comprometida** (hecho: 500 + spam en /aviso-legal/). Hoy no se cumple la información obligatoria del art. 10 LSSI. Es una entrada "de servicio": avisar del problema y ofrecer la revisión de los textos LSSI/RGPD. Hipótesis de derivación: soporte IT local (Instain Systems es ancla IT en Molins), sin relación verificada entre ambas.
3. **Taller metal con automatización y robótica** (hecho: actividad). Hipótesis: proyectos de ingeniería a medida con posible encaje en deducción por I+D+i o innovación tecnológica (art. 35 LIS) y gestión laboral de personal de montaje desplazado a planta del cliente. Validar en la primera llamada.

## Capa 6. Auditoría de búsquedas sin resultado
- https://cribilles.com/, https://www.cribilles.com/, http://cribilles.com/ → HTTP 500 (2 intentos) → `bloqueado`.
- https://cribilles.com/aviso-legal/, /avis-legal/ → spam de casino (web comprometida), sin datos legales.
- https://cribilles.com/politica-de-privacidad/, /contacto/, /empresa/, /contactar/, /sitemap.xml, /wp-sitemap.xml, /wp-json/wp/v2/pages → HTTP 500.
- Wayback (web.archive.org snapshots 2026-07) → HTTP 500 → `bloqueado`.
- BDNS API nifCif=B61688008 → 0.
- TED API FT~"CRIBILLES" → 0.
- PLACSP https://contrataciondelestado.es/wps/portal/plataforma/buscadores/busqueda/ → página dinámica no consultable por curl → `bloqueado`.
- https://elplamolins.org/empresas-el-pla-molins-de-rei/ → no aparece.
- https://www.aeball.com/es/empresas-asociadas → no aparece.
- https://viumolinsderei.com/?s=Cribilles → solo homónimo artístico.
- Búsqueda web "Fòrum Empresarial del Llobregat" / "PIMEC Baix Llobregat" + Cribilles → sin resultado.
- Empleo (InfoJobs/Indeed/LinkedIn vía buscador) → sin vacante verificable; jobatus → `bloqueado`.
- X: no consultado.

## URLs verificadas en vivo
- https://rieradelmoli.com/fitxa-cribilles.html — razón social, actividad, 1987, dirección, teléfono, email.
- https://rieradelmoli.com/ — listado "Empreses associades" (Cribillés, Llorilaser, Viuda de Lauro Clariana) y contacto de la asociación.
- https://www.boe.es/borme/dias/2024/07/31/pdfs/BORME-A-2024-146-08.pdf — cambio de administrador en CRIBILLES SL, MANUTENCION CRIBILLES SL y PACRI 2001 SL.
- https://www.linkedin.com/company/cribilles-sl/ — 2-10 empleados (autodeclarado), 17 seguidores.
- https://cribilles.com/aviso-legal/ — evidencia de la web comprometida (spam de casino).
- https://openmercantil.es/empresa/cribilles-sl — SECUNDARIA (solo contraste del CIF).
