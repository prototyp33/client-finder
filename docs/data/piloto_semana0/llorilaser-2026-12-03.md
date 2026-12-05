---
schema_version: 1
branch_id: "5sentits"
entity_type: company
network_role: prospect
name: "LLORILASER S.L."
normalized_name: "LLORILASER SL"
cif: "B66764887"
cif_verification_status: verified
vertical_key: ingenieria_industria_tecnico
postal_code: "08750"
location_label: "Pol. Ind. Riera del Molí, Molins de Rei"
website: "https://llorilaser.com"
contact_phone: "936800402"
estimated_size: small_3_10
data_origin: manual_voluntary
web_status: ok
admin_maturity:
  employee_band: "3_9"
  employee_band_source: "bdns 641795 texto + BDNS"
signals:
  - signal_type: relevo_grupo_familiar
    summary: "Sucesión cooperativa Llorigrafic SCL → Llorilaser SL (hipótesis apoyada en mismo domicilio/teléfono; señal de transición)"
    source_url: "https://llorilaser.com/site/apartados/textos/aviso_legal_3_ca.html"
    dedupe_key: "B66764887|relevo_grupo_familiar|coop-sl"
  - signal_type: compliance_web_roto
    summary: "Web publica CIF F58106865 de cooperativa frente a NIF real B66764887"
    source_url: "https://llorilaser.com/site/apartados/textos/aviso_legal_3_ca.html"
    dedupe_key: "B66764887|compliance_web_roto|cif-discrepant"
  - signal_type: bdns_subvencion
    summary: "Kit Digital Seg II 6000 EUR (641795)"
    source_url: "https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&nifCif=B66764887"
    dedupe_key: "B66764887|bdns_subvencion|641795"
field_sources:
  cif_web_errata:
    value: "F58106865"
    url: "https://llorilaser.com/site/apartados/textos/aviso_legal_3_ca.html"
    source_kind: aviso_legal
relationships:
  - target_normalized_name: "ASSOCIACIO POL IND RIERA DEL MOLI"
    relationship_type: miembro_asociacion
    layer: 4
    public_source: "https://rieradelmoli.com/fitxa-llorilaser.html"
ecosystem_nodes:
  - "ASSOCIACIO POL IND RIERA DEL MOLI"
---
# LLORILASER, S.L. — ficha 2026-12-03
<!-- Resumen (máx. 10 líneas) -->
1. Taller metalúrgico de corte láser (Bystronic desde 2005), plegado, soldadura, mecanizado y tratamientos, con oficina técnica propia (CAD), de prototipo a serie. C/ Can Rabella 6-8, Pol. Ind. Riera del Molí. Dice tener "más de 50 años" de experiencia.
2. NIF real B66764887 VERIFICADO en fuentes oficiales (BDNS y Diputación de Ávila). NO aparece en su web.
3. DISCREPANCIA GRAVE: los textos legales de llorilaser.com (aviso, privacidad, redes, accesibilidad) usan el CIF F58106865, que es de una cooperativa (CONSTRUCCIONES MECANICAS LLORIGRAFIC SCL). Mezclan "LLORILASER SL" y "LLORIGRAFIC SCL" con datos de RM Barcelona (T 45408, F 65, H B486731).
4. Hipótesis: Llorilaser S.L. sucede o continúa la actividad de la antigua cooperativa Llorigrafic (mismo domicilio y teléfono; llorigrafic.com sigue online). No verificado en BORME.
5. Kit Digital Segmento II, 6.000 € (2025-02-25) → 3 a 9 empleados. Contrato menor con la Diputación de Ávila, 4.771 € sin IVA (3T 2025, INTERREG POCTEP biochar).
6. Socio de Riera del Molí (mismo polígono y calle que Cribilles; mismo polígono que Viuda de Lauro Clariana).
7. Ángulos: regularizar los textos legales y la identidad fiscal, revisar la transición cooperativa → S.L. (laboral, fiscal y mercantil) y llevar la gestión integral de una microempresa.

