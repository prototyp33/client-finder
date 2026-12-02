from __future__ import annotations

import re
from typing import Literal

from pydantic import BaseModel, Field, field_validator

CONTROL_LETTERS = "JABCDEFGHI"
CIF_PATTERN = re.compile(r"^([ABCDEFGHJKLMNPQRSUVW])(\d{7})([0-9A-J])$")
# En la norma clásica: A, B, E, H -> dígito; K, P, Q, S -> letra; C, D, F, G, J, N, R, U, V, W -> ambos
DIGIT_ONLY_PREFIXES = set("ABEH")
LETTER_ONLY_PREFIXES = set("KPQS")


class CifValidationResult(BaseModel):
    raw_value: str
    normalized_cif: str | None = None
    is_valid: bool
    entity_prefix: str | None = None
    legal_form_hint: str | None = None
    reason: str


def _compute_control_digit(seven_digits: str) -> int:
    even_sum = sum(int(seven_digits[i]) for i in (1, 3, 5))
    odd_sum = 0
    for i in (0, 2, 4, 6):
        doubled = int(seven_digits[i]) * 2
        odd_sum += (doubled // 10) + (doubled % 10)
    total = even_sum + odd_sum
    units = total % 10
    return (10 - units) % 10


def validate_spanish_cif(value: str | None) -> CifValidationResult:
    if not value or not value.strip():
        return CifValidationResult(
            raw_value=value or "",
            is_valid=False,
            reason="empty_or_missing",
        )

    cleaned = re.sub(r"[\s\-._]", "", value.strip().upper())
    match = CIF_PATTERN.match(cleaned)
    if not match:
        return CifValidationResult(
            raw_value=value,
            is_valid=False,
            reason="invalid_format_or_not_legal_entity_cif",
        )

    prefix, digits, provided_control = match.groups()
    expected_digit = _compute_control_digit(digits)
    expected_letter = CONTROL_LETTERS[expected_digit]

    if prefix in DIGIT_ONLY_PREFIXES:
        valid_control = provided_control == str(expected_digit)
    elif prefix in LETTER_ONLY_PREFIXES:
        valid_control = provided_control == expected_letter
    else:
        valid_control = provided_control in {str(expected_digit), expected_letter}

    if not valid_control:
        return CifValidationResult(
            raw_value=value,
            normalized_cif=cleaned,
            is_valid=False,
            entity_prefix=prefix,
            reason=f"control_mismatch_expected_{expected_digit}_or_{expected_letter}",
        )

    legal_form_map: dict[str, str] = {
        "A": "Sociedad Anonima",
        "B": "Sociedad Limitada",
        "E": "Comunidad de Bienes",
        "G": "Asociacion",
        "H": "Comunidad de Propietarios",
        "J": "Sociedad Civil",
    }

    return CifValidationResult(
        raw_value=value,
        normalized_cif=cleaned,
        is_valid=True,
        entity_prefix=prefix,
        legal_form_hint=legal_form_map.get(prefix, "Entidad Juridica"),
        reason="valid",
    )


class CompanyCandidate(BaseModel):
    branch_id: Literal["solfico", "5sentits"]
    name: str = Field(min_length=2)
    cif: str | None = None
    cif_is_valid: bool = False
    postal_code: str | None = None

    @field_validator("cif")
    @classmethod
    def normalize_and_flag_cif(cls, v: str | None) -> str | None:
        if v is None:
            return None
        res = validate_spanish_cif(v)
        return res.normalized_cif if res.is_valid else None

    def model_post_init(self, __context: object) -> None:
        if self.cif is not None:
            self.cif_is_valid = validate_spanish_cif(self.cif).is_valid