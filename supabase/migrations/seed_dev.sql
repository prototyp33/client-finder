-- =============================================================================
-- supabase/seed_dev.sql
-- Datos semilla de desarrollo: 15 empresas públicas (Semana 0) + red de prueba
-- =============================================================================

-- 1. ENTIDADES DE RED SINTÉTICAS (Para validar Grado 1, Grado 2 y Grado 3)
insert into public.entities (
  id, branch_id, entity_type, network_role, name, normalized_name,
  location_label, data_origin
) values
  ('00000000-0000-0000-0000-000000000001', 'solfico',  'person',      'internal_team',   'Equipo Comercial Solfico (Demo)',       'EQUIPO COMERCIAL SOLFICO DEMO',   'Vilanova i la Geltrú', 'manual_voluntary'),
  ('00000000-0000-0000-0000-000000000002', '5sentits', 'person',      'internal_team',   'Equipo Comercial 5 Sentits (Demo)',     'EQUIPO COMERCIAL 5 SENTITS DEMO', 'Molins de Rei',        'manual_voluntary'),
  ('00000000-0000-0000-0000-000000000003', 'solfico',  'company',     'promoter_client', 'Cliente Promotor Industrial Demo S.L.', 'CLIENTE PROMOTOR INDUSTRIAL DEMO SL', 'Garraf',            'manual_voluntary'),
  ('00000000-0000-0000-0000-000000000004', '5sentits', 'person',      'decisor',         'Administrador Puente Demo (BORME)',     'ADMINISTRADOR PUENTE DEMO BORME', 'Barcelona',            'borme_public'),
  ('00000000-0000-0000-0000-000000000005', '5sentits', 'association', 'association_hub', 'Associació Pol. Ind. Riera del Molí',   'ASSOCIACIO POL IND RIERA DEL MOLI', 'Molins de Rei',      'association_directory'),
  ('00000000-0000-0000-0000-000000000006', '5sentits', 'association', 'association_hub', 'Associació Pol. Ind. El Pla',           'ASSOCIACIO POL IND EL PLA',       'Molins de Rei',        'association_directory')
on conflict (id) do nothing;

