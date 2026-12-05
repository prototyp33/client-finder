# Mapa técnico de fuentes vivas (workers Python) — 2026-12-03

Probado en vivo en Lotes #1, #2, #3A y #3B (Solfico / Molins). Solo se documenta lo que respondió. Lo no probado se marca **no probado**. Cliente HTTP: `urllib.request` + `json`. Sin navegador. Regla stop-2: si un sitio falla, CAPTCHA o bloquea 2 veces seguidas → `bloqueado`, no reintentar.

## 1. BDNS (ayudas y subvenciones)

**GET** `https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif={CIF}`

- Respuesta 200 siempre que el CIF tenga formato. `totalElements` y `content[]`. **`totalElements: 0` es un hecho válido**, no un error.
- Solo se ha usado `pageSize=50` y `page=0`. Paginar si `totalElements > 50`: **no probado** (ningún NIF superó 4–6 filas).
- Búsqueda por nombre: solo pista. No atribuir sin NIF + razón coincidentes.
- Un CIF erróneo o de agregador puede dar 0 y no verifica el NIF (Nouclima typo `B08892785` → 0; verdadero `B08898785` → 1. Liana `B22703797` vs aviso `B22793797`, ambos 0).

**Campos útiles en `content[]`:** `fechaConcesion`, `instrumento`, `importe`, `ayudaEquivalente`, `numeroConvocatoria`, `convocatoria`, `beneficiario` (string `"NIF RAZÓN SOCIAL"`, no es un dict), `urlBR`.

**Trampa importe vs ayuda equivalente** (casos reales de hoy):

| NIF | instrumento | importe | ayudaEquivalente | Lectura correcta |
|---|---|---|---|---|
| B08835308 Ibertecnic | `GARANTÍA` | 100000 | **0** | Aval ICO. No es subvención. El principal del préstamo no consta. |
| B60156163 Viuda de Lauro Clariana | `PRÉSTAMO` | 700000 | **32050** | La ayuda es 32.050 €, no 700.000 €. |
| resto (Kit Digital, SOC, etc.) | `SUBVENCIÓN y ENTREGA DINERARIA SIN CONTRAPRESTACIÓN` | = eq | = eq | Sumable como subvención. |

Regla del worker: la cifra de ayuda es siempre `ayudaEquivalente`. `importe` solo si `instrumento` empieza por `SUBVENCIÓN`. Nunca llamar subvención a aval o préstamo.

**Kit Digital / Kit Consulting:** el texto de `convocatoria` en BDNS a veces **no** trae el tramo de plantilla. El importe por sí solo no basta; hay que cruzar el extracto BOE de esa convocatoria.

