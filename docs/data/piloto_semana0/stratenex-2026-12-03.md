---
schema_version: 1
branch_id: "5sentits"
entity_type: company
network_role: prospect
name: "STRATENEX S.L."
normalized_name: "STRATENEX SL"
cif: "B56158009"
cif_verification_status: verified
vertical_key: tech_consultoria_prof
founded_year: 2023
postal_code: "08750"
location_label: "Molins de Rei"
website: "https://stratenex.com"
estimated_size: small_3_10
data_origin: manual_voluntary
web_status: ok
admin_maturity:
  employee_band: "3_9"
  employee_band_source: "linkedin_autodeclarado"
signals:
  - signal_type: compliance_web_roto
    summary: "Objeto social restauración/foodtrucks vs marketing real; privacidad sin CIF"
    source_url: "https://www.boe.es/borme/dias/2023/07/27/pdfs/BORME-A-2023-142-08.pdf"
    dedupe_key: "B56158009|compliance_web_roto|objeto-social"
  - signal_type: borme_constitucion
    summary: "Constitución jul-2023 capital 3000 EUR"
    source_url: "https://www.boe.es/borme/dias/2023/07/27/pdfs/BORME-A-2023-142-08.pdf"
    dedupe_key: "B56158009|borme_constitucion|BORME-A-2023-142-08"
traction:
  zero_public_traction: true
relationships:
  - target_normalized_name: "ASSOCIACIO POL IND EL PLA"
    relationship_type: miembro_asociacion
    layer: 4
    public_source: "https://elplamolins.org/empresa/stratenex/"
ecosystem_nodes:
  - "ASSOCIACIO POL IND EL PLA"
---
# STRATENEX, S.L. — ficha 2026-12-03
<!-- Resumen (máx. 10 líneas) -->
1. Agencia de marketing estratégico y digital (webs, e-commerce, SEO, SEM, branding, RRSS). Producto estrella: "Suscripción CELERITY®", que externaliza el departamento de marketing. Molins de Rei.
2. Web oficial: https://stratenex.com/. CIF B56158009 VERIFICADO en el aviso legal; domicilio social C/ Lluís Companys 23, Molins de Rei.
3. DISCREPANCIA CLAVE (BORME 27/07/2023): el objeto social inscrito es "RESTAURANTES Y PUESTOS DE COMIDA (CNAE 5610)… FOODTRUCKS". No cuadra con la actividad real de marketing. No consta modificación estatutaria.
4. Constituida en julio de 2023 (inicio de operaciones 4/07/2023), capital 3.000 €, administrador único (BORME). Microempresa: LinkedIn 2-10 empleados.
5. Política de privacidad genérica, sin CIF, domicilio ni información RGPD. Tres señas distintas: Lluís Companys 23 (aviso legal y El Pla), C/ Llobregat 15 (contacto) y dos teléfonos.
6. Socio de la Associació d'Empresaris del Polígon El Pla (ficha propia) y su logo aparece en el pie de elplamolins.org. Ruta cálida compartida con Ibertecnic (Lote #1).
7. BDNS 0, TED 0, empleo sin_evidencia.
8. Ángulo: regularización mercantil (objeto social, IAE/CNAE) y RGPD, contabilidad de una start-up, y posible alianza de derivación con El Pla.

