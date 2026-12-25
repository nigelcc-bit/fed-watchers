"""False-alarm rate of the fat-tail fit on simulated data with no effect (common.t_fit and common.t_sign_test).

Two faults were fixed on 25 Dec 2026: t_fit left out the information factor (nu + 3) / (nu + 1), and its p-value assumed every day
has the same spread. The first test checks the formula on textbook data. The second uses real FOMC-day rate moves and real misses
with random signs, where the factor alone still gave about 15% false alarms."""
import importlib.util
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")
stats = pytest.importorskip("scipy.stats")
pytest.importorskip("statsmodels")
pd = pytest.importorskip("pandas")

STUDY = Path(__file__).resolve().parents[1] / "domestic/quantitative/2026-12-hike-and-equities"
RUNS, N, LIMIT = 300, 190, 0.08   # 5% nominal; 0.08 is about 2.4 simulation standard errors above it


@pytest.fixture(scope="module")
def common():
    spec = importlib.util.spec_from_file_location("fw_common_size", STUDY / "run/common.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_formula_on_textbook_data(common):
    new, old = [], []
    for seed in range(RUNS):
        rng = np.random.default_rng(seed)
        y, x = rng.standard_t(3, N), rng.standard_normal((N, 1))
        fit = common.t_fit(y, x, iters=40)
        p = 2 * stats.t.sf(abs(fit["b"][1] / fit["se"][1]), N - 2)
        z_old = abs(fit["b"][1] / fit["se"][1]) * ((fit["nu"] + 3) / (fit["nu"] + 1)) ** 0.5
        new.append(p < 0.05)
        old.append(2 * stats.t.sf(z_old, N - 2) < 0.05)
    assert np.mean(new) <= LIMIT
    assert np.mean(old) > LIMIT, "the old formula should still fail here; if it passes, this test has lost its teeth"


def test_sign_test_on_fomc_days(common):
    panel = pd.read_csv(STUDY / "outputs/fomc_event_panel.csv", parse_dates=["date"]).set_index("date")
    d = panel.loc["2003-01-02":].dropna(subset=["r_spx", "dreal", "dbe"])
    x, n = d[["dreal", "dbe"]].values, len(d)
    z = np.column_stack([np.ones(n), x.sum(axis=1)])
    fitted = z @ np.linalg.lstsq(z, d.r_spx.values, rcond=None)[0]
    miss, hits = d.r_spx.values - fitted, []
    for seed in range(RUNS):
        y = fitted + np.random.default_rng(seed).choice([-1.0, 1.0], n) * miss
        hits.append(common.t_sign_test(y, x, [0, 1, -1], flips=499, seed=seed, iters=40)["p"] < 0.05)
    assert np.mean(hits) <= LIMIT
