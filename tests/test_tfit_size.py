"""False-positive rate of the tail-audit t-fit (common.t_fit) on simulated data with no effect.

Known fault (25 Dec 2026): t_fit reports the EM "complete data" covariance and leaves out the t-regression information
factor (nu + 3) / (nu + 1), so its standard errors are about 18% too small at nu = 3 and a nominal 5% test rejects about
12% of the time. The formula is not changed here because published labels depend on it; see REVISIONS.md in
domestic/quantitative/2026-12-hike-and-equities. When t_fit is fixed the strict xfail below turns into a failure: remove the
marker then, and drop the factor from the second test."""
import importlib.util
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
stats = pytest.importorskip("scipy.stats")
pytest.importorskip("statsmodels")
pytest.importorskip("pandas")

COMMON = Path(__file__).resolve().parents[1] / "domestic/quantitative/2026-12-hike-and-equities/run/common.py"
RUNS, N, LIMIT = 300, 190, 0.08   # 5% nominal; 0.08 is about 2.4 simulation standard errors above it


@pytest.fixture(scope="module")
def rates():
    spec = importlib.util.spec_from_file_location("fw_common_size", COMMON)
    common = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(common)
    reported, corrected = [], []
    for seed in range(RUNS):
        rng = np.random.default_rng(seed)
        fit = common.t_fit(rng.standard_t(3, N), rng.standard_normal((N, 1)), iters=40)
        z = abs(fit["b"][1] / fit["se"][1])
        factor = ((fit["nu"] + 3) / (fit["nu"] + 1)) ** 0.5
        reported.append(2 * stats.t.sf(z, N - 2) < 0.05)
        corrected.append(2 * stats.t.sf(z / factor, N - 2) < 0.05)
    return float(np.mean(reported)), float(np.mean(corrected))


@pytest.mark.xfail(strict=True, reason="t_fit omits the (nu+3)/(nu+1) information factor; its p-values are too small")
def test_reported_p_values_have_the_right_size(rates):
    assert rates[0] <= LIMIT, f"rejects {rates[0]:.3f} of no-effect samples at a nominal 0.05"


def test_information_factor_restores_the_size(rates):
    assert rates[1] <= LIMIT, f"rejects {rates[1]:.3f} of no-effect samples at a nominal 0.05 after the factor"