-- 2. LAS 15 EMPRESAS PÚBLICAS DE LA AUDITORÍA (7 Solfico + 8 5 Sentits)
insert into public.entities (
  id, branch_id, entity_type, network_role, name, normalized_name, cif,
  vertical_key, founded_year, estimated_size, digital_maturity,
  postal_code, location_label, website, contact_phone, contact_email, data_origin
) values
  -- SOLFICO (Vilanova i la Geltrú)
  ('10000000-0000-0000-0000-000000000001', 'solfico', 'company', 'prospect', 'LIANA DECO LAB S.L.', 'LIANA DECO LAB SL', null,
   'tech_consultoria_prof', 2025, 'small_3_10', 'alta_erp', '08800', 'Vilanova i la Geltrú', 'https://lianadeco.com', null, null, 'job_board_public'),

  ('10000000-0000-0000-0000-000000000002', 'solfico', 'company', 'prospect', 'ORCROM METALL DETECTORS S.L.', 'ORCROM METALL DETECTORS SL', 'B63594345',
   'ingenieria_industria_tecnico', 2004, 'medium_10_40', 'clasica_modernizable', '08800', 'Pol. Ind. Santa Magdalena, Vilanova', 'https://orcrom.com', null, null, 'google_places'),

  ('10000000-0000-0000-0000-000000000003', 'solfico', 'company', 'prospect', 'GESMAN SERVEIS DE MANTENIMENT S.L.', 'GESMAN SERVEIS DE MANTENIMENT SL', null,
   'construccion_instalaciones_sl', null, 'medium_10_40', 'clasica_modernizable', '08800', 'Pol. Ind. Torrent de Santa Magdalena, Vilanova', null, null, null, 'placsp_contractes'),

  ('10000000-0000-0000-0000-000000000004', 'solfico', 'company', 'prospect', 'NOUCLIMA S.L.', 'NOUCLIMA SL', 'B08898785',
   'construccion_instalaciones_sl', null, 'small_3_10', 'clasica_modernizable', '08800', 'Pol. Ind. Torrent de Santa Magdalena, Vilanova', 'https://nouclimaserveis.com', '938931972', 'info@nouclimaserveis.com', 'google_places'),

  ('10000000-0000-0000-0000-000000000005', 'solfico', 'company', 'prospect', 'INERGIL INSTAL.LACIONS S.L.', 'INERGIL INSTAL LACIONS SL', null,
   'construccion_instalaciones_sl', null, 'small_3_10', 'clasica_modernizable', '08800', 'Vilanova i la Geltrú', null, null, null, 'borme_public'),

  ('10000000-0000-0000-0000-000000000006', 'solfico', 'company', 'prospect', 'CENTRE DENTAL VILANOVA S.L.', 'CENTRE DENTAL VILANOVA SL', 'B63001556',
   'salud_clinicas_bienestar', 2002, 'small_3_10', 'clasica_modernizable', '08800', 'Av. Francesc Macià 20, Vilanova', 'https://centredentalvilanova.com', '938115930', null, 'google_places'),

  ('10000000-0000-0000-0000-000000000007', 'solfico', 'company', 'prospect', 'VETERINARIS VILANOVA S.L.', 'VETERINARIS VILANOVA SL', null,
   'salud_clinicas_bienestar', 2005, 'small_3_10', 'clasica_modernizable', '08800', 'Av. del Garraf 12, Vilanova', null, '938145781', null, 'google_places'),

  -- 5 SENTITS (Molins de Rei)
  ('20000000-0000-0000-0000-000000000001', '5sentits', 'company', 'prospect', 'CRIBILLES S.L.', 'CRIBILLES SL', 'B61688008',
   'ingenieria_industria_tecnico', 1998, 'medium_10_40', 'clasica_modernizable', '08750', 'Pol. Ind. Riera del Molí, Molins de Rei', 'https://cribilles.com', '936688209', 'cribilles@cribilles.com', 'borme_public'),

  ('20000000-0000-0000-0000-000000000002', '5sentits', 'company', 'prospect', 'VIUDA DE LAURO CLARIANA S.L.', 'VIUDA DE LAURO CLARIANA SL', 'B60156163',
   'ingenieria_industria_tecnico', 1992, 'medium_10_40', 'clasica_modernizable', '08750', 'Pol. Ind. Riera del Molí, Molins de Rei', 'https://viudaclariana.com', null, null, 'borme_public'),

  ('20000000-0000-0000-0000-000000000003', '5sentits', 'company', 'prospect', 'ALDINGÁS S.L.', 'ALDINGAS SL', 'B58260472',
   'construccion_instalaciones_sl', 1987, 'medium_10_40', 'clasica_modernizable', '08750', 'Pol. Ind. El Pla, Molins de Rei', 'https://aldingas.com', null, null, 'placsp_contractes'),

  ('20000000-0000-0000-0000-000000000004', '5sentits', 'company', 'prospect', 'IBERTECNIC S.L.', 'IBERTECNIC SL', 'B08835308',
   'ingenieria_industria_tecnico', null, 'medium_10_40', 'alta_erp', '08750', 'Pol. Ind. El Pla, Molins de Rei', 'https://ibertecnic.com', '934739137', 'info@ibertecnic.com', 'association_directory'),

  ('20000000-0000-0000-0000-000000000005', '5sentits', 'company', 'prospect', 'MATERIALES ELECTRÓNICOS INDUSTRIALES GAVÁ S.L. (MEIG S.L.)', 'MATERIALES ELECTRONICOS INDUSTRIALES GAVA SL', 'B62428941',
   'ingenieria_industria_tecnico', 2000, 'small_3_10', 'clasica_modernizable', '08750', 'C/ Torras i Bages 2 bis, Molins de Rei', 'https://meig.es', null, 'comercial@meig.es', 'google_places'),

  ('20000000-0000-0000-0000-000000000006', '5sentits', 'company', 'prospect', 'BIOCABLAN S.L.', 'BIOCABLAN SL', 'B62756945',
   'ingenieria_industria_tecnico', 2002, 'small_3_10', 'clasica_modernizable', '08750', 'Av. Barcelona 211 Nave 5, Molins de Rei', 'https://biocablan.com', null, null, 'google_places'),

  ('20000000-0000-0000-0000-000000000007', '5sentits', 'company', 'prospect', 'LLORILASER S.L.', 'LLORILASER SL', null,
   'ingenieria_industria_tecnico', null, 'medium_10_40', 'clasica_modernizable', '08750', 'Pol. Ind. Riera del Molí, Molins de Rei', 'https://llorilaser.com', '936800402', null, 'association_directory'),

  ('20000000-0000-0000-0000-000000000008', '5sentits', 'company', 'prospect', 'STRATENEX S.L.', 'STRATENEX SL', null,
   'tech_consultoria_prof', 2023, 'small_3_10', 'alta_erp', '08750', 'Pol. Ind. El Pla, Molins de Rei', null, null, null, 'association_directory')
on conflict (id) do nothing;

