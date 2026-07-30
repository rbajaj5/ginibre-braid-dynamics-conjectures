import math

import pytest

from src.tail_winding_bounds import (
    borel_cantelli_classification,
    coordinate_maximal_bound,
    partial_probability_mass,
)


def test_coordinate_maximal_bound() -> None:
    assert coordinate_maximal_bound((100.0, 100.0, 100.0), 20.0) == 0.75
    expected = math.pi**2 / 50.0
    assert coordinate_maximal_bound((math.pi**2 / 6.0,) * 3, 5.0) == pytest.approx(
        expected
    )


def test_probability_bound_is_clipped() -> None:
    assert coordinate_maximal_bound((10.0,), 1.0) == 1.0


def test_borel_cantelli_gate_requires_infinite_series_fact() -> None:
    prefix = [1.0 / index for index in range(1, 100)]
    assert borel_cantelli_classification(prefix) == "probability_zero_if_complete_sum"
    assert (
        borel_cantelli_classification(prefix, infinite_series_known=True)
        == "probability_one_under_independence"
    )
    assert partial_probability_mass((0.25, 0.5)) == 0.75


@pytest.mark.parametrize(
    ("variances", "threshold"),
    [((-1.0,), 1.0), ((1.0,), 0.0), ((), 1.0)],
)
def test_invalid_maximal_inputs(
    variances: tuple[float, ...],
    threshold: float,
) -> None:
    with pytest.raises(ValueError):
        coordinate_maximal_bound(variances, threshold)
