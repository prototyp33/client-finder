---
schema_version: 1
branch_id: solfico
entity_type: company
network_role: prospect
name: "VETERINARIS VILANOVA S.L."
normalized_name: "VETERINARIS VILANOVA SL"
cif: null
cif_verification_status: missing
vertical_key: salud_clinicas_bienestar
founded_year: 2005
postal_code: "08800"
location_label: "Av. del Garraf 12, Vilanova"
contact_phone: "938145781"
data_origin: manual_voluntary
web_status: parking
admin_maturity:
  employee_band: unknown
signals:
  - signal_type: regimen_intermediacion
    summary: "BORME 2009: prestación en régimen de intermediación (no SLP)"
    source_url: "https://www.boe.es/borme/dias/2009/01/29/pdfs/BORME-A-2009-19-08.pdf"
    dedupe_key: "VETERINARIS VILANOVA SL|regimen_intermediacion|BORME-A-2009-19-08"
  - signal_type: compliance_web_roto
    summary: "Dominio aparcado IONOS/Sedo; directorio municipal aún enlaza"
    source_url: "https://www.veterinarisvilanova.com/"
    dedupe_key: "VETERINARIS VILANOVA SL|compliance_web_roto|parking"
field_sources:
  cif_secundaria:
    value: "B63669964"
    url: null
    source_kind: agregador_secundaria
traction:
  zero_public_traction: true
flags:
  activity_confirmed: true
---
# VETERINARIS VILANOVA, S.L. (nombre comercial «Veterinaris» / «Veterinaris Barri de Mar») — ficha 2026-12-03 (Lote #3B · Solfico, Vilanova i la Geltrú)
<!-- Resumen (máx. 10 líneas) -->
1. **Identidad: parcialmente verificada.** Hecho: existe «VETERINARIS VILANOVA SL» en el RM de Barcelona, hoja **B 296095** (BORME 29/01/2009). El domicilio en Av. del Garraf 12 (Vilanova) y los administradores constan solo en la constitución de 2005, **no accesible** por la ruta digital del BORME → SECUNDARIA.
2. **CIF B63669964: facilitado/SECUNDARIA, NO verificado** (solo agregadores; BDNS, ybgg-dgi6 y TED dan 0 para ese NIF, lo que no lo confirma).
3. **Centros (hecho, directorio municipal vilanova.cat):** «Veterinaris», Av. del Garraf 12 (consulta veterinaria **y peluquería**), y «Veterinaris Barri de Mar», Rambla de la Pau 93, **ambos con correo y web @veterinarisvilanova.com**. Que ambos sean de la misma SL → hipótesis fuerte (dominio común), no probado.
4. **BORME 2009 (hecho):** modificación del art. 2: «cláusula de prestación de servicios del objeto social **en régimen de intermediación**» → la sociedad se configura como sociedad de intermediación, no como SLP (lectura jurídica = hipótesis).
5. BDNS 0 · ybgg-dgi6 0 (NIF y nombre) · TED 0 · registro de establecimientos de medicamentos veterinarios (Generalitat) 0 para esta sociedad en Vilanova.
6. **Web veterinarisvilanova.com aparcada:** redirige a una página de parking de dominio (IONOS/Sedo); http → 500. Pese a ello, el directorio municipal sigue enlazándola.
7. Tamaño: sin dato oficial (sin Kit Digital). SECUNDARIA: 2 empleados, ventas ~0,5 M€.
8. Encaje: **gestoría integral** (clínica pequeña con dos puntos de atención y peluquería), con **consultoría fiscal** sobre la estructura de intermediación y el IVA por línea de servicio.
9. Ángulos: (a) estructura socios-sociedad (intermediación vs SLP, retribución de socios veterinarios, vinculadas); (b) IVA y facturación por línea (consulta, peluquería, venta de productos) con dos centros; (c) web caída → RGPD/LSSI y comunicación con clientes.
10. Prioridad: **media** (identidad SL–centro a confirmar con el CIF en una factura o en el Registro antes del contacto).

## Capa 1. Identidad, estructura societaria y legal
- **Desambiguación (método y límites):**
  - BORME vivo: solo el acto de 2009 (hoja B 296095, sin domicilio en el texto del acto) → la SL **existe** (hecho), pero el BORME vivo **no** confirma Vilanova.
  - BORME 2005 (constitución, 11/01/2005, anuncio 12522 según agregadores): `https://www.boe.es/borme/dias/2005/01/11/pdfs/BORME-A-2005-6-08.pdf` → 404; el sumario API de 20050111 → 404; la página del día solo ofrece sección segunda → **no verificable**.
  - Web oficial: aparcada → no hay aviso legal con razón social.
  - BDNS: 0 para el NIF SECUNDARIA → no sirve para verificar.
  - Directorio municipal (hecho): los centros usan el nombre comercial «Veterinaris» y el dominio veterinarisvilanova.com, no la razón social.
  - **Conclusión:** sociedad = hecho; vínculo sociedad ↔ centro de Av. del Garraf 12 = **hipótesis fuerte** (nombre + dominio + domicilio SECUNDARIA coincidente). CIF = **no verificado**.
