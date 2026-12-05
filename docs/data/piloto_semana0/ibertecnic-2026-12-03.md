---
schema_version: 1
branch_id: "5sentits"
entity_type: company
network_role: prospect
name: "IBERTECNIC S.L."
normalized_name: "IBERTECNIC SL"
cif: "B08835308"
cif_verification_status: verified
vertical_key: ingenieria_industria_tecnico
founded_year: 1983
postal_code: "08750"
location_label: "Pol. Ind. El Pla, Molins de Rei"
website: "https://ibertecnic.com"
contact_phone: "934739137"
data_origin: manual_voluntary
web_status: ok
admin_maturity:
  has_internal_accounting: true
  has_dpd: true
  employee_band: unknown
signals:
  - signal_type: aval_ico_garantia
    summary: "Aval ICO GARANTÍA 100000 EUR, ayudaEquivalente 0"
    source_url: "https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&nifCif=B08835308"
    dedupe_key: "B08835308|aval_ico_garantia|632240"
  - signal_type: compliance_web_roto
    summary: "Datos registrales del aviso legal desfasados frente al BORME"
    source_url: "https://ibertecnic.com/aviso-legal/"
    dedupe_key: "B08835308|compliance_web_roto|aviso-legal"
relationships:
  - target_normalized_name: "ASSOCIACIO POL IND EL PLA"
    relationship_type: miembro_asociacion
    layer: 4
    public_source: "https://elplamolins.org/empresa/ibertecnic/"
  - target_normalized_name: "AEBALL"
    relationship_type: miembro_asociacion
    layer: 4
    public_source: "https://www.aeball.com/es/empresas-asociadas"
ecosystem_nodes:
  - "ASSOCIACIO POL IND EL PLA"
  - "AEBALL"
---
# IBERTECNIC, S.L. — ficha 2026-12-03 (nivelada)
<!-- Resumen (máx. 10 líneas). Nivelación 2026-12-03 tarde: BORME, BDNS, TED, equipo, empleo, cruces y Capa 7 -->
1. Distribuidor oficial de arrastradores eléctricos Mastermover, limpieza Profilgate & Heute, alfombrillas Noopli, bandas de acero Berndorf y extrusores Xtrutech, con servicio técnico propio, repuestos y reacondicionamiento. Fundada en 1983. CIF B08835308 VERIFICADO. Sede en Llobregat 6-8, nave 2, Pol. Ind. El Pla, Molins de Rei.
2. **NUEVO (BDNS):** aval ICO de 100.000 € (instrumento GARANTÍA, ayuda equivalente 0 €) del 15/11/2023, Línea Ucrania (RD-l 6/2022). Es financiación bancaria avalada, NO una subvención. Sin Kit Digital ni Kit Consulting.
3. **NUEVO (BORME):** el último acto publicado es el traslado del domicilio a El Pla (03/10/2016, H B 33047). No constan cambios de administrador, capital ni auditor desde 2009 en las fuentes oficiales consultadas.
4. **NUEVO (anomalía):** el aviso legal da unos datos registrales antiguos ("H.58354, F.155, T.5359, L.4663, Secc.2ª") distintos de los del BORME (T 22205, F 164, S 8, H B 33047).
5. **NUEVO (TED):** 0 avisos como licitador o adjudicataria.
6. **Empleo:** no verificable en esta nivelación. Las copias locales de es.jobberbase.com son la página de desafío Cloudflare; curl a jobberbase y a spainjobs.io el 2026-12-03 ~19:50 devolvió 403. Stop (2 bloqueos). No se usan como hecho los detalles de Odoo, Portugal ni salarios. Vacante activa a hoy: sin_evidencia.
7. **NUEVO (equipo web):** 6 puestos visibles: dirección general (CEO), contabilidad interna, 2 ingenieros de ventas por línea de marca, asesoría comercial de repuestos y servicio técnico. Tiene DPD nombrado (dpd@).
8. Cruces: comparte con Stratenex la membresía de El Pla y la calle (Llobregat 6-8 frente a Llobregat 15 en la web de Stratenex), pero sin teléfono, administrador ni relación comercial común → sin_evidencia de vínculo.
9. La ficha de El Pla sigue describiéndola con otra actividad (sistemas hidráulicos y mangueras).
10. Ángulos: IVA intracomunitario y aduanas a validar (distribuye marcas de fabricantes cuya sede la web no indica), laboral y PRL del técnico de servicio visible en la web, y regularización de los datos registrales y del aval ICO.

