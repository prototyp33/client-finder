from __future__ import annotations

from datetime import date

import pytest

from workers.bdns import (
    aid_amount,
    classify_instrumento,
    map_kit_employee_band,
    parse_bdns_content,
)
from workers.borme_parser import BormeParserError, as_list, fetch_barcelona_borme_xml
from workers.source_guard import safe_text_slice
from workers.socrata_catalunya import parse_socrata_rows
from workers.ted_api import (
    TedError,
    align_multilot_awards,
    assert_ft_query_allowed,
    awards_for_cif,
    build_ted_body,
)


def test_safe_text_slice_precedence():
    row = {"objecte_contracte": "A" * 120}
    # Trampa documentada: r.get('x') or ''[:80] no trunca el string
    buggy = row.get("objecte_contracte") or ""[:80]
    assert len(buggy) == 120
    assert len(safe_text_slice(row.get("objecte_contracte"), 80)) == 80
    assert safe_text_slice(None, 80) == ""


def test_bdns_garantia_zero_not_subvencion():
    content = [
        {
            "instrumento": "GARANTÍA",
            "importe": 100000,
            "ayudaEquivalente": 0,
            "beneficiario": "B08835308 IBERTECNIC SL",
            "convocatoria": "Línea de avales ICO",
            "numeroConvocatoria": "632240",
            "fechaConcesion": "2023-11-15",
        }
    ]
    assert classify_instrumento("GARANTÍA") == "aval_ico_garantia"
    assert aid_amount("GARANTÍA", 100000, 0) == 0
    parsed = parse_bdns_content("B08835308", content, "https://example.test/bdns")
    assert parsed[0].signal_type == "aval_ico_garantia"
    assert parsed[0].equivalent_aid_eur == 0
    assert parsed[0].amount_eur == 100000


def test_bdns_prestamo_minimis_uses_ayuda_equivalente():
    content = [
        {
            "instrumento": "PRÉSTAMO",
            "importe": 700000,
            "ayudaEquivalente": 32050,
            "beneficiario": "B60156163 VIUDA DE LAURO CLARIANA,S.L.",
            "convocatoria": "ICF Ecoverda",
            "numeroConvocatoria": "826688",
            "fechaConcesion": "2026-03-19",
        }
    ]
    parsed = parse_bdns_content("B60156163", content, "https://example.test/bdns")
    assert parsed[0].signal_type == "subvencion_minimis"
    assert parsed[0].equivalent_aid_eur == 32050


def test_bdns_beneficiario_must_be_string():
    with pytest.raises(Exception):
        parse_bdns_content(
            "B08835308",
            [{"instrumento": "SUBVENCIÓN", "beneficiario": {"nif": "B08835308"}, "ayudaEquivalente": 1}],
            "https://example.test",
        )


def test_bdns_total_elements_zero_is_valid_empty():
    assert parse_bdns_content("B58260472", [], "https://example.test") == []


def test_kit_801180_29000_maps_to_100_249():
    band, source = map_kit_employee_band("801180", 29000.0)
    assert band == "100_249"
    assert "BOE-B-2024-45269" in (source or "")


def test_kit_612093_does_not_infer_from_amount_alone():
    # 612093 tiene tramo fijo 10_49 por BOE, no por importe
    band, source = map_kit_employee_band("612093", 8000.0)
    assert band == "10_49"
    assert "BOE-B-2022-6065" in (source or "")
    # Importe solo sin convocatoria no inventa tramo Seg I
    band2, _ = map_kit_employee_band(None, 11969.66)
    assert band2 is None


def test_ted_rejects_short_ft_aldingas():
    with pytest.raises(TedError, match="Aldingen"):
        assert_ft_query_allowed('FT~"ALDINGAS"')


def test_ted_allows_nif_ft_and_full_name():
    assert_ft_query_allowed('FT~"B63594345"')
    assert_ft_query_allowed('organisation-name-tenderer~"ORCROM METALL DETECTORS"')


def test_ted_body_is_json_serializable_dict():
    body = build_ted_body('winner-name~"ORCROM"')
    assert body["fields"]
    assert "winner-name" in body["fields"]
    assert body["query"].startswith("winner-name~")


def test_ted_multilot_alignment_orcrom():
    notice = {
        "publication-number": "784246-2024",
        "winner-name": ["ORCROM METALL DETECTORS, S.L.", "TARGET", "PROSELEC"],
        "winner-identifier": ["B63594345", "A81505752", "A78623048"],
        "identifier-lot": ["LOT-0001", "LOT-0002", "LOT-0003"],
        "tender-value": [46800, 180000, 22500],
    }
    lots = align_multilot_awards(notice)
    assert len(lots) == 3
    mine = awards_for_cif(lots, "B63594345")
    assert len(mine) == 1
    assert mine[0].lot_id == "LOT-0001"
    assert mine[0].tender_value == 46800


def test_socrata_sums_by_nif_without_mixing_homonyms():
    gesman_rows = [
        {"nom_organ": "Aj. A", "objecte_contracte": "Neteja", "procediment": "Obert", "import_adjudicacio_sense": "100"},
        {"nom_organ": "Aj. B", "objecte_contracte": "Neteja", "procediment": "Obert", "import_adjudicacio_sense": "200"},
    ]
    gfs_rows = [{"nom_organ": "Aj. C", "objecte_contracte": "Neteja", "procediment": "Obert", "import_adjudicacio_sense": "999"}]
    gsm = parse_socrata_rows("B64132855", gesman_rows)
    gfs = parse_socrata_rows("B67187211", gfs_rows)
    assert gsm.row_count == 2
    assert gsm.total_amount_sense_iva == 300.0
    assert gfs.row_count == 1
    assert gfs.total_amount_sense_iva == 999.0
    # No mezclar
    assert gsm.cif != gfs.cif


def test_borme_as_list_polymorphism():
    assert as_list({"a": 1}) == [{"a": 1}]
    assert as_list([1, 2]) == [1, 2]
    assert as_list(None) == []


def test_borme_pre_2009_does_not_hit_network():
    with pytest.raises(BormeParserError, match="bloqueado_pre_2009"):
        fetch_barcelona_borme_xml(date(2005, 1, 11))
