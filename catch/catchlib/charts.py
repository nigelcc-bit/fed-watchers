"""Weekly chart pack for the catch (house style via the vendored house_charts)."""
import os

import numpy as np
import pandas as pd

from . import house_charts as hc
from .compute import read_consensus, transform_actual
from .registry import CATCH_DIR
from .store import latest

CHART_DIR = os.path.join(CATCH_DIR, "charts")


def _series_view(store, sid):
    obs = store.read("observations")
    return latest(obs[obs.series_id == sid], ["series_id", "period"]).set_index("period")["value"].sort_index()


def surprise_grid(col, stem):
    """Exhibit 1: last 12 releases per series, surprise bars where a manual consensus exists."""
    fp = col.store.read("first_prints")
    su = latest(col.store.read("surprises"), ["release_date", "series_id"])
    ids = list(col.reg)
    fig, axes = hc.plt.subplots(2, 5, figsize=(14, 6.2))
    fig.patch.set_facecolor(hc.CREAM)
    rows = []
    n_with = 0
    for ax, sid in zip(axes.ravel(), ids):
        e = col.reg[sid]
        ax.set_facecolor(hc.CREAM)
        ax.grid(alpha=0.25)
        f = fp[fp.series_id == sid].sort_values(["release_date", "period"]).drop_duplicates("release_date", keep="last").tail(12)
        labels, vals, colors = [], [], []
        for r in f.itertuples():
            a = transform_actual(e, r.value, r.prior_value, r.prior12_value)
            s = su[(su.release_date == r.release_date) & (su.series_id == sid)]
            sv = float(s.surprise.iloc[0]) if len(s) else np.nan
            rows.append({"series_id": sid, "release_date": r.release_date, "period": r.period, "actual": a,
                         "consensus": float(s.consensus.iloc[0]) if len(s) else np.nan, "surprise": sv,
                         "unit": e["surprise_unit"]})
            labels.append(r.release_date[2:7] if e["frequency"] == "monthly" else r.release_date[5:])
            vals.append(sv)
            colors.append(hc.GREY if np.isnan(sv) else (hc.ORANGE if sv > 0 else hc.BLUE))
        x = np.arange(len(labels))
        v = np.nan_to_num(np.array(vals, dtype=float), nan=0.0)
        ax.bar(x, v, color=colors)
        for xi, sv in zip(x, vals):
            if np.isnan(sv):
                ax.plot(xi, 0, marker="o", mfc="none", mec=hc.GREY, ms=4)
        n_with += int(np.sum(~np.isnan(np.array(vals, dtype=float))))
        ax.axhline(0, color=hc.GREY, lw=0.8)
        last = rows[-1]["actual"] if f.shape[0] else np.nan
        nd = int(e.get("actual_round", 1))
        ax.set_title(f"{sid}\nlatest {last:,.{nd}f} ({e['surprise_unit']})" if not np.isnan(last) else f"{sid}\nno prints",
                     fontsize=8, loc="left")
        ax.set_xticks(x)
        ax.set_xticklabels(labels, rotation=90, fontsize=6)
        ax.tick_params(axis="y", labelsize=7)
    title = "Surprise vs consensus, last 12 releases per series"
    sub = (f"Bars = actual minus manual consensus ({n_with} of {len(rows)} releases have one); "
           "hollow circles = no consensus entered")
    fig.suptitle(title, x=0.01, ha="left", fontweight="bold", fontsize=11, color=hc.DARK)
    fig.text(0.01, 0.925, sub, fontsize=8.5, color=hc.GREY)
    fig.text(0.01, 0.01, "Method: first print (ALFRED / ISM page) minus consensus.csv. Sources: FRED/ALFRED, ISM, "
             "manual consensus entries.", fontsize=7, color=hc.GREY)
    fig.tight_layout(rect=(0, 0.04, 1, 0.91))
    os.makedirs(os.path.dirname(stem), exist_ok=True)
    fig.savefig(stem + ".png", facecolor=hc.CREAM)
    fig.savefig(stem + ".svg", facecolor=hc.CREAM)
    hc.plt.close(fig)
    pd.DataFrame(rows).to_csv(stem + ".csv", index=False)
    return n_with, len(rows)


def payrolls_first_vs_current(col, stem, months=36):
    """Exhibit 2: payrolls m/m change, first print vs current vintage."""
    fp = col.store.read("first_prints")
    f = fp[fp.series_id == "PAYEMS"].sort_values("period").tail(months)
    cur = _series_view(col.store, "PAYEMS")
    curd = cur.diff()
    df = pd.DataFrame({"period": f.period.values,
                       "first_print_mom_k": (f.value - f.prior_value).values,
                       "current_mom_k": curd.reindex(f.period).values})
    df["revision_k"] = df.current_mom_k - df.first_print_mom_k
    df.to_csv(stem + ".csv", index=False)
    fig, ax = hc._new((9, 4.5))
    x = np.arange(len(df))
    ax.bar(x, df.current_mom_k, color=hc.BLUE, alpha=0.75, label="Current vintage (m/m change, thousands)")
    ax.plot(x, df.first_print_mom_k, color=hc.ORANGE, marker="o", ms=3.5, lw=1.4, label="First print (m/m change, thousands)")
    ax.axhline(0, color=hc.GREY, lw=0.8)
    ax.set_xticks(x[::3])
    ax.set_xticklabels([p[:7] for p in df.period[::3]], rotation=45, ha="right")
    ax.set_ylabel("Thousands of jobs, m/m change")
    ax.legend(frameon=False, loc="upper right")
    mean_rev = df.revision_k.mean()
    hc._finish(fig, ax, "Payrolls: first print vs current value",
               f"Last {len(df)} months; mean revision from first print to today {mean_rev:+.0f}k (recent months not yet fully revised)",
               "FRED PAYEMS (current), ALFRED PAYEMS first vintages", stem,
               "first print vs latest vintage")
    return df


