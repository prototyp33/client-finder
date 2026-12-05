---
schema_version: 1
branch_id: "5sentits"
entity_type: company
network_role: prospect
name: "BIOCABLAN S.L."
normalized_name: "BIOCABLAN SL"
cif: "B62756945"
cif_verification_status: verified
vertical_key: salud_clinicas_bienestar
founded_year: 2002
postal_code: "08750"
location_label: "Av. Barcelona 211 Nave 5, Molins de Rei"
website: "https://biocablan.com"
estimated_size: medium_10_40
data_origin: manual_voluntary
web_status: ok
admin_maturity:
  has_auditor: true
  employee_band: "10_49"
  employee_band_source: "BOE-B-2022-6065 (https://www.boe.es/buscar/doc.php?id=BOE-B-2022-6065)"
signals:
  - signal_type: bdns_subvencion
    summary: "Kit Digital Seg I 8000 EUR (612093)"
    source_url: "https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&nifCif=B62756945"
    dedupe_key: "B62756945|bdns_subvencion|612093"
  - signal_type: contrato_publico
    summary: "TED: adjudicataria recurrente sector sanitario (p.ej. 257011-2026)"
    source_url: "https://api.ted.europa.eu/v3/notices/search"
    dedupe_key: "B62756945|contrato_publico|ted-biocablan"
  - signal_type: compliance_web_roto
    summary: "Aviso legal cita Registro Mercantil de Molins de Rei (inexistente)"
    source_url: "https://biocablan.com/aviso-legal/"
    dedupe_key: "B62756945|compliance_web_roto|aviso-legal"
traction:
  open_procedure_contracts: 2
---
# BIOCABLAN, S.L. — ficha 2026-12-03
<!-- Resumen (máx. 10 líneas) -->
1. Distribuidor de productos sanitarios para cirugía plástica (implantes POLYTECH, cánulas Strim, NovoSorb BTM), coloproctología (gama THD), microcirugía (Keisei) e imagen por fluorescencia. ISO 13485:2016.
2. CIF B62756945 VERIFICADO en el aviso legal y en la política de privacidad (coincide con el facilitado). Sede: Av. Barcelona 211, nave 5, Molins de Rei, más una oficina en Madrid (C/ Abad Juan Catalán 26).
3. Discrepancia legal: el aviso legal cita un "Registro Mercantil de Molins de Rei" (inexistente; el BORME lo sitúa en Barcelona, H B 243927) y la "inscripción 3" frente a la I/A 13 actual. La página "Conócenos" está en lorem ipsum.
4. Cliente del sector público: 46 anuncios TED con su nombre (2016-2026). Desde 2025, 15 avisos en los que figura como licitador; en 11 de esos 15 aparece también en winner-name. Confirmado como único licitador y adjudicatario en 257011-2026 (SAS Almería, valor estimado del lote 343.436,37 €) y 772864-2025 (Mutual Midat Cyclops, valor estimado 57.717 €). No es correcto decir que las 15 sean adjudicaciones suyas.
5. BDNS: Kit Digital Segmento I, 8.000 € (2025-03-17, empresa de 10 a 49 empleados) y Kit Consulting, 12.000 € (2024-12-16).
6. BORME: auditor FER AUDITORS SL (nov-2024) y nueva apoderada solidaria (mar-2026).
7. Logística propia en 4 CCAA (Madrid, Valencia, Barcelona, Andalucía) más MRW.
8. Sin asociaciones locales ni vínculos con anclas.
9. Ángulo: circulante y cobro a la sanidad pública, laboral multi-CCAA con red comercial y corrección de los textos legales.

## Capa 1. Identidad, estructura societaria y legal
- **Razón social:** Biocablan, S.L. — https://biocablan.com/aviso-legal/
- **CIF:** B62756945, **VERIFICADO** (coincide con el facilitado):
  - Aviso legal: "Biocablan, S.L., domiciliada en Molins de Rei, Av. Barcelona, 211 – nave 5 – CP 08750, con C.I.F B62756945" → https://biocablan.com/aviso-legal/
  - Política de privacidad: "Biocablan, S.L. con CIF B62756945 y domicilio en Av. Barcelona, 211 – nave 5" → https://biocablan.com/privacy-policy/
  - BDNS (API oficial): "B62756945 BIOCABLAN S.L." → https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B62756945
  - Condiciones de compra: no existen (no hay tienda online pública). La privacidad menciona un "Area Privada" de clientes.