## Capa 1. Identidad, estructura societaria y legal
- **Razón social:** LLORILASER, S.L. Consta así en:
  - "Sobre nosaltres": "Llorilaser, S.L. és una empresa especialitzada en tall làser a Barcelona" → https://llorilaser.com/ca/proyecto/600-llorilaser---sobre-nosaltres/
  - Diputación de Ávila: "LLORILASER, S.L. NIF.- B66764887" → https://www.diputacionavila.es/docus/contratacion/contratos/menores/2025/3-trimestre-2025.pdf
- **NIF verificado en fuentes oficiales:** **B66764887**:
  - BDNS: "B66764887 LLORILASER", Kit Digital → https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B66764887
  - Diputación de Ávila, contratos menores 3T 2025 (indicador 71) → https://www.diputacionavila.es/docus/contratacion/contratos/menores/2025/3-trimestre-2025.pdf
  - Diputación de Ávila, operaciones con proveedores > 3.005,06 € en 2025: "B66764887 LLORILASER, S.L. … 5.772,91" → https://www.diputacionavila.es/docus/economia-y-hacienda/informes-varios/operaciones-con-proveedores/2025/operaciones-con-proveedores-2025.pdf
- **CIF en la web (DISCREPANTE):** **F58106865**. La letra F corresponde a una sociedad cooperativa, incompatible con una S.L.
  - Aviso legal (versión enlazada en el pie): titular "CONSTRUCCIONES MECANICAS LLORIGRAFIC SCL", nombre comercial y denominación social idénticos, "CIF: F58106865", domicilio "Can Rabella (Pol. Ind. Riera del Moli), 6", "Inscrita al Registre Mercantil de Barcelona, Tom 45408, Foli 65, Full B486731, Inscripció 1", última actualización 15/07/2025. Además cita "stivibags.com" (restos de plantilla). https://llorilaser.com/site/apartados/textos/aviso_legal_3_ca.html
  - Aviso legal (dentro del sitio): "LLORILASER SL … CIF: F58106865" → https://llorilaser.com/site/controladores/apartado.php?id=10&idioma=ca
  - Política de privacidad: responsable "LLORILASER SL CIF: F58106865 … Inscrita en el Registre Mercantil de Barcelona, Tom 45408, Foli 65, Full B486731" → https://llorilaser.com/site/controladores/apartado.php?id=11&idioma=ca
  - Política de redes sociales: responsable "LLORILASER SL", pero los datos de contacto son de "CONSTRUCCIONES MECANICAS LLORIGRAFIC SCL … CIF F58106865" → https://llorilaser.com/site/controladores/apartado.php?id=12&idioma=ca
  - Declaración de accesibilidad: alterna "LLORILASER SL" y "LLORIGRAFIC SCL" e invoca el RD 1112/2018, propio del sector público → https://llorilaser.com/site/controladores/apartado.php?id=1003&idioma=ca
  - **Conclusión (hecho):** la web publica la denominación de la S.L. con el CIF de la cooperativa. Las cooperativas se inscriben en el Registre de Cooperatives, no en el Mercantil, así que la combinación "SCL + RM Barcelona + hoja B" es inconsistente. Hipótesis: la hoja B486731 es la de Llorilaser S.L. Sin verificar.
