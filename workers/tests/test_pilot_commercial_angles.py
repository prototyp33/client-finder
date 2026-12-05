"""Capa 5 real: título limpio, hechos, hipótesis y oferta sin duplicar el párrafo."""

from pathlib import Path

from workers.pilot_parse import parse_ficha_file

FICHAS = Path(__file__).resolve().parents[2] / "docs" / "data" / "piloto_semana0"


def _angles(filename: str):
    return parse_ficha_file(FICHAS / filename).commercial_angles


def test_gesman_separa_hecho_en_linea_del_titulo() -> None:
    angles = _angles("gesman-2026-12-03.md")
    assert len(angles) == 3
    first = angles[0]
    assert first.title == (
        "Grupo de dos SL con la misma sede y marca → operaciones vinculadas y estructura"
    )
    assert "Hecho" not in first.title
    assert "**" not in first.title
    assert first.facts == [
        "GSM y GFS en la nave 44 (BORME 2025), ambas Seg. V / Seg. C, "
        "REDONDO FERRER LUIS apoderado de GFS"
    ]
    assert first.hypotheses == []
    assert first.offer is not None
    assert first.offer.startswith("análisis de vinculación")
    assert "Hecho:" not in first.offer
    assert all("**" not in piece for angle in angles for piece in (angle.title, angle.offer or ""))


def test_liana_oferta_sin_markdown_y_sin_repetir_el_hecho() -> None:
    angles = _angles("liana-deco-lab-2026-12-03.md")
    assert len(angles) == 3
    first = angles[0]
    assert first.title == "Alta integral de sociedad nueva + IVA de obra"
    assert first.facts == [
        "constituida en jul-2025, capital de 3.000 €, objeto de instalación de "
        "carpintería y obras accesorias (CNAE 4332), montaje en locales"
    ]
    assert first.hypotheses == []
    assert first.offer is not None
    assert "inversión del sujeto pasivo" in first.offer
    assert "**" not in first.offer
    assert "Hecho:" not in first.offer
    assert not any("Ofrecer" in hypo for angle in angles for hypo in angle.hypotheses)


def test_ideal_parentesis_no_mete_el_parrafo_en_la_hipotesis() -> None:
    angles = _angles("aldingas-2026-12-03.md")
    assert len(angles) == 3
    first = angles[0]
    assert first.title == "Pérdida de unipersonalidad y nueva administradora persona jurídica"
    assert "(hecho" not in first.title.lower()
    assert len(first.facts) == 1
    assert "PULL STRATEGY" in first.facts[0]
    assert first.facts[0].startswith("BORME 10/11/2026")
    assert first.hypotheses == [
        "el nuevo socio exigirá contabilidad y reporting más sólidos"
    ]
    assert first.offer is not None
    assert first.offer.startswith("pacto de socios")
    assert "Hipótesis" not in first.offer
    assert "Ofrecer" not in first.hypotheses[0]
    third = angles[2]
    assert third.hypotheses == [
        "el histórico de la operación acordeón de 2020 aconseja revisar la "
        "planificación de tesorería y el aprovechamiento de bases imponibles "
        "negativas, si las hay (no verificado)"
    ]
    assert "Ofrecer" not in third.hypotheses[0]
