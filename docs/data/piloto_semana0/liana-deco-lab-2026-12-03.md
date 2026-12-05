---
schema_version: 1
branch_id: solfico
entity_type: company
network_role: prospect
name: "LIANA DECO LAB S.L."
normalized_name: "LIANA DECO LAB SL"
cif: null
cif_verification_status: discrepant
vertical_key: tech_consultoria_prof
founded_year: 2025
postal_code: "08800"
location_label: "Camí Ral 4-6 Nave 18, Vilanova"
website: "https://www.lianadeco.com"
estimated_size: micro_1_2
data_origin: manual_voluntary
web_status: ok
admin_maturity:
  employee_band: unknown
signals:
  - signal_type: compliance_web_roto
    summary: "LO 15/1999 y RD 1720/2007 derogados; CIF discrepante aviso vs agregador"
    source_url: "https://www.lianadeco.com/aviso-legal/"
    dedupe_key: "LIANA DECO LAB SL|compliance_web_roto|lopd-derogada"
  - signal_type: borme_constitucion
    summary: "Constitución 07/07/2025 capital 3000 EUR"
    source_url: "https://www.boe.es/borme/dias/2025/08/08/pdfs/BORME-A-2025-150-08.pdf"
    dedupe_key: "LIANA DECO LAB SL|borme_constitucion|BORME-A-2025-150-08"
field_sources:
  cif_aviso:
    value: "B22793797"
    url: "https://www.lianadeco.com/aviso-legal/"
    source_kind: aviso_legal
  cif_agregador:
    value: "B22703797"
    url: "https://www.datoscif.es/empresa/liana-deco-lab-sl"
    source_kind: agregador_secundaria
traction:
  zero_public_traction: true
---
# LIANA DECO LAB, S.L. (marca «LianaDECO») — ficha 2026-12-03 (Lote #3A · Solfico, Vilanova i la Geltrú)
<!-- Resumen (máx. 10 líneas) -->
1. Taller de diseño, fabricación artesanal y montaje de mobiliario, revestimientos, rotulación y wall art para hostelería y comercio (beach clubs, restaurantes y chiringuitos). «Lo que diseñamos, lo construimos en nuestro propio taller y lo instalamos nosotros mismos».
2. **Sociedad de nueva creación (hecho, BORME):** constituida con inicio de operaciones el 07/07/2025, publicada en el BORME el 08/08/2025 (anuncio 362005, I/A 1, 01/08/2025). Capital 3.000 €. Dos administradores solidarios. Hoja **B 639709**.
3. CIF **B22793797** según el aviso legal (hecho), **sin confirmación en una segunda fuente primaria** (BDNS 0, contratación 0). SECUNDARIA (datoscif) da **B22703797**: discrepancia de un dígito sin resolver.
4. Domicilio (BORME): «CM RAL, NUMERO 4-6, PUERTA 18». Web: «Camí Ral 4-6, Nave 18». Coherentes (nave/taller).
5. Objeto inscrito (BORME): carpintería en locales de hostelería, comerciales y viviendas, servicios y obras accesorias, diseño e interiorismo (CNAE 4332). Coincide con la actividad real.
6. BDNS 0, TED 0, contratación pública 0, empleo sin_evidencia.
7. **Textos legales obsoletos:** aviso y privacidad citan la LO 15/1999 y el RD 1720/2007 (derogados), sin RGPD/LOPDGDD ni datos registrales. El pie usa denominaciones inexistentes («Liana DECO SL», «©2026 LianaDECO S.L.»).
8. Encaje: **gestoría integral clara**. Sociedad de 2025 con 2 administradores, taller y montajes en todo el territorio nacional, sin estructura administrativa visible.
9. Ángulos: alta integral (contabilidad, IVA de obra e ISP, laboral y PRL de taller y montaje), regularización LSSI/RGPD y pacto de socios / retribución de administradores.
10. Prioridad: alta como captación de cliente nuevo (ticket bajo-medio, ciclo de vida largo).