- **Homónimos:** no se ha localizado en BORME vivo, BDNS ni ybgg-dgi6 otra sociedad «Veterinaris Vilanova» (p. ej. en Vilanova del Camí u otras «Vilanova») → hecho negativo limitado. En el directorio municipal hay 7 fichas más con nombres distintos (Can & Cat veterinaris, Centre veterinari Amics, Clínica Veterinària Puig i Pons, Clínica Veterinària Sant Joan, Dos Vet, Mínima invasió de Catalunya, Animal Rescue) → **no mezclar**.
- **Denominación (hecho):** «VETERINARIS VILANOVA SL» (BORME 2009). Sin cambio de denominación en el BORME digital localizado.
- **Domicilio social:** «Avenida del Garraf, 12 bajos izquierda (Vilanova i la Geltrú)» → SECUNDARIA (constitución 2005 vía infonif/iberinform). Coincide con el centro «Veterinaris» del directorio municipal (hecho).
- **Objeto social:** «la prestación, mediante profesionales titulados, de servicios de veterinaria, higiene y alimentación animal» → SECUNDARIA (2005). Hecho (2009): cláusula de prestación en régimen de intermediación.
- **Web / LSSI (hecho):** https://www.veterinarisvilanova.com/ → meta-refresh a `/defaultsite` → página que carga `sedoparking.com/frmpark/…/IONOSParkingES/park.js` (dominio aparcado). http://www.veterinarisvilanova.com/ → HTTP 500; https://veterinarisvilanova.com/ → sin respuesta. Aviso legal/privacidad: inexistentes en vivo. El texto de la home que muestra el buscador («En nuestras clínicas…», correos barridemar@ y geltru@) es **índice antiguo, no vivo**.