| conv. | Qué es | Cómo se leyó |
|---|---|---|
| 612093 | Kit Digital Seg I (10–49) | El texto BDNS no incluye el rango. Citar [BOE-B-2022-6065](https://www.boe.es/buscar/doc.php?id=BOE-B-2022-6065). Nouclima 11.969,66 €; Biocablan 8.000 €. |
| 641795 | Kit Digital Seg II (3–9) | El texto BDNS sí incluye el rango. Orcrom 4.940 €; Llorilaser 6.000 €. |
| 801180 | Kit Digital Seg IV (50–99) y V (100–249) | [BOE-B-2024-45269](https://www.boe.es/buscar/doc.php?id=BOE-B-2024-45269): máximo 25.000 € Seg IV y **29.000 € Seg V**. Gesman y GFS 29.000 € ⇒ Seg V. |
| 750851 | Kit Consulting A/B/C | [BOE-B-2024-21892](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-21892): máx. 12.000 / 18.000 / **24.000 € (Seg C, 100–249)**. |

Plantilla = la declarada en la solicitud, no plantilla verificada en SS.

## 2. TED API v3

**POST** `https://api.ted.europa.eu/v3/notices/search`  
`Content-Type: application/json`. El body va con `json.dumps(...)`. **No** usar `curl -d` interpolado.

```python
body = {
    "query": 'organisation-name-tenderer~"RAZÓN SOCIAL COMPLETA"',
    "fields": [
        "publication-number", "notice-title", "publication-date",
        "organisation-name-tenderer", "buyer-name", "winner-name",
        "estimated-value-lot", "winner-identifier",
        "organisation-identifier-tenderer", "identifier-lot",
        "tender-lot-identifier", "tender-value",
    ],
    "limit": 50,
    "page": 1,
}
```

Respuesta: `notices[]`, `totalNoticeCount`, `iterationNextToken` (en las pruebas salió `None`), `timedOut`. Nombres y títulos vienen como `{"spa": ["..."]}` o dicts multilingües. `limit` 50 y 100 funcionaron. Página 2: `ted_aldingas` 100 + `ted_aldingas_p2` 46 = 146.

**Trampa Aldingen / FT:** `FT~"ALDINGAS"` → **146 avisos, 0 de la empresa**. Casi todos son `Gemeinde Aldingen` / `Bürgermeisteramt Aldingen` (municipio alemán). Los campos `organisation-name-tenderer` y `winner-name` salen `None` si no se piden en `fields`, y aun pidiéndolos quedan vacíos en formularios antiguos. Consultas que sí sirvieron: `organisation-name-tenderer~"..."`, `winner-name~"..."`, `FT~"{NIF}"`. Razón social completa; la sigla o el topónimo corto es ruido. Tras un cambio de denominación BORME, buscar también el nombre nuevo (`FT~"IDEAL TERMICA MODULAR"` → 0).

**Trampa licitador ≠ adjudicatario, y lotes:**

- `organisation-name-tenderer` = licitador. No es adjudicación.
- `winner-name` en avisos multilote es un **array paralelo** a `identifier-lot` / `winner-identifier` / `tender-value` / `estimated-value-lot`. Orcrom `784246-2024`: 3 nombres, 3 NIF (`B63594345`, `A81505752`, `A78623048`), lotes LOT-0001..3, valores 46800 / 180000 / 22500. Orcrom gana **solo el lote 1**. No asignar lote sin cruzar el identificador.
- `estimated-value-lot` ≠ adjudicación. En ese aviso coincidía con `tender-value`; no generalizar.
- **No usar `winner-decision`.**
- `FT~"{NIF}"` en formularios `can-standard` antiguos (Gesman B64132855: 6 avisos 2018–2024) no rellena tenderer/winner. El `total-value` del aviso no es el importe de esa empresa. No sumar.
- HTML/XML/PDF en `ted.europa.eu/.../xml` y `/pdf` → a menudo **HTTP 202 vacío** → `bloqueado`. Usar la API. Ejemplo: `https://ted.europa.eu/en/notice/784246-2024/xml`.

## 3. Open Data Generalitat (Socrata)

Base: `https://analisi.transparenciacatalunya.cat/resource/{dataset}.json`

Paginación usada en `cat.py`: `$where`, `$limit=1000`, `$offset`, `$order=data_adjudicacio_contracte`. Bucle mientras `len(r)==1000`. El mayor resultado real fue 96–108 filas, así que el corte de 1000 **no se ha cruzado**.

### `ybgg-dgi6` contratación pública catalana (adjudicatarios)

```text
?$where=identificacio_adjudicatari like '%B64132855%'&$limit=1000&$offset=0&$order=data_adjudicacio_contracte
?$where=upper(denominacio_adjudicatari) like '%GESMAN%'
```

**Siempre consultar por NIF una vez verificada la identidad.** La búsqueda por nombre infradimensiona y mezcla sociedades:

- Nouclima por nombre «NOUCLIMA» → **13** filas. Por NIF `B08898785` → **25** / 141.906,06 €. El dataset escribe `NOUCLIMA` y `NOU CLIMA` con el mismo NIF.
- `%GESMAN%` → **108** = 12 (`B64132855` GSM) + 96 (`B67187211` GFS). GFS aparece además como `GESMAN`, `GESMAN SL`, `GESMAN FACILITY SERVICIS SL`, etc. El NIF manda. No mezclar.

Campos vistos hoy: `identificacio_adjudicatari`, `denominacio_adjudicatari`, `nom_organ`, `codi_expedient`, `procediment` (`Obert`, `Obert simplificat`, `Obert simplificat abreujat`, `Contracte menor`), `fase_publicacio` (`Formalització`, `Adjudicació`, `Execució`, `Publicació agregada de contractes`), `numero_lot` (a menudo `null`/ausente), `objecte_contracte`, `import_adjudicacio_sense`, `import_adjudicacio_amb_iva`, `data_adjudicacio_contracte`, `es_agregada`, `enllac_publicacio`, `valor_estimat_contracte`, `pressupost_licitacio_sense`.

Reglas:

- Sumar `import_adjudicacio_sense`. Contar filas y, si se quiere, combinaciones `nom_organ+codi_expedient+numero_lot` (GFS: 96 filas / 95 combinaciones).
- Leer `objecte_contracte`. No inferir el servicio por el nombre de la empresa: Gesman, 11 de limpieza + 1 Canyelles 2018 «Manteniment i conservació…».
- `Adjudicació` sin `Formalització` sigue siendo una fila del dataset; conviene etiquetarla (l'Arboç 591/2025).
- `enllac_publicacio` es SPA. No abrir uno a uno.
- No atribuir sede o campus si el dataset no la nombra (UPC VGA/VGB ≠ campus Vilanova probado).
- `valor_estimat_*` y presupuesto de licitación ≠ adjudicación.

### `67jd-4x4g` centros sanitarios / clínicas dentales

Consultas usadas: `?municipi_nom=VILANOVA%20I%20LA%20GELTR%C3%9A` (40 centros en VNG) y `$where=upper(titular_nom) like '%CENTRE DENTAL VILANOVA%'` (2 filas: E08691213 VNG y la de Manresa).

Campos: `centre_codi`, `centre_nom`, `titular_nom`, `telefon`, `tipus_via_nom`, `via_nom`, `numero_via`, `pis`, `municipi_nom`, `municipi_codi`.

Homónimo: «CLÍNICA DENTAL VILANOVA ROTLLAN» es de **Manresa**, titular distinto. No mezclar por la palabra Vilanova.

### `y55u-agr8` responsables de clínicas

`?centre_codi=E08691213` → **0 filas** (hecho negativo).

### `u9pk-ixiv` establecimientos de medicamentos de uso veterinario

`?$where=upper(municipi) like '%VILANOVA I LA GELTR%'` → 17 filas en VNG. Campos: `entitat`, `establiment`, `adreca`, `autoritzacio_registre`, `tipus_establiment`, `municipi`. **No es un registro de centros veterinarios.** Tiendas, Mercadona, Consum, etc. 0 de Veterinaris Vilanova. Registro de centros veterinarios en abierto: no localizado (`sin_evidencia`).

### `txvw-xc3g` (GIA-DIBA)

Consultado en 3B: sin filas de Vilanova para el filtro usado.

## 4. BORME / BOE

- PDF: `https://www.boe.es/borme/dias/{YYYY}/{MM}/{DD}/pdfs/BORME-A-{YYYY}-{N}-{PP}.pdf`. `PP=08` es Barcelona. `pdftotext -layout`. Anuncio: `{n} - RAZÓN SOCIAL.` Citar número de anuncio. Distinguir **fecha de publicación** vs **I/A (fecha de inscripción)** en «Datos registrales. T … F … S 8, H B nnnnnn, I/A k (d.mm.aa)».
- Sumario API: `GET https://www.boe.es/datosabiertos/api/borme/sumario/{YYYYMMDD}` con header `Accept: application/json`. Sirve para obtener `url_pdf` y el identificador del PDF del día. Estructura `data.sumario.diario` puede ser dict o list; `seccion` e `item` igual. Código `B` = BORME-B.
- **Pre-2009 / ~2002–2008:** PDF y sumario API a menudo **404**. Constitución de Veterinaris 2005 y actos Gesman 2006–2007 no verificables por esta ruta. No sustituir por agregador (solo SECUNDARIA).
- BORME-B = depósitos de cuentas, **no cargos**.
- Último capital publicado ≠ «capital actual». Administrador persona jurídica + pérdida de unipersonalidad ≠ identidad del nuevo socio. Misma persona en cargos de A y B ≠ sociedad hermana ni participación.
- No hay buscador oficial por nombre. Las fechas salen de agregadores (pista) y se confirman en el PDF.

## 5. Otras fuentes vivas

- **RII instaladores de gas (Ministerio):** `https://www6.serviciosmin.gob.es/Aplicaciones/OpenDataModule_AC202101/UbicacionRIII/Consulta%20RII%20Instaladores%20Gas.xlsx`. Sirvió para verificar NIF + domicilio de Inergil y para descartar el homónimo Gesman Soluciones Integrales (Málaga).
- **Directorio `vilanova.cat`:** `https://www.vilanova.cat/directori/resultats_cerca?text={q}` y `https://www.vilanova.cat/directori/detall?id={id}`. El JSON-LD de la ficha trae `telephone`, `email`, `address`. **`938 140 000` / `93 814 00 00` es el teléfono municipal del chrome de la página, no de la empresa.**
- **Canal Blau:** `https://canalblau.tv/?s={q}` (HTML). **Eix Guia:** `https://www.eixdiari.cat/serveis/guia/{slug}.html` a veces 200 (nouclima); slugs inventados 404. El buscador de Eix Diari es JS: no contarlo como 0 verificable.
- Webs propias: `curl` de aviso legal / privacidad / contacto. 503 de mantenimiento (grupogesman.com) y parking de dominio (veterinarisvilanova.com → `/defaultsite`) no dan CIF.

## 6. Bloqueos detectados (no reconsultar)

| Fuente | Qué pasó |
|---|---|
| adeg.cat / www.adeg.cat | timeout / 500 |
| diaridevilanova.cat | HTTP 401 |
| PLACSP | SPA dinámica, sin navegador |
| FEGP directorio de socios | privado |
| ted.europa.eu notice xml/pdf | HTTP 202 vacío |
| BORME PDF/sumario pre-2009 y 2006–2007 | 404 |
| Eix Diari buscador | JS |
| gremigarraf.eu | Cloudflare / 403 |
| inergil.cat | TLS que no cubre el host; http 500 |
| centredentalvilanova.com | https timeout, http 500 |
| globaldetectiongroup.com | TLS / timeout |
| Empleo detrás de Cloudflare | 403 → `sin_evidencia`, no «sin vacantes» |

Agregadores (Axesor, Informa, eInforma, Iberinform, Empresia, OpenMercantil, Páginas Amarillas, datoscif, etc.) **no son prueba**. Solo SECUNDARIA.

## 7. Pitfalls de código vistos en estos lotes

- `r.get('x') or ''[:80]` no hace lo que parece. Usar `(r.get('x') or '')[:80]`.
- `beneficiario` en BDNS es string. `.get` sobre él revienta.
- TED: body JSON serializado; `winner-name`/`tenderer` pueden ser dicts de idioma o `None`.
- Socrata: URL-encode `$where`. El `%` del `like` va como `%25` en la querystring.
- No mezclar `cat_NOMBRE.json` (búsqueda por denominación) con `catnif_NIF.json`.