def payrolls_vs_core_cpi(col, stem, months=120):
    """Exhibit 3: payrolls m/m change (bars, left) vs core CPI y/y % (line, right)."""
    pay = _series_view(col.store, "PAYEMS").diff()
    cpi = _series_view(col.store, "CPILFESL")
    yoy = 100 * (cpi / cpi.shift(12) - 1)
    yoy.index = cpi.index
    # y/y needs exactly 12 months back; recompute by date to survive gaps (e.g. Oct 2025)
    ix = pd.to_datetime(cpi.index)
    s = pd.Series(cpi.values, index=ix)
    yoy = 100 * (s / s.reindex(ix - pd.DateOffset(months=12)).values - 1)
    df = pd.DataFrame({"payrolls_mom_k": pay.values}, index=pd.to_datetime(pay.index)).join(
        pd.DataFrame({"core_cpi_yoy_pct": yoy.values}, index=ix), how="outer").tail(months)
    df.index.name = "period"
    df.to_csv(stem + ".csv")
    fig, ax = hc._new((9, 4.5))
    x = np.arange(len(df))
    ax.bar(x, df.payrolls_mom_k, color=hc.BLUE, alpha=0.8, label="Payrolls: m/m change, thousands (left, PAYEMS)")
    ax.set_ylabel("Payrolls m/m change (thousands)")
    ax.axhline(0, color=hc.GREY, lw=0.8)
    ax2 = ax.twinx()
    ax2.plot(x, df.core_cpi_yoy_pct, color=hc.ORANGE, lw=2, marker="o", ms=2.5,
             label="Core CPI: y/y %, from index (right, CPILFESL)")
    ax2.set_ylabel("Core CPI y/y (%)", color=hc.ORANGE)
    ax2.spines["top"].set_visible(False)
    step = max(1, len(df) // 10)
    ax.set_xticks(x[::step])
    ax.set_xticklabels([d.strftime("%Y-%m") for d in df.index[::step]], rotation=45, ha="right")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, frameon=True, facecolor=hc.CREAM, edgecolor=hc.GREY, framealpha=0.95, loc="upper left",
              fontsize=7.5)
    ax.set_ylim(-600, 1100)
    last = df.dropna().iloc[-1] if len(df.dropna()) else None
    sub = "Current vintages; payrolls axis clipped at -600k/+1,100k"
    if last is not None:
        sub += f"; latest {df.dropna().index[-1]:%b %Y}: {last.payrolls_mom_k:+.0f}k, core {last.core_cpi_yoy_pct:.1f}% y/y"
    gaps = [d.strftime("%b %Y") for d, v in df.core_cpi_yoy_pct.items() if pd.isna(v)]
    src = "FRED PAYEMS, CPILFESL"
    if gaps:
        src += f". Core CPI y/y missing for {', '.join(gaps)}: the index or its value 12 months earlier is absent on FRED"
    hc._finish(fig, ax, "Payrolls m/m change vs core CPI y/y", sub, src, stem,
               "dual-axis time series; transforms labelled on each axis")
    return df


def write_charts(col):
    os.makedirs(CHART_DIR, exist_ok=True)
    s1 = os.path.join(CHART_DIR, "ex1_surprises")
    s2 = os.path.join(CHART_DIR, "ex2_payrolls_first_vs_current")
    s3 = os.path.join(CHART_DIR, "ex3_payrolls_vs_core_cpi")
    n_with, n_all = surprise_grid(col, s1)
    d2 = payrolls_first_vs_current(col, s2)
    d3 = payrolls_vs_core_cpi(col, s3)
    rev = d2.revision_k.dropna()
    ex = [
        {"n": 1, "title": "Surprise vs consensus, last 12 releases per series", "file": "charts/ex1_surprises",
         "method": "first print minus manual consensus", "source": "FRED/ALFRED, ISM page, catch/consensus/consensus.csv",
         "takeaway": f"{n_with} of {n_all} recent releases have a consensus entry; bars fill in as consensus.csv is kept up.",
         "csv": "charts/ex1_surprises.csv"},
        {"n": 2, "title": "Payrolls: first print vs current value", "file": "charts/ex2_payrolls_first_vs_current",
         "method": "first print vs latest vintage", "source": "FRED PAYEMS, ALFRED PAYEMS",
         "takeaway": (f"Over the last {len(d2)} months the current m/m change differs from the first print by "
                      f"{rev.mean():+.0f}k on average (mean absolute {rev.abs().mean():.0f}k)." if len(rev) else "No data."),
         "csv": "charts/ex2_payrolls_first_vs_current.csv"},
        {"n": 3, "title": "Payrolls m/m change vs core CPI y/y", "file": "charts/ex3_payrolls_vs_core_cpi",
         "method": "dual-axis time series (left: payrolls m/m change, thousands; right: core CPI y/y %)",
         "source": "FRED PAYEMS, CPILFESL",
         "takeaway": "Transforms are labelled on each axis: payrolls are a monthly change in thousands, core CPI a "
                     "12-month % change computed from the index.", "csv": "charts/ex3_payrolls_vs_core_cpi.csv"},
    ]
    hc.write_charts_md(os.path.join(CATCH_DIR, "CHARTS.md"), ex, "Data catch charts", col.today.isoformat(),
                       "All values come from the stored catch tables (FRED/ALFRED current and first vintages). "
                       "Consensus is manual only; licensed pack consensus is never charted here.")
