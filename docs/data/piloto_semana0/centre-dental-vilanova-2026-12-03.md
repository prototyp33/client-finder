---
schema_version: 1
branch_id: solfico
entity_type: company
network_role: prospect
name: "CENTRE DENTAL VILANOVA S.L."
normalized_name: "CENTRE DENTAL VILANOVA SL"
cif: "B63001556"
cif_verification_status: provided_unverified
vertical_key: salud_clinicas_bienestar
founded_year: 2002
postal_code: "08800"
location_label: "Rambla Principal 44, Vilanova"
website: "https://centredentalvilanova.com"
contact_phone: "938115930"
data_origin: manual_voluntary
web_status: down
admin_maturity:
  employee_band: unknown
signals:
  - signal_type: compliance_web_roto
    summary: "Web bloqueada (timeout/500); aviso indexado con plantilla Tomo xxxxx"
    source_url: "https://centredentalvilanova.com"
    dedupe_key: "B63001556|compliance_web_roto|web-down"
traction:
  zero_public_traction: true
flags:
  activity_confirmed: true
  has_primary_registry: true
relationships:
  - target_normalized_name: "VIU COMERC"
    relationship_type: miembro_asociacion
    layer: 4
    public_source: "https://canalblau.tv/2023/07/04/el-mig-mig-04-07-2023/"
ecosystem_nodes:
  - "VIU COMERC"
---
# CENTRE DENTAL VILANOVA, S.L. — ficha 2026-12-03 (Lote #3A · Solfico, Vilanova i la Geltrú)
<!-- Resumen (máx. 10 líneas) -->
1. Clínica dental (odontología e implantes) en Vilanova i la Geltrú. **Web `bloqueado` hoy** (https timeout ×2, http 500). No se ha podido leer en vivo ningún texto legal propio.
2. CIF B63001556: **facilitado, NO verificado en fuente primaria en vivo**. BDNS 0 y el registro sanitario no publica el CIF. Solo coincide el snippet indexado del aviso legal (no vivo).
3. **Registro oficial de clínicas dentales autorizadas (Generalitat, hecho):** centro E08691213 «Centre Dental Vilanova, SL», titular la misma sociedad, Rambla Principal 44, 1r, tel. 938115930. Es **un único centro autorizado** a ese titular.
4. BORME (hecho, H B 257511): 2012, revocación de un administrador solidario; 2012, **declaración de unipersonalidad** con socia única; 2015, modificación del art. 19 (sistema retributivo del órgano de administración). Administrador vigente: sin_evidencia.
5. BDNS: 0. TED: 0. Contratación pública catalana: 0. Empleo: sin_evidencia.
6. **Ruta cálida (hecho):** Canal Blau («El Mig-mig», 04/07/2023) la presenta como asociada de **Viu Comerç** (asociación de comerciantes de Vilanova).
7. Anomalías indexadas (no vivas): aviso legal con «Tomo xxxxx; Folio xxxx; Sección XXXX; Hoja XXXXX» (plantilla sin rellenar), correo de contacto en un dominio de terceros (@cdv.globalcowork.es) y anuncio de una «nueva clínica» en Av. Francesc Macià 20, que **no figura** en el registro sanitario.
8. Encaje: **gestoría integral** probable (SL unipersonal de un solo centro, sin señales de administración propia). Tamaño: sin_evidencia.
9. Ángulos: IVA sanitario (exención y prorrata), retribución socio-administrador y obligaciones de la SL unipersonal / posible SLP, y LSSI/RGPD sanitario.
10. Prioridad: media-alta. Verificar antes el traslado y el CIF (pedir nota simple o leer la web cuando vuelva).