## Capa 1. Identidad, estructura societaria y legal
- **Razón social y CIF (hecho):** "Su denominación social es: IBERTECNIC S.L. … Su CIF es: B08835308. Su domicilio social está en: Llobregat 6-8 Nave 2 Pol. Ind. El Pla 08750 Molins de Rei" → https://ibertecnic.com/aviso-legal/. También en la BDNS oficial: "B08835308 IBERTECNIC SL" → https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B08835308
- **Datos registrales en la web:** "Inscrita en el Registro Mercantil de Barcelona H.58354, F.155, T.5359, L.4663, Secc.2ª" (https://ibertecnic.com/aviso-legal/).
- **Datos registrales en el BORME (hecho):** T 22205, F 164, S 8, H B 33047, I/A 11 → https://www.boe.es/borme/dias/2016/10/03/pdfs/BORME-A-2016-189-08.pdf. Discrepancia en Capa 7.
- **Domicilio social (hecho, BORME):** "CL LLOBREGAT, 6-8, NAVE 2, POL.INDUSTRIAL EL PLA (MOLINS DE REI)", inscrito el 23.09.16 (mismo PDF). molins_hq_verified = true.
- **Domicilio anterior (SECUNDARIA, no verificado):** C/ Mestre Joan Corrales 14-16, Esplugues de Llobregat; antigua forma "IBERTECNIC SA" (https://www.einforma.com/informacion-empresa/ibertecnic).
- **Fundación:** "Fundada en 1983" (https://ibertecnic.com/empresa/). Agregador (SECUNDARIA): constitución el 20/07/1983 (https://www.iberinform.es/empresa/32976/ibertecnic).
- **Actividad (hecho):** distribuidor oficial de Mastermover, Profilgate & Heute y Noopli; aplicaciones en alimentación, energía, aeronáutica/MRO, automoción, farma y logística (https://ibertecnic.com/empresa/). Líneas Berndorf Band Group y Xtrutech (equipo comercial dedicado, misma página).
- **Objeto social / CNAE:** sin_evidencia en fuente primaria. Agregador (SECUNDARIA): CNAE 4662, objeto "manipulación y transformación de hierros y aceros… fabricación y venta de elementos y componentes de máquinas" (https://www.iberinform.es/empresa/32976/ibertecnic). Hipótesis: el objeto inscrito es antiguo frente a la actividad actual de distribución.
- **Administración:** el BORME digital (desde 2009) no publica actos de cargos. Agregador (SECUNDARIA, BORME de 1998 y 2002 no verificado en PDF oficial): ADMINISTRADOR GRACIA LLORACH ALBERTO JUAN (30/06/1998) y APODERADO GRACIA ESCORIHUELA FELICISIMO (11/04/2002) → https://www.iberinform.es/empresa/32976/ibertecnic. Hipótesis: el "Managing Director (CEO)" de la web es ese administrador (coincide nombre y apellido). Empresa familiar: hipótesis.

## Capa 2. Estructura interna y madurez administrativa
- **Equipo visible (hecho, https://ibertecnic.com/empresa/, sección "Equipo"; se describen cargos, no se copian nombres):**
  - 1 × Managing Director (CEO).
  - 1 × Accountant (contabilidad interna en plantilla).
  - 2 × Sales engineer: uno para Mastermover y Profilgate/Heute, otro para Berndorf Band Group y Xtrutech.
  - 1 × Commercial Advisor de repuestos (Mastermover, Profilgate & Heute).
  - 1 × Technical service (técnico de servicio).
  - Total visible: 6 personas, todas con correo nominativo @ibertecnic.com. Dos comparten apellido con la dirección (hipótesis de empresa familiar).
- **Servicio técnico (hecho, https://ibertecnic.com/servicio-tecnico/):** mantenimiento correctivo y preventivo, planes de mantenimiento, calibración, "amplio stock de repuestos y consumibles originales", reacondicionamiento y modernización, actualización de software. "Contamos con un equipo de técnicos altamente cualificados".
- **Empleo 2026:** no verificado (ver Capa 3 y Capa 6). No se usa como hecho.
- **Protección de datos (hecho):** "El Responsable ha nombrado un DPD … dpd@ibertecnic.com", revisión del 19.05.2020 (https://ibertecnic.com/politica-privacidad/). Madurez de cumplimiento superior a la media de las micro-pymes.
- **Dimensionamiento (inferencia):**
  - **Hecho:** hay una contable (Accountant) en el equipo publicado de la web. El día a día contable aparenta estar internalizado. Un administrativo-comercial nuevo: sin_evidencia.
  - **Hipótesis:** con contable interna, el encaje no es gestoría básica sino apoyo especializado en (a) IVA intracomunitario, Intrastat y aduanas, si las marcas que distribuye se compran fuera de España (país de origen: sin_evidencia en la web); (b) laboral de técnico de servicio y, si existe, taller (convenio, PRL, desplazamientos a cliente). Odoo y ventas a Portugal: no verificados.
- **Tamaño:** sin segmento oficial (no hay Kit Digital). 6 cargos visibles en la web. Vacantes 2026 no verificadas. Agregadores no usados.

## Capa 3. Registros públicos y señales transaccionales
- **BORME (hecho, PDF oficial):**
  - 03/10/2016, BORME-A-2016-189-08, anuncio 396246: "IBERTECNIC SL. Cambio de domicilio social. CL LLOBREGAT, 6-8, NAVE 2, POL.INDUSTRIAL EL PLA (MOLINS DE REI). Datos registrales. T 22205, F 164, S 8, H B 33047, I/A 11 (23.09.16)" → https://www.boe.es/borme/dias/2016/10/03/pdfs/BORME-A-2016-189-08.pdf
  - Posteriores a 2016: ningún acto encontrado (búsqueda web site:boe.es y agregadores coinciden en que el último acto es de 2016). Sin cambios de administrador, apoderados, capital, auditoría ni estatutos publicados desde 2009 → sin_evidencia de cambios.
  - Anteriores a 2009 (nombramientos de 1998 y 2002, depósitos 1990-2011): solo en agregadores, SECUNDARIA (https://www.iberinform.es/empresa/32976/ibertecnic, https://www.einforma.com/informacion-empresa/ibertecnic). Los PDF del BORME de 2002 con la ruta /borme/dias/2002/... devolvieron 404 → no verificados.
- **BDNS (hecho, API oficial):** 1 registro.
  - 2023-11-15 · instrumento **GARANTÍA** · importe 100.000 € · **ayudaEquivalente 0 €** · conv. 632240 "Línea de avales ICO para la cobertura por cuenta del Estado de la financiación otorgada por entidades financieras a empresas y autónomos. RD-l 6/2022 Plan Nacional de respuesta a las consecuencias económicas y sociales de la guerra en Ucrania" · órgano: Instituto de Crédito Oficial. **No es una subvención:** es un aval público sobre un préstamo bancario. El importe del préstamo subyacente no consta.
  - Fuente: https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B08835308
  - Sin Kit Digital, Kit Consulting, I+D+i ni eficiencia energética.
- **Contratación pública (hecho, API TED):** `FT~"IBERTECNIC"`, `organisation-name-tenderer~"IBERTECNIC"` y `winner-name~"IBERTECNIC"` → 0 avisos. https://api.ted.europa.eu/v3/notices/search (POST). PLACSP → `bloqueado`. Contratos menores: sin PDF oficial encontrado → sin_evidencia.
- **Empleo (más allá de LinkedIn):**
  - es.jobberbase.com y spainjobs.io: `bloqueado` (copias locales = desafío Cloudflare; curl 403 el 2026-12-03 ~19:50, sin nuevo reintento). Los textos de vacantes, Odoo, Portugal y salarios que constaban en un borrador anterior **no se conservan como hecho**.
  - Vacante activa o cerrada: sin_evidencia.

## Capa 4. Ecosistema local y rutas cálidas
- **Asoc. Empresaris i Propietaris Pol. Ind. El Pla (hecho):** ficha de socio "IBERTECNIC S.L. … distribució i muntatge de sistemes hidràulics, pneumàtics… neteja i prova de mangueres", con tel. +34 93 473 91 37 y adreça Carrer Llobregat 6-8, Nau 2 → https://elplamolins.org/empresa/ibertecnic/. Aparece en https://elplamolins.org/empresas-el-pla-molins-de-rei/
- **AEBALL (hecho):** enlace a ibertecnic.com en https://www.aeball.com/es/empresas-asociadas (reverificado 2026-12-03).
- **Riera del Molí:** no aparece en https://rieradelmoli.com/
- **Viu Molins de Rei:** https://viumolinsderei.com/?s=Ibertecnic → "Sense resultats" (pase anterior).
- **Cruce con Stratenex (Lote #2):** ambas son socias de El Pla (co-membresía, hecho). Stratenex tiene en su página de contacto "Carrer Llobregat, 15" (https://stratenex.com/contacto/) frente a Llobregat 6-8 de Ibertecnic: misma calle, distinto número. Teléfonos distintos (93 473 91 37 frente a 669 182 855 / 609 807 908). No hay administradores comunes (el BORME de Stratenex no menciona a Ibertecnic). **Relación comercial o societaria: sin_evidencia.** La co-membresía no es relación.
- **Cruce con el resto del Lote #2 y las anclas:** teléfono y domicilio distintos de Cribilles, Clariana, Biocablan, Llorilaser, 1978 Buildings e Instain (Verge del Pilar 2, 4-2; 625 594 820). Murotech sin web → sin_evidencia.
- **Ruta de entrada:** cálida vía El Pla y AEBALL (socio de ambas). Hecho: la asociación es el canal. Hipótesis: Stratenex, como socio de El Pla que vende marketing a pymes, podría ser un aliado de derivación (no hay relación verificada).

## Capa 5. Ángulos consultivos para 5 Sentits
1. **Comercio exterior e IVA intracomunitario** (hecho: distribuidor oficial de Mastermover, Profilgate & Heute, Noopli, Berndorf Band Group y Xtrutech, https://ibertecnic.com/empresa/). País de los fabricantes y ventas a Portugal: sin_evidencia. Ofrecer: revisar si hay 349/303, Intrastat, ROI/VIES o DUA. Validar en la primera llamada.
2. **Laboral y PRL de servicio técnico** (hecho: un Technical service en el equipo web y página de servicio técnico con mantenimiento, calibración y reacondicionamiento, https://ibertecnic.com/empresa/, https://ibertecnic.com/servicio-tecnico/). Ofrecer: convenio, desplazamientos a cliente y dietas, PRL. Odoo: sin_evidencia.
3. **Regularización mercantil y financiera** (hecho: datos registrales antiguos en el aviso legal frente al BORME; aval ICO garantía 100.000 €, ayuda equivalente 0 €, 15/11/2023). Objeto social desfasado: solo agregador. Ofrecer: actualizar textos legales; seguimiento del préstamo avalado ICO (el principal del préstamo no consta en BDNS).

## Capa 6. Auditoría explícita de búsquedas sin resultado / bloqueados
- BORME posterior a 2016 → sin actos. BORME de 2002 (PDF por ruta /borme/dias/2002/...) → 404, no verificable por esa vía.
- TED → 0. PLACSP → `bloqueado`.
- https://es.jobberbase.com/trabajo-recambios/molins-de-rei y https://www.spainjobs.io/companies/marlex-staffing/administrativoa-comercial--8412854371 → 403 / desafío Cloudflare. Copias en /workspace/lote1-raw/jb_*.html = "Just a moment…". `bloqueado`. No se usa el contenido de esas ofertas.
- InfoJobs/Indeed en origen → no verificado en esta nivelación.
- Riera del Molí, Viu Molins de Rei → no aparece.
- Fòrum Empresarial del Llobregat / PIMEC → sin menciones (pase anterior). X → 0 posts (pase anterior).

## Capa 7. Variables emergentes y anomalías fuera de guion
- **Datos registrales del aviso legal desfasados** ("H.58354, F.155, T.5359, L.4663, Secc.2ª", formato del libro de SA anterior a 1990) frente al BORME (H B 33047, T 22205). Incumplimiento formal de la LSSI art. 10 y señal de que no se revisan los textos legales desde la transformación SA→SL (que figura solo en agregador).
- **Actividad mal descrita en la asociación** (hidráulica y mangueras en El Pla frente a manutención y limpieza en la web): perfil público incoherente. Posible antigua línea de negocio (hipótesis).
- **Aval ICO Ucrania (2023)**: endeudamiento bancario avalado en un contexto de subida de costes. Señal de financiación externa, no de dificultad (sin más datos).
- **Sin actos BORME publicados desde el cambio de domicilio de 2016** (último verificado: BORME-A-2016-189-08). Crecimiento de plantilla y migración de ERP: sin_evidencia. No se afirma desfase estatutario por esas causas.
- **DPD nombrado en una pyme de este tamaño**: madurez de cumplimiento atípica. Cliente exigente con la documentación (cualificación positiva).

## URLs verificadas en vivo
- https://ibertecnic.com/aviso-legal/ (recomprobada 2026-12-03 tarde)
- https://ibertecnic.com/
- https://ibertecnic.com/empresa/
- https://ibertecnic.com/servicio-tecnico/
- https://ibertecnic.com/politica-privacidad/
- https://ibertecnic.com/noticias/ (pase anterior: último post 30/09/2026)
- https://ibertecnic.com/page-sitemap.xml
- https://elplamolins.org/empresa/ibertecnic/
- https://elplamolins.org/empresas-el-pla-molins-de-rei/
- https://www.aeball.com/es/empresas-asociadas
- https://stratenex.com/contacto/ (solo cruce, dato de la ficha del Lote #2)
- https://www.boe.es/borme/dias/2016/10/03/pdfs/BORME-A-2016-189-08.pdf
- https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B08835308
- https://api.ted.europa.eu/v3/notices/search (POST; FT~"IBERTECNIC")
- https://es.jobberbase.com/trabajo-recambios/molins-de-rei → 403 / Cloudflare (`bloqueado`; no se usa)
- https://www.spainjobs.io/companies/marlex-staffing/administrativoa-comercial--8412854371 → 403 el 2026-12-03 ~19:50 (`bloqueado`; no se usa)
- SECUNDARIA (no fuente): https://www.iberinform.es/empresa/32976/ibertecnic, https://www.einforma.com/informacion-empresa/ibertecnic
- Copias locales: /workspace/lote1-raw/ (BORME-A-2016-189-08.*, bdns_B08835308.json, ted_ibertecnic.json, ib_*.html)