## Capa 1. Identidad, estructura societaria y legal
- **Razón social y CIF:** "propiedad de STRATENEX, S.L, con domicilio en C/Lluís Companys, Núm. 23, 08750 Molins de Rei BCN, España y con Código de Identificación Fiscal número B56158009" → https://stratenex.com/aviso-legal/ → **CIF VERIFICADO** en la web oficial. No había CIF facilitado por el usuario.
- **Política de privacidad (hecho):** menciona "Stratenex, S.L" pero NO incluye CIF, domicilio, base legal, derechos RGPD ni autoridad de control; es un texto genérico. https://stratenex.com/politica-de-privacidad/
- **Condiciones de compra:** no existen.
- **Datos registrales:** el aviso legal no los incluye. BORME: T 48881, F 169, S 8, H B 599632, I/A 1 → https://www.boe.es/borme/dias/2023/07/27/pdfs/BORME-A-2023-142-08.pdf
- **Domicilio social vs operativo (hecho, discrepancia):**
  - Domicilio social: C/ Lluís Companys 23, Molins de Rei (aviso legal; BORME; ficha de El Pla https://elplamolins.org/empresa/stratenex/).
  - Ubicación en la página de contacto: "Carrer Llobregat, 15, 08750 Molins de Rei" → https://stratenex.com/contacto/
  - Teléfonos: +34 669 182 855 (web: https://stratenex.com/quines-somos/, /contacto/) y 609 807 908 (ficha de El Pla). Email: admin@stratenex.com.
  - No se afirma en qué polígono está C/ Llobregat 15 (no verificado).
- **Actividad real (hecho, web):** marketing estratégico (plan de marketing, objetivos SMART, SEM, KPIs), marketing digital (desarrollo web, e-commerce, SEO, servicio técnico, seguridad online, UX/UI), dirección creativa (logotipos, manuales de marca, branding, RRSS, renders, merchandising) y "Suscripción CELERITY®: Externalizamos tu Departamento de Márketing". https://stratenex.com/ (© 2024). La ficha de El Pla la describe como "especialitzada en màrqueting digital… per a negocis del sector industrial i sector terciari… partner extern per gestionar departaments de màrqueting" (https://elplamolins.org/empresa/stratenex/).
- **Objeto social inscrito (hecho BORME, DISCREPANTE):** "RESTAURANTES Y PUESTOS DE COMIDA (CNAE PRINCIPAL: 5610). VENTA DE ALIMENTOS EN LUGARES FIJOS EN EL EXTERIOR, DENTRO DE LOS RECINTOS DE DISCOTECAS NO TERRAZAS Y/O EVENTOS (FOODTRUCKS), ETC." → https://www.boe.es/borme/dias/2023/07/27/pdfs/BORME-A-2023-142-08.pdf
  - Agregador, solo como contraste: eInforma indica CNAE 5611 Restaurantes y "2 actos en BORME" (constitución y nombramiento, 2023), lo que sugiere que no ha habido modificación del objeto social. No usado como prueba.

## Capa 2. Estructura interna y madurez administrativa
- **Tamaño:** LinkedIn autodeclara "2-10 employees", fundada en 2023, 4 perfiles vinculados y 240 seguidores (https://www.linkedin.com/company/stratenex-s-l/).
- **Perfil del equipo (hecho, web):** "Somos aquellos jóvenes que han trabajado y estudiado. Ahora forjamos nuestra trayectoria emprendedora" (https://stratenex.com/). No se recogen nombres.
- **Departamento administrativo / RRHH:** sin_evidencia. Hipótesis: con 2-10 personas, la gestión contable y fiscal está externalizada o la lleva la propiedad.
- **E-commerce propio:** no lo tiene (vende servicios; ofrece crear e-commerce a terceros). Modelo de suscripción recurrente (CELERITY) → facturación periódica.
- **Import/export / intra-UE:** sin_evidencia (la web tiene traductor "Translate", sin clientes internacionales declarados).
- **Agentes/delegaciones:** sin_evidencia.

## Capa 3. Registros públicos y señales transaccionales
- **BORME (hecho):** BORME-A-2023-142-08, 27/07/2023, anuncio 338505: "Constitución. Comienzo de operaciones: 4.07.23. Objeto social: RESTAURANTES Y PUESTOS DE COMIDA… Domicilio: CL LLUIS COMPANYS NUM.23 (MOLINS DE REI). Capital: 3.000,00 Euros. Nombramientos. ADM.UNICO: LINARES CAMPS GUILLEM. Datos registrales. T 48881, F 169, S 8, H B 599632, I/A 1." https://www.boe.es/borme/dias/2023/07/27/pdfs/BORME-A-2023-142-08.pdf
  - Actos posteriores (cambio de objeto, domicilio o administrador): sin evidencia en lo consultado.
- **BDNS:** 0 concesiones para B56158009 → https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B56158009
- **Contratación pública:** TED API FT~"STRATENEX" → 0. PLACSP → `bloqueado`.
- **Empleo:** sin_evidencia.

## Capa 4. Ecosistema local y rutas cálidas
- **Associació Empresaris i Propietaris Polígon Industrial El Pla (hecho):** aparece en el listado de empresas (https://elplamolins.org/empresas-el-pla-molins-de-rei/) con ficha propia (https://elplamolins.org/empresa/stratenex/). El pie de página de elplamolins.org muestra el logo de Stratenex enlazado a https://stratenex.com/. Hipótesis: autoría, mantenimiento o patrocinio de la web de la asociación; no está declarado.
- **Ruta cálida compartida (hecho):** IBERTECNIC S.L. (Lote #1) también es socia de El Pla (https://elplamolins.org/empresa/ibertecnic/, en la ficha del Lote #1). Relación entre ambas: sin_evidencia.
- **Riera del Molí / AEBALL:** no aparece (https://rieradelmoli.com/, https://www.aeball.com/es/empresas-asociadas).
- **PIMEC / Fòrum:** sin_evidencia.
- **Prensa local:** https://viumolinsderei.com/?s=Stratenex → sin resultados.
- **Cruce con anclas:** domicilios (Lluís Companys 23 / Llobregat 15) y teléfonos distintos de 1978 Buildings e Instain (Verge del Pilar 2, 4-2; 625 594 820) → sin_evidencia. Con el resto del Lote #2: sin_evidencia.

## Capa 5. Ángulos comerciales para 5 Sentits
1. **Objeto social desalineado** (hecho BORME: restauración/foodtrucks frente a marketing real). Riesgo mercantil (actuación fuera del objeto, art. 234 LSC), incoherencia IAE/CNAE frente a la actividad facturada y posibles problemas para pedir ayudas o licitar. Venta concreta: modificación estatutaria del objeto social, revisión del alta censal (036) y del IAE.
2. **Start-up de 2023 en sus primeros ejercicios** (hecho: constitución jul-2023, capital 3.000 €, 2-10 personas). Hipótesis: tipo reducido del 15 % para entidades de nueva creación (art. 29.1 LIS) en los dos primeros ejercicios con base positiva, contabilidad y fiscalidad de suscripciones recurrentes (CELERITY), y alta o gestión laboral de los primeros empleados.
3. **RGPD/LSSI y alianza** (hecho: privacidad sin identificación del responsable; 3 señas o teléfonos distintos). Corregir los textos legales propios. Hipótesis estratégica: Stratenex vende marketing a pymes industriales de El Pla, así que un acuerdo de derivación cruzada con 5 Sentits (digital + gestoría) y el uso de El Pla como canal común.

## Capa 6. Auditoría de búsquedas sin resultado
- Datos registrales en la web → no constan.
- BORME: actos posteriores a la constitución → sin evidencia. OpenMercantil /empresa/stratenex-sl → 404.
- BDNS nifCif=B56158009 → 0.
- TED API FT~"STRATENEX" → 0. PLACSP → `bloqueado`.
- https://rieradelmoli.com/ y https://www.aeball.com/es/empresas-asociadas → no aparece.
- https://viumolinsderei.com/?s=Stratenex → sin resultado.
- PIMEC/Fòrum (búsqueda web) → sin resultado.
- Empleo → sin vacantes verificables.
- X: no consultado.

## URLs verificadas en vivo
- https://stratenex.com/
- https://stratenex.com/aviso-legal/
- https://stratenex.com/politica-de-privacidad/
- https://stratenex.com/contacto/
- https://stratenex.com/quines-somos/
- https://elplamolins.org/empresa/stratenex/
- https://elplamolins.org/empresas-el-pla-molins-de-rei/
- https://www.boe.es/borme/dias/2023/07/27/pdfs/BORME-A-2023-142-08.pdf
- https://www.infosubvenciones.es/bdnstrans/api/concesiones/busqueda?vpd=GE&page=0&pageSize=50&nifCif=B56158009
- https://www.linkedin.com/company/stratenex-s-l/
- https://www.einforma.com/informacion-empresa/stratenex — AGREGADOR, solo contraste (no prueba).