## Capa 2. Estructura interna y madurez administrativa
- **Tamaño:** sin Kit Digital ni otra concesión en BDNS para el NIF SECUNDARIA → sin dato oficial. SECUNDARIA: 2 empleados, ventas ~0,5 M€ (Empresia), cuentas depositadas hasta 2024. Con dos puntos de atención y peluquería, plantilla real probablemente >2 (hipótesis).
- **Órgano de administración:** sin cargos en el BORME vivo. SECUNDARIA (2005): administradores solidarios SAIZ SANTIAGO JOSE ANTONIO y LASHERAS RODRIGUEZ OSCAR → no verificado; no se usan para cruces como hecho.
- **Admin/RRHH propio, DPD, auditor:** sin_evidencia. Auditor en BORME: no consta.
- **Varios centros (hecho, vilanova.cat):** 2 fichas con el mismo dominio: Av. del Garraf 12 (tels. 938145781 y 639371014; «Consulta veterinària i perruqueria»; categorías «Perruqueries d'animals» y «Veterinaris») → https://www.vilanova.cat/directori/detall?id=22761 · Rambla de la Pau 93 BX 01 (tel. 938101399; horario mañanas y tardes de 17 a 20.30) → https://www.vilanova.cat/directori/detall?id=43959
- **E-commerce:** no (web aparcada). Import/export: no aplica.
- **Conclusión Solfico:** **gestoría integral** (contabilidad, impuestos, nóminas de veterinarios/auxiliares/peluquería, mercantil de la SL de intermediación) + **consultoría fiscal** puntual sobre socios.

## Capa 3. Registros públicos y señales transaccionales
- **BORME (hecho, PDF oficial):** publicación **29/01/2009**, BORME-A-2009-19-08, anuncio **48175**: «VETERINARIS VILANOVA SL. Modificaciones estatutarias. ART.2.- CLAUSULA DE PRESTACION DE SERVICIOS DEL OBJETO SOCIAL EN REGIMEN DE INTERMEDIACION. Datos registrales. T 37072, F 202, S 8, H B 296095, I/A 2 (13.01.09)» → https://www.boe.es/borme/dias/2009/01/29/pdfs/BORME-A-2009-19-08.pdf
  - Constitución 2005 (capital 3.020 €, 2 administradores solidarios) → SECUNDARIA; PDF 404. Último capital publicado verificable: ninguno.
  - Después de 2009 solo constan depósitos de cuentas (BORME-B, según agregadores) → no son actos de cargos. Sin nombramientos, ceses, unipersonalidad ni auditor en el BORME digital localizado → hecho negativo limitado.
- **BDNS (hecho, API oficial):** nifCif=B63669964 → **totalElements = 0** → https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B63669964 (NIF no verificado: 0 no concluyente).
- **Contratación pública catalana (hecho, ybgg-dgi6):** NIF B63669964 → 0; denominación «%VETERINARIS VILANOVA%» → 0.
- **TED (hecho):** `organisation-name-tenderer~"VETERINARIS VILANOVA"` → 0; `winner-name~…` → 0; `FT~"B63669964"` → 0.
- **Registro oficial aplicable (hecho):** el open data de la Generalitat «Registre d'establiments del sector dels medicaments d'ús veterinari» (u9pk-ixiv) tiene **17 establecimientos en Vilanova** (tiendas de mascotas, supermercados) y **ninguno** de esta sociedad ni de sus centros → https://analisi.transparenciacatalunya.cat/resource/u9pk-ixiv.json?$where=upper(municipi)%20like%20'%25VILANOVA%20I%20LA%20GELTR%25'. No he encontrado en abierto un **registro oficial de centros veterinarios** (el del COVB no se localizó como fuente abierta) → sin_evidencia. El catálogo de analisi.transparenciacatalunya.cat no devuelve un dataset de centros veterinarios.
- **Directorio municipal vilanova.cat (hecho):** búsqueda «veterinaris» → 9 fichas, dos del dominio veterinarisvilanova.com (ver Capa 2) → https://www.vilanova.cat/directori/resultats_cerca?text=veterinaris
- **Empleo:** web aparcada; nada atribuible → sin_evidencia.

## Capa 4. Ecosistema Garraf y rutas cálidas
- **Ubicación:** Av. del Garraf 12 y Rambla de la Pau 93 (casco urbano / Barri de Mar). No en polígonos → no aplica `mismo_poligono`.
- **Canal Blau:** https://canalblau.tv/?s=veterinaris+vilanova → 1 resultado no relacionado («Revivim els Tres Tombs…», 18/01/2024) → 0 menciones atribuibles. **Eix Guia:** slugs veterinaris / veterinaris-vilanova → 404.
- **Gremio/colegio:** pertenencia al COVB por los veterinarios = obligatoria por ley para ejercer (hipótesis jurídica); como sociedad, sin URL → sin_evidencia.
- ADEG / FEGP / Diari de Vilanova: no reconsultados (bloqueados en 3A).
- **Cruces 3B×3B y 3B×3A (hecho, comparación propia de fuentes primarias):**
  - **Domicilio:** Gesman SM (BORME 2025: Rbla. Països Catalans 18, nave 44; web: nau 48, Pol. Ind. Torrent de Sta. Magdalena) comparte complejo y número de vía con **Orcrom** (nave 5) y **Nouclima** (nave 32), naves distintas → `mismo_poligono` verificado (Gesman web + Nouclima aviso legal nombran Torrent de Santa Magdalena); domicilio idéntico: NO. La gemela Gesman Facility Services comparte nave 44 con Gesman SM (BORME 2025). Inergil (c/ Jardí 114, BORME/RII) y Veterinaris (Av. del Garraf 12 / Rambla de la Pau 93, vilanova.cat) no coinciden con nadie, tampoco con Centre Dental (Rambla Principal 44) ni Liana (Camí Ral 4-6, nave 18).
  - **Teléfonos:** Gesman 938168438 (web); Inergil 651160995 (RII); Veterinaris 938145781 / 639371014 / 938101399 (vilanova.cat) frente a Orcrom 935756244 / 938100342 / 682482693 / 633119559, Nouclima 938931972 / 671484924, Centre Dental 938115930 → **ninguna coincidencia**.
  - **Administradores/cargos BORME vivos:** Inergil (GIL ARENAS JORDI; BARBOSA HERNANDEZ ELISABET); Gesman SM (sin cargos en BORME digital; en la gemela GFS: ASENSIO FRAGA GERARDO adm. único, REDONDO FERRER LUIS apoderado); Veterinaris (sin cargos en BORME vivo) frente a RUIZ BELMONTE MARIA JOSE (Orcrom), SOTO BRIONES XIMENA ANDREA / MENDEZ RIVAS JUAN PAULINO (Centre Dental), VIÑES ESTEBANELL MARC / DEL CARMEN TORT ESTER (Liana) → **ninguna coincidencia**.
  - **Razón social:** sin raíces comunes entre las 7 → relación societaria entre ellas: **sin_evidencia**.

## Capa 5. Ángulos para Solfico
1. **Estructura socios-sociedad.** Hecho: BORME 2009 «prestación de servicios … en régimen de intermediación». Ofrecer: revisar si la SL encaja realmente como intermediación (vs. obligación de SLP de la Ley 2/2007), retribución de socios veterinarios (rendimientos de actividad profesional vs. trabajo), operaciones vinculadas socio-sociedad y política de dividendos.
2. **IVA y facturación con dos centros y peluquería.** Hecho: «Consulta veterinària i perruqueria» y dos fichas municipales con el mismo dominio. Ofrecer: tipo de IVA y facturación por línea (servicio veterinario a animales de compañía, peluquería, venta de pienso/accesorios), control de caja y TPV por centro, Verifactu/sistema de facturación, y laboral de auxiliares y peluqueros (convenio aplicable).
3. **Datos y presencia digital.** Hecho: web aparcada (sin aviso legal ni privacidad) mientras el directorio municipal la enlaza; historiales clínicos y datos de propietarios. Ofrecer: RGPD (registro de actividades, encargados), nueva web con aviso legal LSSI y gestión de citas.

## Capa 6. Auditoría de búsquedas a 0 y bloqueos
- BORME 2005 (BORME-A-2005-6-08) → 404; sumario API 20050111 → 404 → no verificable.
- BDNS B63669964 → 0 (NIF no verificado). ybgg-dgi6 NIF y nombre → 0. TED → 0.
- u9pk-ixiv (medicamentos veterinarios, Vilanova) → 0 para esta sociedad. GIA-DIBA (txvw-xc3g) → sin filas de Vilanova.
- veterinarisvilanova.com → aparcado (parking IONOS/Sedo); http 500; sin www sin respuesta.
- Canal Blau → 0 atribuible. Eix Guia → 404.
- Registro de centros veterinarios en abierto → no localizado (sin_evidencia).
- ADEG, Diari de Vilanova, PLACSP, FEGP → **no reconsultado (bloqueado en 3A)**.

## Capa 7. Anomalías y variables emergentes
- **Dominio aparcado** con dos centros activos en el directorio municipal → web perdida o caducada; el ayuntamiento sigue enlazando a un parking.
- **Identidad SL–centro no cerrada** en fuente primaria viva (BORME pre-2009 inaccesible; sin web legal). Antes de contactar, confirmar CIF (factura, ticket o nota simple).
- Sin ningún acto de cargos desde 2005: administradores de la constitución probablemente vigentes o cambios no inscritos (hipótesis) → posible gancho de actualización registral.
- Reseñas públicas mixtas en terceros (no prueba; no usado).

## URLs verificadas en vivo (2026-12-03)
- https://www.boe.es/borme/dias/2009/01/29/pdfs/BORME-A-2009-19-08.pdf · https://www.boe.es/borme/dias/2005/01/11/ (solo sección segunda) 
- https://www.vilanova.cat/directori/resultats_cerca?text=veterinaris · https://www.vilanova.cat/directori/detall?id=22761 · https://www.vilanova.cat/directori/detall?id=43959
- https://www.veterinarisvilanova.com/ → /defaultsite (aparcado)
- https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B63669964
- https://analisi.transparenciacatalunya.cat/resource/ybgg-dgi6.json (NIF y nombre) · https://analisi.transparenciacatalunya.cat/resource/u9pk-ixiv.json (Vilanova)
- https://api.ted.europa.eu/v3/notices/search (POST)
- https://canalblau.tv/?s=veterinaris+vilanova · https://www.eixdiari.cat/serveis/guia/veterinaris-vilanova.html (404)
- SECUNDARIA (no prueba): https://infonif.economia3.com/ficha-empresa/veterinaris-vilanova-sl · https://www.iberinform.es/empresa/2075065/veterinaris-vilanova · https://www.empresia.es/empresa/veterinaris-vilanova/ · https://www.einforma.com/informacion-empresa/veterinaris-vilanova
- Brutos: /workspace/lote3b-raw/ (BORME-A-2009-19-08.*, borme_day_20050111.*, vng_cerca_veterinaris.*, vng_dir_22761.*, vng_dir_43959.*, www.veterinarisvilanova.com_home.html, vet_defaultsite.html, bdns_B63669964.json, cat_nif_B63669964.json, cat_name_VETERINARIS_VILANOVA.json, medvet_vilanova.json, ted_6/7/11.json, cb_veterinaris_vilanova.*)
