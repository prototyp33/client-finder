from datetime import datetime, timedelta, timezone

import pytest

from workers.public_traction import PublicTractionError, fetch_catalunya_contracts
from workers.scoring_engine import SignalInput, VerticalPrior, WeightConfig, compute_lead_score

SAMPLE_WEIGHTS = {
    "trigger_event": WeightConfig(feature_key="trigger_event", max_weight=22.0, decay_lambda=0.01),
    "graph_distance": WeightConfig(feature_key="graph_distance", max_weight=20.0, decay_lambda=0.0),
    "vertical_woe": WeightConfig(feature_key="vertical_woe", max_weight=18.0, decay_lambda=0.0),
    "estimated_size": WeightConfig(feature_key="estimated_size", max_weight=12.0, decay_lambda=0.0),
    "company_age": WeightConfig(feature_key="company_age", max_weight=10.0, decay_lambda=0.0),
    "digital_maturity": WeightConfig(feature_key="digital_maturity", max_weight=8.0, decay_lambda=0.0),
    "public_traction": WeightConfig(feature_key="public_traction", max_weight=6.0, decay_lambda=0.002),
    "accessibility": WeightConfig(feature_key="accessibility", max_weight=4.0, decay_lambda=0.0),
}

SAMPLE_PRIORS = {
    "ingenieria_industria_tecnico": VerticalPrior(
        vertical_key="ingenieria_industria_tecnico", is_vetoed=False, base_points=15.0
    ),
    "rebu_cripto_dropshipping": VerticalPrior(
        vertical_key="rebu_cripto_dropshipping", is_vetoed=True, base_points=0.0
    ),
}


def test_scoring_cribilles_profile_with_decay():
    now = datetime(2026, 12, 2, tzinfo=timezone.utc)
    entity = {
        "network_role": "prospect",
        "cif": "B61688008",
        "vertical_key": "ingenieria_industria_tecnico",
        "founded_year": 1998,
        "estimated_size": "medium_10_40",
        "digital_maturity": "clasica_modernizable",
        "contact_phone": "936688209",
    }
    fresh_signal = [SignalInput(signal_type="borme_incumplimiento_cuentas", detected_at=now)]
    old_signal = [SignalInput(signal_type="borme_incumplimiento_cuentas", detected_at=now - timedelta(days=69))]

    res_fresh = compute_lead_score(entity, fresh_signal, 2, SAMPLE_WEIGHTS, SAMPLE_PRIORS, now=now)
    res_old = compute_lead_score(entity, old_signal, 2, SAMPLE_WEIGHTS, SAMPLE_PRIORS, now=now)

    assert res_fresh.is_vetoed is False
    assert res_fresh.score_total == 83.0  # 22 + 12 + 15 + 12 + 10 + 8 + 0 + 4
    # A los ~69 días (semivida de lambda=0.01), el trigger cae aproximadamente a la mitad (~11 pts)
    assert res_old.score_breakdown["trigger_event"] == pytest.approx(11.03, abs=0.1)
    assert res_old.score_total < res_fresh.score_total


def test_scoring_veto_returns_zero():
    entity = {"network_role": "prospect", "vertical_key": "rebu_cripto_dropshipping"}
    res = compute_lead_score(entity, [], 1, SAMPLE_WEIGHTS, SAMPLE_PRIORS)
    assert res.is_vetoed is True
    assert res.score_total == 0.0


def test_public_traction_rejects_invalid_cif():
    with pytest.raises(PublicTractionError):
        fetch_catalunya_contracts("B08892785")  # Variante corrupta de Nouclima