## Capa 1. Identidad, estructura societaria y legal
- **Razón social (hecho, BORME):** «CENTRE DENTAL VILANOVA SL», T 34999, S 8, **H B 257511** (PDFs 2012 y 2015, Capa 3). Sin cambio de denominación en el BORME digital 2009-2026 (hecho negativo limitado).
- **CIF B63001556:** facilitado por el usuario. **No verificado en vivo**:
  - https://centredentalvilanova.com → timeout (https) ×2 (raíz y www) y http → HTTP 500 → `bloqueado`.
  - BDNS por NIF → totalElements 0 (https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B63001556).
  - El registro sanitario y el directorio municipal no publican el CIF.
  - Índice de buscador (NO vivo): el snippet de https://centredentalvilanova.com/aviso-legal/ dice «propiedad de Centre Dental Vilanova s.l. con domicilio social en Rambla principal 44, 1º, 1ª… y C.I.F nº B63001556». Coincide con el facilitado, pero no cuenta como verificación.
  - SECUNDARIA: einforma también da B63001556 (https://www.einforma.com/informacion-empresa/centre-dental-vilanova).
- **Datos registrales LSSI art. 10:** índice (NO vivo) del aviso: «Somos una sociedad inscrita en el Registro Mercantil de BARCELONA; Tomo xxxxx; Folio xxxx; Sección XXXX; Hoja XXXXX». Plantilla sin rellenar (anomalía a confirmar en vivo). Los datos reales, por BORME: T 34999, S 8, H B 257511.
- **Centro sanitario autorizado (hecho, open data oficial Generalitat, dataset 67jd-4x4g «Clíniques dentals autoritzades a Catalunya»):** «centre_codi E08691213 · centre_nom Centre Dental Vilanova, SL · titular_nom Centre Dental Vilanova, SL · telefon 938115930 · RAMBLA PRINCIPAL 44, pis 1 · VILANOVA I LA GELTRÚ» → https://analisi.transparenciacatalunya.cat/resource/67jd-4x4g.json?$where=upper(titular_nom)%20like%20'%25CENTRE%20DENTAL%20VILANOVA%25'
  - Es el único centro con ese titular en Cataluña. El otro resultado, «CLÍNICA DENTAL VILANOVA ROTLLAN» (Manresa, titular ACTIVIDADES ODONTOLOGICAS Y BUCODENTALES, S.L.P.), es un homónimo sin relación.
  - Dataset de responsables (y55u-agr8) para E08691213 → 0 filas.
- **Directorio municipal (hecho):** «Centre Dental Vilanova · rambla Principal, 44-46 01 01 · 938115930 · info@centredentalvilanova.com · www.centredentalvilanova.com» → https://www.vilanova.cat/directori/detall?id=21481
- **Domicilio social:** no publicado en el BORME digital (sin acto de traslado 2009-2026). Índice del aviso: Rambla Principal 44, 1º 1ª. Coincide con el centro sanitario.
- **¿Nueva clínica?** Índice de buscador (NO vivo) de https://centredentalvilanova.com/quienes-somos/ («Nuestro equipo y la nueva clínica dental»): la síntesis del buscador habla de una nueva dirección en Av. Francesc Macià 20. **No verificado.** El registro de clínicas autorizadas no tiene ningún centro de este titular en Francesc Macià: los de esa avenida en Vilanova son de otros titulares (Albiol Salut SLP en el 88, Vital Dent/Samoa Dental en el 10, Vilaservident en el 2, etc.) → hecho negativo en el dataset. Traslado: sin_evidencia.
- **Fundación:** constitución 24/10/2002 → SECUNDARIA (einforma; BORME 2002 no accesible por ruta digital) → sin URL primaria.
- **Actividad (hecho, registro sanitario):** clínica dental autorizada. Objeto social inscrito: SECUNDARIA («LA PRESTACION DE SERVICIOS DE ODONTOLOGIA», einforma), no verificado.

## Capa 2. Estructura interna y madurez administrativa
- **Tamaño:** sin Kit Digital (BDNS 0) → sin proxy oficial. Equipo web no legible en vivo → sin_evidencia. El índice de /quienes-somos/ lista varios profesionales (ortodoncia, higiene, odontología). No se copian nombres y no se cuenta como hecho.
- **Centros:** **1 centro autorizado** (hecho, registro sanitario).
- **Contable/RRHH propio, DPD, auditor:** sin_evidencia (web bloqueada; BORME sin auditor).
  - Índice del aviso: atención de consultas por teléfono y correo en un **dominio de terceros** («info@cdv.globalcowork.es»). Hipótesis: web o gestión de comunicaciones externalizada a un proveedor («globalcowork»).
- **E-commerce / import-export:** sin_evidencia (no aplicable a priori).
- **Sociedad unipersonal (hecho, BORME 2012).**
- **Conclusión Solfico:** **gestoría integral** (contabilidad, fiscal, laboral de auxiliares e higienistas, y obligaciones mercantiles de la SL unipersonal). Es un perfil típico de clínica de un centro sin estructura administrativa visible. Más **consultoría especializada** en IVA sanitario y retribución del socio.

## Capa 3. Registros públicos y señales transaccionales
- **BORME (hecho, PDF oficial):**
  - Publicación 11/05/2012, BORME-A-2012-89-08, anuncio **202256**: «CENTRE DENTAL VILANOVA SL. Revocaciones. ADM.SOLIDAR.: MENDEZ RIVAS JUAN PAULINO. Datos registrales. T 34999, F 30, S 8, H B 257511, I/A 4 (30.04.12)» → https://www.boe.es/borme/dias/2012/05/11/pdfs/BORME-A-2012-89-08.pdf
  - Publicación 07/06/2012, BORME-A-2012-107-08, anuncio **240037**: «Otros conceptos: DECLARACION DE UNIPERSONALIDAD, SOCIO UNICO: XIMENA ANDREA SOTO BRIONES. T 34999, F 30, S 8, H B 257511, I/A 5 (24.05.12)» → https://www.boe.es/borme/dias/2012/06/07/pdfs/BORME-A-2012-107-08.pdf
  - Publicación 22/12/2015, BORME-A-2015-243-08, anuncio **516952**: «Modificaciones estatutarias. MODIFICACION DEL ARTICULO 19 DE LOS ESTATUTOS SOCIALES. SISTEMA RETRIBUTIVO DEL ORGANO DE ADMINISTRACION SOCIAL. T 34999, F 31, S 8, H B 257511, I/A 6 (14.12.15)» → https://www.boe.es/borme/dias/2015/12/22/pdfs/BORME-A-2015-243-08.pdf
  - **Administrador vigente:** no publicado en el BORME digital. Hubo administradores solidarios (se revoca uno en 2012), pero no consta quién quedó → sin_evidencia.
    - SECUNDARIA (einforma) lo presenta como «Administrador Único… nombramiento 24/05/2007» y la persona es la misma que el BORME de 2012 revoca como adm. solidario. **Contradicción con la fuente primaria** → no usar.
  - Actos 2002-2008 (constitución, nombramientos de 2007, «otros conceptos» de 2008): PDFs no accesibles por ruta digital → sin_evidencia.
  - Capital: no publicado en el periodo digital → sin_evidencia (SECUNDARIA: 3.100 €).
  - Sociedades hermanas con el mismo administrador: sin_evidencia en fuente primaria (SECUNDARIA datocapital atribuye «12 companies» a la persona revocada en 2012; no verificado e irrelevante si ya no es administrador).
- **BDNS (hecho):** B63001556 → **totalElements 0**.
- **TED (hecho):** `FT~"CENTRE DENTAL VILANOVA"` → 0; `FT~"B63001556"` → 0.
- **Contratación catalana (hecho):** dataset ybgg-dgi6 por NIF B63001556 → 0 y por denominación → 0.
- **Empleo:** web `bloqueado`. La búsqueda web solo devolvió un agregador de empleo (joblum, no fuente) → sin_evidencia.

## Capa 4. Ecosistema Garraf y rutas cálidas
- **Viu Comerç (hecho):** «Aquesta setmana a 'El Mig-Mig' som a la Plaça de la Vila de Vilanova i la Geltrú per conversar amb els comerciants de l'Associació Viu Comerç! Cada dia entrevistem dos associats… Avui parlem amb La Guarida del Otaku i amb el Centre Dental Vilanova» → https://canalblau.tv/2023/07/04/el-mig-mig-04-07-2023/ (Canal Blau, 04/07/2023). **Asociada de Viu Comerç** (dato de 2023): ruta cálida vía asociación de comerciantes.
- **Canal Blau, otras menciones:** la búsqueda https://www.canalblau.cat/?s=centre+dental+vilanova devuelve también una noticia sobre el **cierre de otra clínica** (Oral Studio, 24/03/2026: https://canalblau.tv/2026/03/24/desenes-de-clients-penjats-pel-tancament-sobtat-de-la-clinica-dental-oral-studio-de-vilanova/). No es esta empresa: contexto de mercado local.
- **Directorio municipal (hecho):** https://www.vilanova.cat/directori/detall?id=21481
- **ADEG:** `bloqueado` · FEGP: directorio privado → sin_evidencia.
- **Gremio sanitario (COEC):** colegiación de profesionales no consultable por sociedad → sin_evidencia.
- **Eix Diari:** buscador JS, no verificable. **Diari de Vilanova:** 401 `bloqueado`.
- **Polígono:** no aplica (casco urbano, Rambla Principal).
- **Competencia (hecho, registro sanitario):** 40 clínicas dentales autorizadas en Vilanova i la Geltrú (https://analisi.transparenciacatalunya.cat/resource/67jd-4x4g.json?municipi_nom=VILANOVA%20I%20LA%20GELTR%C3%9A). Mercado saturado.
- **Cruces entre las 4 del 3A (hecho, comparación propia de fuentes primarias):**
  - **Domicilio:** Orcrom (BORME 2019: «RB DELS PAISOS CATALANS NUM.18 NAVE 5»; web: Rda. Europa 74, nave 5) y Nouclima (BORME 2021: «AV RD.EUROPA 74, ESQ. AV. PAISOS CATALANS 18, NV.32») están en el **mismo complejo industrial** de Santa Magdalena, en **naves distintas (5 y 32)** → `mismo_poligono` verificado; domicilio idéntico: NO. Centre Dental (Rambla Principal 44, registro sanitario) y Liana (Camí Ral 4-6, nave 18, BORME) no coinciden con nadie.
  - **Teléfonos:** Orcrom 935756244 / 938100342 / 682482693 / 633119559; Nouclima 938931972 / 671484924; Centre Dental 938115930; Liana sin teléfono publicado → ninguna coincidencia.
  - **Administradores y cargos BORME:** Orcrom (apoderada solidaria RUIZ BELMONTE MARIA JOSE), Nouclima (sin cargos en el BORME digital), Centre Dental (MENDEZ RIVAS JUAN PAULINO revocado; socia única SOTO BRIONES XIMENA ANDREA), Liana (VIÑES ESTEBANELL MARC; DEL CARMEN TORT ESTER) → ninguna coincidencia.
  - **Razón social:** sin raíces comunes → relación societaria entre las 4: sin_evidencia.
  - **3B (Gesman, Inergil, Veterinaris Vilanova):** ninguna mención incidental en las URLs del 3A consultadas.

## Capa 5. Ángulos para Solfico
1. **IVA sanitario y prorrata.** Hecho: clínica dental autorizada (registro sanitario). La asistencia odontológica está exenta (art. 20.Uno.3º LIVA). Si vende productos o servicios no terapéuticos (estética, blanqueamiento, higiene sin finalidad sanitaria; catálogo **sin_evidencia** por bloqueo), aplica **prorrata** o sectores diferenciados. Ofrecer: revisión de exención, prorrata y modelo 347, y del IRPF de profesionales colaboradores (facturación de odontólogos autónomos y retenciones).
2. **Mercantil: SL unipersonal y retribución del administrador.** Hecho: unipersonalidad (BORME 07/06/2012) y modificación del art. 19 sobre retribución del órgano (BORME 22/12/2015). Ofrecer: libro-registro de contratos con el socio único (art. 16 LSC), encaje fiscal de la retribución socio-administrador (operación vinculada, art. 18 LIS) y **revisión SL vs SLP** (Ley 2/2007) si la sociedad ejerce directamente la odontología. Hipótesis a validar con el objeto social real.
3. **LSSI/RGPD sanitario.** Índice (no vivo): aviso legal con datos registrales en blanco («Tomo xxxxx…») y correo en un dominio de terceros. Hecho: categoría especial de datos (salud) por ser clínica autorizada. Ofrecer: regularizar el aviso, el registro de actividades, contratos de encargado (proveedor «globalcowork») y la valoración del DPD (art. 34 LOPDGDD, centros sanitarios). Confirmar en vivo antes de usarlo como gancho.

## Capa 6. Auditoría de búsquedas a 0 y bloqueos
- https://centredentalvilanova.com y https://www.centredentalvilanova.com → timeout; http://centredentalvilanova.com → HTTP 500 → `bloqueado` (no reintentado).
- BDNS B63001556 → 0. TED → 0 (nombre y CIF). Contratación catalana → 0.
- Dataset de responsables de clínicas (y55u-agr8) → 0 filas para E08691213.
- BORME pre-2009 (2002, 2007, 2008) → sumario API 404; sondeo de PDFs sin éxito.
- ADEG → `bloqueado`. FEGP → privado. Diari de Vilanova → 401 `bloqueado`. Eix Diari → buscador JS.
- Empleo → 0 atribuible.

## Capa 7. Anomalías y variables emergentes
- **Web caída hoy** (timeout/500). Riesgo reputacional y de captación. Gancho comercial suave.
- **Plantilla legal sin rellenar** («Tomo xxxxx; Folio xxxx…») en el índice del aviso: pendiente de verificación en vivo.
- **Correo de contacto en un dominio ajeno** (@cdv.globalcowork.es, índice): dependencia de un tercero en canales y datos de salud.
- **Posible traslado** a una «nueva clínica» (índice: Av. Francesc Macià 20) sin reflejo en el registro de clínicas autorizadas. Si se ha trasladado, debería tener autorización sanitaria del nuevo local (hipótesis). También posible cambio de domicilio social pendiente en el Registro Mercantil.
- **Contradicción SECUNDARIA / BORME** sobre el administrador: necesita nota simple.
- Prioridad: **media-alta** (1 centro, unipersonal, gestoría integral clara), condicionada a verificar CIF, traslado y tamaño.

## URLs verificadas en vivo (2026-12-03)
- https://www.boe.es/borme/dias/2012/05/11/pdfs/BORME-A-2012-89-08.pdf · https://www.boe.es/borme/dias/2012/06/07/pdfs/BORME-A-2012-107-08.pdf · https://www.boe.es/borme/dias/2015/12/22/pdfs/BORME-A-2015-243-08.pdf
- https://analisi.transparenciacatalunya.cat/resource/67jd-4x4g.json (consulta titular y municipio) · https://analisi.transparenciacatalunya.cat/resource/y55u-agr8.json?centre_codi=E08691213 (0 filas)
- https://www.vilanova.cat/directori/detall?id=21481
- https://canalblau.tv/2023/07/04/el-mig-mig-04-07-2023/ · https://www.canalblau.cat/?s=centre+dental+vilanova
- https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B63001556 (0)
- https://api.ted.europa.eu/v3/notices/search (POST, 0) · https://analisi.transparenciacatalunya.cat/resource/ybgg-dgi6.json (0)
- NO vivo (índice de buscador, `bloqueado` en origen): https://centredentalvilanova.com/aviso-legal/ · https://centredentalvilanova.com/quienes-somos/
- SECUNDARIA (no prueba): https://www.einforma.com/informacion-empresa/centre-dental-vilanova · https://en.datocapital.es/companies/CENTRE-DENTAL-VILANOVA-SL.html
- Brutos: /workspace/lote3a-raw/ (BORME-A-2012-89-08.*, BORME-A-2012-107-08.*, BORME-A-2015-243-08.*, dent_titular.json, dent_vng.json, dent_resp.json, vng_dir_dental.*, canalblau_migmig.html, press_canalblau_cat__s__centre_dental_vilanova.html, bdns_B63001556.json, catnif_B63001556.json)