## Capa 1. Identidad, estructura societaria y legal
- **Razón social y CIF (hecho, aviso legal):** «AVISO LEGAL- LIANA DECO LAB SL… Nombre: LIANA DECO LAB S.L. NIF/CIF: B22793797 Dirección: Camí Ral 4-6, Nave 18. 08800 Vilanova i la Geltrú Correo electrónico: lianadeco@…» → https://www.lianadeco.com/aviso-legal/
- **Verificación cruzada del CIF:**
  - BDNS B22793797 → totalElements 0 (https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B22793797).
  - SECUNDARIA datoscif: «CIF B22703797» (https://www.datoscif.es/empresa/liana-deco-lab-sl). BDNS para B22703797 → 0.
  - Sin una segunda fuente primaria, el CIF válido queda **verificado solo en el aviso legal**. La discrepancia con el agregador está sin resolver (posible errata en uno de los dos: sin_evidencia).
- **Denominación registral (hecho, BORME):** «LIANA DECO LAB S.L.», constitución publicada el 08/08/2025. No hay actos posteriores en el BORME (búsqueda web sobre BORME y agregadores: 1 solo acto) → sin cambio de denominación.
- **Denominaciones inconsistentes en la web (hecho):** pie de página «Liana DECO SL» y «©2026 LianaDECO S.L.»; aviso «LIANA DECO LAB SL es marca registrada» → https://www.lianadeco.com/. Registro de marca en la OEPM: no consultado → sin_evidencia.
- **Datos registrales LSSI art. 10:** el aviso **no incluye** Registro Mercantil, tomo ni hoja → discrepancia. Por BORME: S 8, H B 639709.
- **Domicilio (hecho):** BORME «CM RAL, NUMERO 4-6, PUERTA 18 (VILANOVA I LA GELTRU)». Web «Camí Ral 4-6, Nave 18». La web y el BORME coinciden en la dirección (la «puerta 18» del BORME es la «nave 18» de la web). Centros adicionales: sin_evidencia.
- **Actividad real vs objeto (hecho):**
  - Objeto (BORME): «INSTALACION DE CARPINTERIA TANTO EN LOCALES DE HOSTELERIA Y COMERCIALES, COMO EN VIVIENDAS. PRESTACIONES DE SERVICIOS Y OBRAS ACCESORIAS. SERVICIO DE DISEÑO E INTERIORISMO. CODIGO CNAE 4332».
  - Web: «Diseño, fabricación y montaje de elementos decorativos para espacios comerciales… creamos espacios exclusivos… lo construimos en nuestro propio taller y lo instalamos nosotros mismos» (https://www.lianadeco.com/). Catálogo: mesas, barras de bar, cartelería con corte láser, logotipos corpóreos en madera y metal, revestimientos, wall art (https://www.lianadeco.com/catalogo-de-productos/).
  - **Coherente**. La web añade **fabricación** (taller propio), que el objeto cubre parcialmente como «obras accesorias».

## Capa 2. Estructura interna y madurez administrativa
- **Tamaño:** sin Kit Digital (BDNS 0). La web no muestra equipo ni cargos. LinkedIn de una administradora visible en el buscador (autodeclarado, no consultado) → plantilla sin_evidencia. Capital mínimo (3.000 €) y 2 administradores solidarios → microempresa (inferencia).
- **Administración interna:** existe el buzón «administracion@lianadeco.com» (privacidad: https://www.lianadeco.com/politica-de-privacidad/), pero no hay rol contable visible → sin_evidencia. DPD: no. Auditor: no (BORME).
- **Proveedores web (hecho):** alojamiento «SERED», newsletter «MailChimp» (https://www.lianadeco.com/aviso-legal/), diseño «La Web Creativa» (pie). Los ficheros subidos en `/wp-content/uploads/2026/01/` indican una web publicada hacia enero de 2026 (inferencia por la ruta).
- **E-commerce:** no («Catálogo de fabricación propia… piezas únicas bajo pedido») → hecho.
- **Ámbito geográfico (hecho):** «¿Hacéis proyectos fuera de nuestra ciudad? Sí, nos desplazamos para dar servicio a proyectos a nivel nacional» → https://www.lianadeco.com/faqs/. Import/export: sin_evidencia.
- **Clientes (hecho, portfolio):** 9 proyectos con página propia (Marae by Tibu-Ron, CheChe Restaurant, Solraig Restaurant, Grupo Chalito, Iguana Chiringuito, Chalo Resto&Bar, Amatxu Restaurant, Péndulo Beach Club, Tibu-Ron Beach Club) y una lista de «Otros proyectos» (p. ej. Construcat, Gau Catering, Wake Park) → https://www.lianadeco.com/proyectos-realizados/ (recuento propio de las páginas enlazadas). Las fechas de los proyectos no constan; parte pueden ser anteriores a la SL (2025) → hipótesis de actividad previa como autónomos u otra entidad: sin_evidencia.
- **Conclusión Solfico:** **gestoría integral** (alta contable y fiscal completa, laboral, mercantil anual: cuentas, libro de actas y libro de socios). No hay señales de estructura administrativa propia.

## Capa 3. Registros públicos y señales transaccionales
- **BORME (hecho, PDF oficial):** publicación 08/08/2025, BORME-A-2025-150-08, anuncio **362005**: «LIANA DECO LAB S.L. Constitución. Comienzo de operaciones: 7.07.25. Objeto social: INSTALACION DE CARPINTERIA… CODIGO CNAE 4332. Domicilio: CM RAL, NUMERO 4-6, PUERTA 18 (VILANOVA I LA GELTRU). Capital: 3.000,00 Euros. Nombramientos. ADM.SOLIDAR.: VIÑES ESTEBANELL MARC; DEL CARMEN TORT ESTER. Datos registrales. S 8, H B 639709, I/A 1 (1.08.25)» → https://www.boe.es/borme/dias/2025/08/08/pdfs/BORME-A-2025-150-08.pdf
  - Último capital publicado: 3.000 €. Unipersonalidad: no declarada (constitución sin socio único publicado) → socios y %: sin_evidencia.
  - Otras sociedades de los mismos administradores: búsqueda web en el BORME → un PDF de Tarragona (BORME-A-2021-64-43) que solo contenía coincidencias parciales de apellido con otras personas (ruido) → sin_evidencia.
- **BDNS (hecho):** B22793797 → **0**; B22703797 → **0**.
- **TED (hecho):** `FT~"LIANA DECO"` → 0; `FT~"B22793797"` → 0.
- **Contratación catalana (hecho):** ybgg-dgi6 por denominación y por los dos NIF → 0.
- **Empleo:** la web no tiene sección de empleo. Sin ofertas atribuibles en la búsqueda → sin_evidencia.

## Capa 4. Ecosistema Garraf y rutas cálidas
- **Polígono:** Camí Ral 4-6 (nave 18). El polígono concreto no lo nombra ninguna URL primaria → sin_evidencia. No consta en Santa Magdalena ni en Masia d'en Notari.
- **ADEG:** `bloqueado`. FEGP: directorio privado → sin_evidencia.
- **Gremios** (carpintería, madera, rotulación): sin_evidencia.
- **Prensa:**
  - Canal Blau https://www.canalblau.cat/?s=liana+deco → «No hi ha resultats».
  - Eix Diari: buscador JS, no verificable.
  - Diari de Vilanova: 401 `bloqueado`.
- **Red de clientes hosteleros** (beach clubs y restaurantes de costa): posible ruta indirecta vía clientes hosteleros comunes de Solfico (hipótesis).
- **Cruces entre las 4 del 3A (hecho, comparación propia de fuentes primarias):**
  - **Domicilio:** Orcrom (BORME 2019: «RB DELS PAISOS CATALANS NUM.18 NAVE 5»; web: Rda. Europa 74, nave 5) y Nouclima (BORME 2021: «AV RD.EUROPA 74, ESQ. AV. PAISOS CATALANS 18, NV.32») están en el **mismo complejo industrial** de Santa Magdalena, en **naves distintas (5 y 32)** → `mismo_poligono` verificado; domicilio idéntico: NO. Centre Dental (Rambla Principal 44, registro sanitario) y Liana (Camí Ral 4-6, nave 18, BORME) no coinciden con nadie.
  - **Teléfonos:** Orcrom 935756244 / 938100342 / 682482693 / 633119559; Nouclima 938931972 / 671484924; Centre Dental 938115930; Liana sin teléfono publicado → ninguna coincidencia.
  - **Administradores y cargos BORME:** Orcrom (apoderada solidaria RUIZ BELMONTE MARIA JOSE), Nouclima (sin cargos en el BORME digital), Centre Dental (MENDEZ RIVAS JUAN PAULINO revocado; socia única SOTO BRIONES XIMENA ANDREA), Liana (VIÑES ESTEBANELL MARC; DEL CARMEN TORT ESTER) → ninguna coincidencia.
  - **Razón social:** sin raíces comunes → relación societaria entre las 4: sin_evidencia.
  - **3B (Gesman, Inergil, Veterinaris Vilanova):** ninguna mención incidental en las URLs del 3A consultadas.

## Capa 5. Ángulos para Solfico
1. **Alta integral de sociedad nueva + IVA de obra.** Hecho: constituida en jul-2025, capital de 3.000 €, objeto de instalación de carpintería y obras accesorias (CNAE 4332), montaje en locales. Ofrecer: contabilidad y fiscalidad completas, **inversión del sujeto pasivo** cuando trabaje como subcontratista en obras de renovación (art. 84.Uno.2º.f LIVA), IVA en fabricación + instalación, y primer cierre y depósito de cuentas 2025.
2. **Laboral y PRL de taller y montaje.** Hecho: «taller propio… fabricación artesanal», «nos encargamos del montaje final», desplazamientos «a nivel nacional». Ofrecer: altas, convenio (madera/carpintería o construcción según la actividad principal), dietas y desplazamientos, PRL de taller (maquinaria, láser) y, si subcontratan obra, REA/TPC.
3. **Regularización LSSI/RGPD y mercantil de socios.** Hecho: aviso y privacidad basados en la LO 15/1999 y el RD 1720/2007 (derogados), sin datos registrales, con denominaciones inexistentes en el pie, y dos administradores solidarios. Ofrecer: textos legales RGPD/LOPDGDD, revisión de la marca «registrada», **pacto de socios** y régimen de retribución de los administradores (estatutos y art. 217 LSC).

## Capa 6. Auditoría de búsquedas a 0 y bloqueos
- BDNS B22793797 → 0; B22703797 → 0.
- TED `FT~"LIANA DECO"`, `FT~"B22793797"` → 0.
- Contratación catalana → 0 (nombre y ambos NIF).
- BORME: 1 único acto (constitución). Búsqueda de sociedades de los administradores → 0 relevante.
- ADEG → `bloqueado`. FEGP → privado. Canal Blau → 0. Diari de Vilanova → 401 `bloqueado`. Eix Diari → buscador JS.
- Empleo → 0 atribuible.

## Capa 7. Anomalías y variables emergentes
- **Discrepancia de CIF** entre el aviso (B22793797) y el agregador (B22703797). Ninguno aparece en BDNS ni en contratación. Confirmar con factura o nota simple antes de cualquier trámite.
- **Normativa derogada** (LO 15/1999 y RD 1720/2007) en una web de 2026 y **denominación social incorrecta** en el pie («Liana DECO SL»): gancho legal inmediato.
- **Portfolio presumiblemente anterior a la SL:** muchos proyectos para una sociedad de 2025. Posible actividad previa de los socios como autónomos o en otra estructura (sin_evidencia). Si es así, revisar la **aportación de rama de actividad** o el traspaso de activos (taller, maquinaria) a la SL.
- Prioridad: **alta** como captación (empresa recién constituida, sin asesor visible, en su primer cierre contable).

## URLs verificadas en vivo (2026-12-03)
- https://www.lianadeco.com/ · https://www.lianadeco.com/aviso-legal/ · https://www.lianadeco.com/politica-de-privacidad/ · https://www.lianadeco.com/contacto/ · https://www.lianadeco.com/del-taller-a-tu-local/ · https://www.lianadeco.com/clientes/ · https://www.lianadeco.com/faqs/ · https://www.lianadeco.com/catalogo-de-productos/ · https://www.lianadeco.com/proyectos-realizados/
- https://www.boe.es/borme/dias/2025/08/08/pdfs/BORME-A-2025-150-08.pdf
- https://www.boe.es/borme/dias/2021/04/07/pdfs/BORME-A-2021-64-43.pdf (descartado: ruido)
- https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B22793797 · …nifCif=B22703797
- https://api.ted.europa.eu/v3/notices/search (POST) · https://analisi.transparenciacatalunya.cat/resource/ybgg-dgi6.json
- https://www.canalblau.cat/?s=liana+deco
- SECUNDARIA (no prueba): https://www.datoscif.es/empresa/liana-deco-lab-sl · https://bormeapi.com/es/empresa/liana-deco-lab-s-l
- Brutos: /workspace/lote3a-raw/ (liana*.html/.txt, lianadeco_home.*, BORME-A-2025-150-08.*, bdns_B22793797.json, bdns_B22703797.json, ted_4.json, ted_8.json, catnif_B22793797.json, catnif_B22703797.json)