-- 3. SEÑALES DE COMPRA REALES DETECTADAS EN SEMANA 0
insert into public.signals (branch_id, entity_id, signal_type, summary) values
  ('solfico',  '10000000-0000-0000-0000-000000000001', 'empleo_administrativo',        'Oferta activa InfoJobs Administrativo/a (24-26k, pide Holded y gestión de facturas)'),
  ('solfico',  '10000000-0000-0000-0000-000000000001', 'borme_constitucion',           'Constitución de SL en BORME-A-2025-150-08'),
  ('solfico',  '10000000-0000-0000-0000-000000000003', 'contrato_publico',             'Licitador activo en Plataforma de Serveis de Contractació Pública'),
  ('5sentits', '20000000-0000-0000-0000-000000000001', 'borme_incumplimiento_cuentas', 'Alerta registral: incumplimiento de obligación de depósito de cuentas'),
  ('5sentits', '20000000-0000-0000-0000-000000000001', 'borme_cambio_admin',           'Cambio registral reciente en BORME (Jun 2026)'),
  ('5sentits', '20000000-0000-0000-0000-000000000002', 'borme_cambio_admin',           'Revocación de apoderado en BORME-A-2025-164-08'),
  ('5sentits', '20000000-0000-0000-0000-000000000002', 'contrato_publico',             'Contrato público adjudicado por Ajuntament de Sant Pere de Ribes (Ene 2026)'),
  ('5sentits', '20000000-0000-0000-0000-000000000003', 'contrato_publico',             'Adjudicataria habitual de contratos públicos en contractes.cat'),
  ('5sentits', '20000000-0000-0000-0000-000000000004', 'expansion_digital',            'Expansión multi-marca / digital (opera también Cleanhub+)');

-- 4. CREACIÓN DE LEADS INICIALES PARA LOS 15 PROSPECTOS
insert into public.leads (branch_id, entity_id, status)
select branch_id, id, 'detectado'
from public.entities
where network_role = 'prospect'
on conflict (entity_id) do nothing;

-- 5. ARISTAS DE PRUEBA EN EL GRAFO (Incluye Grado 1, Grado 2 cross-branch y un ciclo para test anti-bucle)
insert into public.relationships (
  branch_id, source_entity_id, target_entity_id, relationship_type, layer, confidence_score, public_source, verified_by_human
) values
  -- Grado 1 directo: Equipo Solfico conoce a Centre Dental Vilanova
  ('solfico',  '00000000-0000-0000-0000-000000000001', '10000000-0000-0000-0000-000000000006', 'conocido_equipo',    4, 0.95, 'voluntary_team_note', true),
  -- Grado 2 (Puente mercantil cross-branch): Cliente Promotor Solfico -> Admin Puente -> Cribilles (5 Sentits)
  ('solfico',  '00000000-0000-0000-0000-000000000003', '00000000-0000-0000-0000-000000000004', 'administrador_de',   1, 0.90, 'borme_test_fixture',  true),
  ('5sentits', '00000000-0000-0000-0000-000000000004', '20000000-0000-0000-0000-000000000001', 'administrador_de',   1, 0.85, 'borme_test_fixture',  true),
  -- Ciclo intencionado (Cribilles <-> Viuda Clariana <-> Admin Puente) para probar que WITH RECURSIVE no entra en bucle
  ('5sentits', '20000000-0000-0000-0000-000000000001', '20000000-0000-0000-0000-000000000002', 'mismo_poligono',     4, 0.70, 'rieradelmoli.com',    false),
  ('5sentits', '20000000-0000-0000-0000-000000000002', '00000000-0000-0000-0000-000000000004', 'apoderado_previo',   1, 0.80, 'borme_test_fixture',  false),
  -- Grado 3 (Asociaciones reales de polígonos)
  ('5sentits', '20000000-0000-0000-0000-000000000001', '00000000-0000-0000-0000-000000000005', 'miembro_asociacion', 4, 0.95, 'rieradelmoli.com',    true),
  ('5sentits', '20000000-0000-0000-0000-000000000007', '00000000-0000-0000-0000-000000000005', 'miembro_asociacion', 4, 0.95, 'rieradelmoli.com',    true),
  ('5sentits', '20000000-0000-0000-0000-000000000003', '00000000-0000-0000-0000-000000000006', 'miembro_asociacion', 4, 0.95, 'elplamolins.org',     true),
  ('5sentits', '20000000-0000-0000-0000-000000000004', '00000000-0000-0000-0000-000000000006', 'miembro_asociacion', 4, 0.95, 'elplamolins.org',     true),
  ('5sentits', '20000000-0000-0000-0000-000000000008', '00000000-0000-0000-0000-000000000006', 'miembro_asociacion', 4, 0.95, 'elplamolins.org',     true)
on conflict do nothing;