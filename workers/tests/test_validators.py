from workers.validators import CompanyCandidate, validate_spanish_cif


def test_valid_cif_with_dashes_and_spaces():
    res = validate_spanish_cif("b-61688008")
    assert res.is_valid is True
    assert res.normalized_cif == "B61688008"
    assert res.legal_form_hint == "Sociedad Limitada"


def test_nouclima_audit_case_flags_invalid_variant():
    valid_res = validate_spanish_cif("B08898785")
    invalid_res = validate_spanish_cif("B08892785")
    assert valid_res.is_valid is True
    assert invalid_res.is_valid is False
    assert invalid_res.reason.startswith("control_mismatch")


def test_company_candidate_drops_corrupted_cif():
    candidate = CompanyCandidate(
        branch_id="solfico",
        name="NOUCLIMA S.L.",
        cif="B08892785",
        postal_code="08800",
    )
    assert candidate.cif is None
    assert candidate.cif_is_valid is False


def test_rejects_personal_nif_and_empty():
    assert validate_spanish_cif("52218477J").is_valid is False
    assert validate_spanish_cif("").is_valid is False
    assert validate_spanish_cif(None).is_valid is False