- **Domicilio / centro:** C/ Can Rabella 6-8, Pol. Ind. Riera del Molí, 08750 Molins de Rei; tel. 93 680 04 02; llorilaser@llorilaser.com (https://llorilaser.com/ca/proyecto/488-llorilaser---contacto/). El aviso legal da "Can Rabella … 6" e "info@llorilaser.com".
- **Entidad relacionada (hecho):** https://llorigrafic.com/contacto.html sigue online: "Construcciones Mecánicas Llorigrafic, Polígono Industrial Riera del Molí - C/ Can Rabella, 6-8 - 08750 MOLINS DE REI, Tel. 93 680 04 02 - Fax 93 668 55 03 - llorigrafic@llorigrafic.com". Mismo domicilio y teléfono. Corte láser Bystronic desde 2005 (https://llorigrafic.com/corte_laser.html, vía buscador; la home https://llorigrafic.com/ se verificó hoy).
- **Actividad real (hecho):** corte láser de alta precisión (Bystronic desde 2005), oxicorte, plegado, soldadura, mecanizado, tratamientos; oficina técnica; asesoramiento y diseño; prototipos y series. Fuentes: https://llorilaser.com/ca/proyecto/600-llorilaser---sobre-nosaltres/ y https://llorilaser.com/ca/. La ficha del polígono habla de "diseño y fabricación de maquinaria", "más de 40 años" y "dos equipos… corte laser 3000x1500" (https://rieradelmoli.com/fitxa-llorilaser.html). Discrepancia menor de antigüedad: 40 frente a 50 años.
- **CNAE:** sin_evidencia en fuente primaria.

## Capa 2. Estructura interna y madurez administrativa
- **Tamaño (inferencia con fuente oficial):** Kit Digital "Segmento II (entre 3 y menos de 10 empleados)" concedido el 2025-02-25 (BDNS) → microempresa de 3 a 9 empleados.
- **Departamento administrativo / RRHH:** sin_evidencia. Hipótesis: con 3-9 empleados, la contabilidad, el laboral y la fiscalidad estarán externalizados o a cargo de la propiedad.
- **E-commerce:** la plantilla web (E-panel, EMO Sistemas) incluye "Ir a la cesta" y `catalogo.php?seccion=catalogo&mi_cesta=true` (https://llorilaser.com/ca/), pero no hay catálogo de productos visible. Hipótesis: tienda no activa, solo formulario de presupuesto.
- **Clientes fuera de Cataluña (hecho):** suministro a la Diputación de Ávila (proyecto europeo INTERREG POCTEP CIRCULAR ECOSYSTEM).
- **Import/export:** sin_evidencia.
- **Red de agentes:** sin_evidencia.
- **Marketing reciente:** web © 2026 con blog; sitemap actualizado el 2026-06-30 (https://llorilaser.com/sitemap.xml); nuevo perfil de Facebook (id 61580953547183) e Instagram enlazados desde la home. Los posts sobre una "nova plegadora" (sep-2026) solo aparecen en un agregador de Facebook → no verificado.

## Capa 3. Registros públicos y señales transaccionales
- **BORME:** no se ha localizado el anuncio de constitución ni actos de "LLORILASER" en los PDFs oficiales consultados. Un índice secundario no tiene ficha (https://openmercantil.es/empresa/llorilaser-sl → 404). → `Comprobado sin resultado` (por nombre en buscador). Pendiente: localizar los actos por la hoja B486731 si se confirma.
- **BDNS (hecho):** 2025-02-25, 6.000 €, Red.es, conv. 641795, Kit Digital Segmento II. Para F58106865 (Llorigrafic SCL): 0 concesiones.
- **Contratación pública (hecho):** Diputación de Ávila, expediente 7008/2025: "Suministro: adquisición equipamientos para el desarrollo de un proyecto piloto de Agricultura Regenerativa en el marco del proyecto europeo de cooperación INTERREG POCTEP CIRCULAR ECOSYSTEM… microproyecto BIOCHAR", 4.771 € IVA excluido, adjudicatario LLORILASER, S.L. (3T 2025). Pago anual registrado: 5.772,91 €. TED API FT~"LLORILASER"/"LLORIGRAFIC" → 0. PLACSP → `bloqueado`.
- **Empleo:** sin_evidencia.

## Capa 4. Ecosistema local y rutas cálidas
- **Riera del Molí (hecho):** socio en "Empreses associades" (Metal·lúrgia) de https://rieradelmoli.com/, con ficha https://rieradelmoli.com/fitxa-llorilaser.html. La ficha todavía da contacto llorigrafic@llorigrafic.com y www.llorigrafic.com (desactualizada).
- **mismo_poligono (verificado):** con CRIBILLES S.L. (C/ Can Rabella 1, misma calle) y VIUDA DE LAURO CLARIANA S.L. (https://rieradelmoli.com/). Relación comercial con Cribilles (ambas metalúrgicas): sin_evidencia.
- **El Pla / AEBALL:** no aparece. **PIMEC/Fòrum:** sin_evidencia. **Viu Molins de Rei:** https://viumolinsderei.com/?s=Llorilaser → sin resultados propios.
- **Cruce con anclas y Lote #1:** sin coincidencia de domicilio ni teléfono → sin_evidencia.

## Capa 5. Ángulos comerciales para 5 Sentits
1. **Identidad fiscal incoherente en la web** (hecho: F58106865 de la cooperativa en todos los textos de la S.L., cuyo NIF oficial es B66764887). Riesgo LSSI art. 10 y RGPD (responsable mal identificado). Hipótesis: revisar que facturas, presupuestos y Verifactu salgan con el NIF correcto. Es una entrada directa y concreta para la primera llamada.
2. **Transición cooperativa → S.L.** (hipótesis apoyada en el mismo domicilio y teléfono, llorigrafic.com activa, textos mixtos SCL/SL). Revisar si la SCL sigue viva (cuentas, Registre de Cooperatives, IS de cooperativa protegida Ley 20/1990), el encuadre de los antiguos socios trabajadores (RETA o Régimen General), y la transmisión del negocio o de activos (maquinaria Bystronic) entre entidades vinculadas.
3. **Microempresa con crecimiento comercial** (hecho: 3-9 empleados, Kit Digital, contrato público fuera de Cataluña, web y redes nuevas en 2025-2026). Encaja con la gestión integral contable, fiscal y laboral de 5 Sentits. Hipótesis: inversión en maquinaria (amortización, posibles ayudas a la industria), sector con convenio siderometalúrgico.

## Capa 6. Auditoría de búsquedas sin resultado
- Búsqueda del CIF de Llorilaser S.L. en su propia web → no aparece B66764887 (solo F58106865).
- BORME (búsqueda web "LLORILASER" BORME; OpenMercantil /empresa/llorilaser-sl → 404) → sin resultado.
- BDNS nifCif=F58106865 → 0.
- TED API FT~"LLORILASER" y FT~"LLORIGRAFIC" → 0.
- PLACSP → `bloqueado`.
- https://elplamolins.org/empresas-el-pla-molins-de-rei/ y https://www.aeball.com/es/empresas-asociadas → no aparece.
- https://viumolinsderei.com/?s=Llorilaser → sin resultado.
- PIMEC/Fòrum (búsqueda web) → sin resultado.
- Empleo (búsqueda web soldador/plegador Molins 2026) → sin vacante verificable.
- X: no consultado.

## URLs verificadas en vivo
- https://llorilaser.com/ca/
- https://llorilaser.com/es/
- https://llorilaser.com/ca/proyecto/600-llorilaser---sobre-nosaltres/
- https://llorilaser.com/ca/proyecto/488-llorilaser---contacto/
- https://llorilaser.com/ca/proyecto/603-llorilaser---processos-de-fabricacio/
- https://llorilaser.com/site/apartados/textos/aviso_legal_3_ca.html
- https://llorilaser.com/site/controladores/apartado.php?id=10&idioma=ca (aviso legal)
- https://llorilaser.com/site/controladores/apartado.php?id=11&idioma=ca (privacidad)
- https://llorilaser.com/site/controladores/apartado.php?id=12&idioma=ca (redes sociales)
- https://llorilaser.com/site/controladores/apartado.php?id=1003&idioma=ca (accesibilidad)
- https://llorilaser.com/sitemap.xml
- https://llorigrafic.com/ y https://llorigrafic.com/contacto.html
- https://rieradelmoli.com/ y https://rieradelmoli.com/fitxa-llorilaser.html
- https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B66764887
- https://www.diputacionavila.es/docus/contratacion/contratos/menores/2025/3-trimestre-2025.pdf
- https://www.diputacionavila.es/docus/economia-y-hacienda/informes-varios/operaciones-con-proveedores/2025/operaciones-con-proveedores-2025.pdf
