"""Optional specialist cross-check: same fixation ratios, different event times."""
import numpy as np
import pytest
from moran import Moran, PRESETS

egt = pytest.importorskip('egttools')

@pytest.mark.parametrize('matrix', list(PRESETS.values()))
@pytest.mark.parametrize('beta', [0.0, 0.1, 0.2])
def test_specialist_fixation(matrix, beta):
    process = egt.analytical.StochDynamics(2, np.array(matrix, dtype=float), 20)
    expected = process.fixation_probability(0, 1, beta)
    assert Moran(20, matrix, beta).fixation() == pytest.approx(expected, abs=1e-12)