- **Datos registrales (web):** "inscrita en el Registro Mercantil de Molins de Rei, tomo 34176, folio 126, Sección 8, hoja B 243927, inscripción 3" (aviso legal).
  - **Discrepancia (hecho):** el BORME publica los actos de BIOCABLAN SL en la sección de Barcelona (S 8, H B 243927, I/A 13 a 9.03.26): https://www.boe.es/borme/dias/2026/03/16/pdfs/BORME-A-2026-51-08.pdf. Molins de Rei no tiene Registro Mercantil propio (pertenece al de Barcelona), así que el texto es incorrecto. Además, la "inscripción 3" está desactualizada.
- **Domicilio social / centros:** Av. Barcelona 211, nave 5, 08750 Molins de Rei (tel. +34 93 213 13 43, fax +34 93 219 09 28, info@biocablan.com). **Madrid:** C/ Abad Juan Catalán 26, 28032 Madrid (tel. +34 91 053 16 20). Fuente: https://biocablan.com/contacto/
- **Actividad real (hecho, web):** "especialistas en Cirugía Plástica y Coloproctología, con más de 20 años"; distribución de implantes mamarios y corporales POLYTECH (https://biocablan.com/polytech/), cánulas y kits Strim, NovoSorb BTM, gama THD (anoscopios, HRStation, Laser Station, Levorag, GateKeeper/SphinKeeper), instrumental de microcirugía Keisei (https://biocablan.com/keisei-biocablan/) e IC-FLOW (fluorescencia); certificación ISO 13485:2016; formación médica, becas educativas y eventos (https://biocablan.com/, https://biocablan.com/eventos/).
- **Origen de los productos:** la web no indica el país de los fabricantes → sin_evidencia. Hipótesis: marcas de fabricantes extranjeros, lo que implicaría importación intra o extra-UE.
- **Higiene web (hecho):** https://biocablan.com/conocenos/ contiene "Lorem ipsum dolor sit amet…" (página sin terminar).
- **CNAE:** sin_evidencia en fuente primaria.

## Capa 2. Estructura interna y madurez administrativa
- **Tamaño:**
  - BDNS: Kit Digital "segmento I" concedido el 2025-03-17. El segmento I corresponde a empresas de 10 a menos de 50 empleados (bases red.es) → **10-49 empleados en la solicitud** (inferencia con fuente oficial).
  - LinkedIn autodeclara "51-200 employees", con 27 perfiles vinculados y 205 seguidores: https://www.linkedin.com/company/biocablan-s-l/ (autodeclarado).
- **Departamentos (hecho):** el aviso legal menciona un "Servicio/Departamento de Atención al Cliente" (L-J 9-19 h, V 9-15 h). Una reseña agregada menciona un "departamento de facturación", pero no se usa por ser agregador.
- **Asesoría externa (hecho parcial):** la privacidad cita como encargados a "abogados o gestorías" (https://biocablan.com/privacy-policy/). Hipótesis: ya trabaja con una gestoría externa, así que el planteamiento es sustituirla o complementarla.
- **Auditoría (hecho BORME):** FER AUDITORS SL nombrado auditor de cuentas, BORME 18/11/2024: https://www.boe.es/borme/dias/2024/11/18/pdfs/BORME-A-2024-222-08.pdf
- **Logística y red (hecho):** "MRW y repartidores propios en cuatro comunidades autónomas: Madrid, Valencia, Barcelona y Andalucía"; cobertura de la Península, Baleares y Canarias (https://biocablan.com/). El equipo de ventas está "en continua formación" (red comercial nacional; los perfiles individuales no se recogen).
- **E-commerce:** no hay venta online pública.
- **Import/export:** sin_evidencia directa (ver hipótesis en Capa 1). Envíos a Canarias (hecho: cobertura) → hipótesis de operativa IGIC/DUA de exportación a Canarias.

## Capa 3. Registros públicos y señales transaccionales
- **BORME (hecho, PDFs oficiales):**
  - 18/11/2024, BORME-A-2024-222-08, anuncio 492035: "Nombramientos. AUDIT.CUENT.: FER AUDITORS SL", I/A 12 (11.11.24). https://www.boe.es/borme/dias/2024/11/18/pdfs/BORME-A-2024-222-08.pdf
  - 16/03/2026, BORME-A-2026-51-08, anuncio 131035: "Nombramientos. APODERAD.SOL: CASTILLO BARRIONUEVO DOLORES BEATRIZ", I/A 13 (9.03.26). https://www.boe.es/borme/dias/2026/03/16/pdfs/BORME-A-2026-51-08.pdf → nueva apoderada (señal de reorganización de firmas o dirección).
  - Capital (índice secundario, no verificado): 70.000 €, https://openmercantil.es/empresa/biocablan-sl
- **BDNS (hecho, API oficial):**
  - 2025-03-17: 8.000 €. Red.es, conv. 612093, Kit Digital segmento I.
  - 2024-12-16: 12.000 €. Red.es, conv. 750851, servicios de asesoramiento para la transformación digital (Kit Consulting).
  - Fuente: https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B62756945
- **Contratación pública (hecho, API oficial TED, reconsultada 2026-12-03 ~18:55 CET):** `FT~"BIOCABLAN"` → 46 anuncios. `FT~"BIOCABLAN" AND PD>=20250101` → 15 avisos en los que figura en `organisation-name-tenderer`. Campo `winner-name` (puede incluir varios adjudicatarios por lote; no implica que ganara todos los lotes):
  - **Único licitador y winner-name solo Biocablan:** 257011-2026 (15/04/2026), SAS Central Provincial de Compras de Almería, `estimated-value-lot` 343.436,37 € (no es necesariamente el importe de adjudicación). 772864-2025 (21/11/2025), Mutual Midat Cyclops, `estimated-value-lot` 57.717 €.
  - Aparece en winner-name, con más licitadores o lotes: 2119-2025 ICS; 22331-2025 H.U. Puerta de Hierro; 396035-2025 Mutua Balear; 632154-2025 Servicio Murciano de Salud (con J&J); 738377-2025 H.U. Príncipe de Asturias; 22741-2026 Consorci de Salut i d'Atenció Social de Catalunya; 162830-2026 SAS Almería; 617219-2026 y 650697-2026 Osakidetza. El importe de lo adjudicado a Biocablan en esos avisos: sin_evidencia en el campo consultado.
  - Licitador, pero no aparece en winner-name: 751899-2025 OSI Bilbao-Basurto; 202031-2026 Osakidetza Donostia; 208418-2026 SAS Reina Sofía (winner-name vacío en la API); 682173-2026 Osakidetza Cruces.
  - Fuente: https://api.ted.europa.eu/v3/notices/search. Ejemplo: https://ted.europa.eu/es/notice/257011-2026. La ficha HTML de TED no se pudo leer (HTTP 202 / vacío).
  - Recheck de biocablan.com hacia las 18:54 CET: Cloudflare/403 (`bloqueado` en el segundo paso). CIF, RM y lorem ipsum se mantienen con la captura de texto de hoy en `/workspace/lote2-raw/bc_aviso.txt`, `bc_priv.txt` y `bc_conocenos.html`.
  - PLACSP: no consultable por curl → `bloqueado`. Un índice secundario cita 5 adjudicaciones PLACSP 2025-2026 (p. ej. el anoscopio del Departamento de Salud de Denia, 77.440 € IVA incl., 2026-09-01). NO verificado en la fuente oficial.
- **Empleo:** sin vacantes públicas verificables (búsqueda web) → sin_evidencia.

## Capa 4. Ecosistema local y rutas cálidas
- **El Pla:** no aparece (https://elplamolins.org/empresas-el-pla-molins-de-rei/).
- **Riera del Molí:** no aparece (https://rieradelmoli.com/).
- **AEBALL:** no aparece (https://www.aeball.com/es/empresas-asociadas).
- **PIMEC / Fòrum:** sin_evidencia.
- **Prensa local:** https://viumolinsderei.com/?s=Biocablan → sin resultados propios.
- **Asociaciones sectoriales y eventos (hecho):** la home enlaza congresos (AECP, SVNRA, cncirugia2026, reuniongedoc, woprass…) donde participa o patrocina. No son rutas locales.
- **Cruce con anclas y lote:** Av. Barcelona 211 no coincide con 1978 Buildings (cuyas promociones conocidas incluyen Av. Barcelona 55-57) ni con Instain → sin_evidencia. Sin vínculo con Cribilles, Clariana, Llorilaser, Stratenex ni con el Lote #1.
- **Ruta de entrada:** fría. Llamada directa a la sede o contacto a través de la nueva apoderada o la dirección financiera (sin datos personales).

## Capa 5. Ángulos comerciales para 5 Sentits
1. **Circulante y cobro al sector público** (hecho: 15 avisos TED desde 2025 como licitador; winner-name en 11, entre ellos SAS Almería 257011-2026 y MC Mutual 772864-2025 como único licitador). Hipótesis: tensión de tesorería por los plazos de pago sanitarios, facturación electrónica FACe/autonómica, garantías definitivas y control de morosidad (intereses Ley 3/2004). Ofrecer un control de cobros y la planificación de tesorería o factoring.
2. **Laboral multi-CCAA** (hecho: oficina en Madrid, repartidores propios en 4 CCAA, equipo de ventas nacional; Kit Digital segmento I con 10-49 empleados). Hipótesis: varios centros de trabajo o convenios provinciales, dietas y kilometraje de comerciales (exención IRPF art. 9 RIRPF), retribución variable. Ofrecer la gestión laboral centralizada.
3. **Textos legales y cumplimiento** (hecho: aviso legal con "Registro Mercantil de Molins de Rei" e "inscripción 3" desactualizada; "Conócenos" en lorem ipsum). Entrada fácil para la parte mercantil y LSSI. Hipótesis adicional: importación de productos sanitarios de fabricantes extranjeros con efectos de IVA intracomunitario, DUA y envíos a Canarias (IGIC). Validar.

## Capa 6. Auditoría de búsquedas sin resultado
- Condiciones de compra / tienda → no existen.
- https://biocablan.com/?page_id=1189 → 404.
- Las páginas de producto https://biocablan.com/thd/, /novosorb-btm/, /diagnostic-green/, /bmed/, /strim-health-care/, /lipografter/ y /epiprotect/ devolvieron HTTP 403 por curl (rate limit). /polytech/ y /keisei-biocablan/ se leyeron con WebFetch; no se reintentaron más.
- https://ted.europa.eu/en/notice/22331-2025/html y /2119-2025/html, y el XML de 682173-2026 → HTTP 202 vacío → `bloqueado` (se usó la API oficial).
- PLACSP → `bloqueado` (página dinámica).
- El Pla, Riera del Molí, AEBALL, Viu Molins de Rei → no aparece.
- PIMEC/Fòrum (búsqueda web) → sin resultado.
- Vacantes (búsqueda web "Biocablan oferta de empleo 2026") → sin vacante verificable.
- X: no consultado.

## URLs verificadas en vivo
- https://biocablan.com/aviso-legal/
- https://biocablan.com/privacy-policy/
- https://biocablan.com/contacto/
- https://biocablan.com/
- https://biocablan.com/polytech/
- https://biocablan.com/keisei-biocablan/
- https://biocablan.com/eventos/
- https://biocablan.com/conocenos/
- https://www.boe.es/borme/dias/2024/11/18/pdfs/BORME-A-2024-222-08.pdf
- https://www.boe.es/borme/dias/2026/03/16/pdfs/BORME-A-2026-51-08.pdf
- https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B62756945
- https://api.ted.europa.eu/v3/notices/search (POST, query FT~"BIOCABLAN")
- https://www.linkedin.com/company/biocablan-s-l/
- https://openmercantil.es/empresa/biocablan-sl — SECUNDARIA (capital y PLACSP sin verificar).
