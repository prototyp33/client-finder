from datetime import date
from pathlib import Path

import pytest

from workers.borme_parser import BormeParserError, parse_borme_xml

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "borme_20261201_bcn.xml"


def test_parse_real_borme_fixture_barcelona():
    xml_text = FIXTURE_PATH.read_text(encoding="utf-8")
    signals = parse_borme_xml(
        xml_text,
        borme_id="BORME-A-2026-231-08",
        publication_date=date(2026, 12, 1),
        source_url="https://www.boe.es/diario_borme/xml.php?id=BORME-A-2026-231-08",
    )

    assert len(signals) == 5
    names = {s.company_name for s in signals}
    assert "GRUP FERRO MECANITZATS 2026 S.L" in names
    assert "JML GESTION INMOBILIARIA1989 S.L" in names

    # Las constituciones puras no deben marcarse como cambio de admin
    ferro = next(s for s in signals if s.company_name == "GRUP FERRO MECANITZATS 2026 S.L")
    assert ferro.branch_id == "solfico"
    assert ferro.postal_code is not None
    assert ferro.signal_types == ["borme_constitucion"]
    assert "SERNA BALADA VIRGILIO" in ferro.officers


def test_parse_incumplimiento_y_cambio_admin_real():
    synthetic_xml = """<?xml version="1.0" encoding="UTF-8"?>
    <documento>
      <texto>
        <p>512345 - INDUSTRIAL TEST MOLINS S.L.</p>
        <p>Ceses/Dimisiones. Adm. Unico: PEREZ LOPEZ JUAN. Nombramientos. Adm. Unico: GARCIA RUIZ MARTA. Domicilio: C/ DEL PLA 10 (MOLINS DE REI). Cierre provisional hoja registral por incumplimiento de la obligacion de deposito de cuentas.</p>
      </texto>
    </documento>
    """
    signals = parse_borme_xml(
        synthetic_xml,
        borme_id="BORME-A-TEST-08",
        publication_date=date(2026, 12, 2),
        source_url="https://www.boe.es/test",
    )
    assert len(signals) == 1
    s = signals[0]
    assert s.branch_id == "5sentits"
    assert s.postal_code == "08750"
    assert "borme_incumplimiento_cuentas" in s.signal_types
    assert "borme_cambio_admin" in s.signal_types
    assert "GARCIA RUIZ MARTA" in s.officers


def test_parse_invalid_xml_raises_explicit_error():
    with pytest.raises(BormeParserError):
        parse_borme_xml(
            "<documento><texto></texto></documento>",
            borme_id="BORME-EMPTY",
            publication_date=date(2026, 12, 2),
            source_url="https://www.boe.es/empty",
        )