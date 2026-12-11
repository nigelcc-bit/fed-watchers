# Vendored copy of the chart-pack skill's house_charts.py (house chart style), so the
# weekly scheduled run does not depend on the skill being installed. Keep in sync by hand.
"""House chart library for chart-pack.

One function per method-mapped exhibit type. Every function takes tidy data,
a finding-style title, a subtitle (caveat), a source line and an output stem,
and writes <stem>.png and <stem>.svg. Use with matplotlib >= 3.5.

Design: cream background, orange accent, semantic red/green/blue, top/right
spines off, finding-style titles, source footnote. Starred (*) values are
approximate and must be flagged by the caller in the source line.
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

CREAM = "#FBF6EC"
ORANGE = "#E8762C"
DARK = "#2B2B2B"
GREY = "#8A8A8A"
RED = "#C0392B"
GREEN = "#2E7D4F"
BLUE = "#3B6EA5"
PURPLE = "#6B4E9B"
AMBER = "#D9A400"
SERIES = [ORANGE, BLUE, GREEN, PURPLE, RED, AMBER, DARK]

plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 200,
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titleweight": "bold",
    "axes.titlesize": 11,
    "axes.edgecolor": GREY,
    "axes.labelcolor": DARK,
    "xtick.color": DARK,
    "ytick.color": DARK,
    "svg.fonttype": "none",
})


def esc(s):
    """Escape dollar signs so matplotlib does not treat them as mathtext."""
    return s.replace("$", r"\$") if isinstance(s, str) else s


def _new(figsize=(8, 4.5)):
    fig, ax = plt.subplots(figsize=figsize)
    fig.patch.set_facecolor(CREAM)
    ax.set_facecolor(CREAM)
    ax.grid(alpha=0.25)
    ax.set_axisbelow(True)
    return fig, ax


def _finish(fig, ax, title, subtitle, source, stem, method):
    ax.set_title(esc(title), loc="left", color=DARK, fontsize=11, pad=16 if subtitle else 6)
    if subtitle:
        ax.text(0, 1.01, esc(subtitle), transform=ax.transAxes, fontsize=8.5, color=GREY, ha="left", va="bottom")
    foot = f"Method: {method}. Sources: {source}"
    fig.text(0.01, 0.01, esc(foot), fontsize=7, color=GREY, ha="left", va="bottom", wrap=True)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    os.makedirs(os.path.dirname(stem) or ".", exist_ok=True)
    fig.savefig(stem + ".png", facecolor=CREAM)
    fig.savefig(stem + ".svg", facecolor=CREAM)
    plt.close(fig)
    return [stem + ".png", stem + ".svg"]


# 1. Descriptive frequency / base rate
def base_rate_bars(labels, values, title, subtitle, source, stem, highlight=None,
                   value_fmt="{:.0f}%", ylabel=""):
    fig, ax = _new()
    colors = [ORANGE if (highlight and l in highlight) else BLUE for l in labels]
    bars = ax.bar(labels, values, color=colors)
    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height(), value_fmt.format(v),
                ha="center", va="bottom", fontsize=8, color=DARK)
    med = float(np.median(values))
    ax.axhline(med, color=GREY, ls="--", lw=1)
    ax.text(-0.45, med, f"median {value_fmt.format(med)}", color=GREY, fontsize=8, va="bottom", ha="left",
            bbox=dict(facecolor=CREAM, edgecolor="none", pad=1))
    ax.set_ylabel(ylabel)
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    return _finish(fig, ax, title, subtitle + f" (N = {len(values)})", source, stem, "descriptive frequency / base rate")


def histogram(values, title, subtitle, source, stem, bins=20, xlabel="", mark=None):
    fig, ax = _new()
    ax.hist(values, bins=bins, color=BLUE, edgecolor=CREAM)
    ax.axvline(np.median(values), color=GREY, ls="--", lw=1, label=f"median {np.median(values):.2f}")
    if mark is not None:
        ax.axvline(mark, color=ORANGE, lw=2, label=f"current {mark:.2f}")
    ax.set_xlabel(xlabel)
    ax.legend(frameon=False)
    return _finish(fig, ax, title, subtitle + f" (N = {len(values)})", source, stem, "descriptive frequency / distribution")


# 2. Event study
def event_study(t, paths, title, subtitle, source, stem, event_label="t = 0", band=None, ylabel="Indexed (t=0 = 100)"):
    """paths: dict name -> array aligned to t. band: (low, high) arrays for a shaded range."""
    fig, ax = _new()
    for i, (name, y) in enumerate(paths.items()):
        ax.plot(t, y, color=SERIES[i % len(SERIES)], lw=2 if i == 0 else 1.3, label=name)
    if band is not None:
        ax.fill_between(t, band[0], band[1], color=GREY, alpha=0.2, label="range")
    ax.axvline(0, color=DARK, lw=1)
    ax.text(0, ax.get_ylim()[1], " " + event_label, va="top", fontsize=8, color=DARK)
    ax.axhline(100, color=GREY, lw=0.8)
    ax.set_xlabel("Days from event")
    ax.set_ylabel(ylabel)
    ax.legend(frameon=False, fontsize=8)
    return _finish(fig, ax, title, subtitle, source, stem, "event study")


# 3. Conditional frequency
def conditional_bars(groups, categories, values, title, subtitle, source, stem, ylabel="Share of episodes (%)"):
    """values: 2-D list [group][category]."""
    fig, ax = _new()
    x = np.arange(len(categories))
    w = 0.8 / len(groups)
    for i, g in enumerate(groups):
        ax.bar(x + i * w - 0.4 + w / 2, values[i], w, label=g, color=SERIES[i % len(SERIES)])
    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.set_ylabel(ylabel)
    ax.legend(frameon=False, title="Conditioning on")
    return _finish(fig, ax, title, subtitle, source, stem, "conditional frequency")


def contingency_heatmap(row_labels, col_labels, matrix, title, subtitle, source, stem, fmt="{:.0f}%"):
    fig, ax = _new((6, 4.5))
    ax.grid(False)
    m = np.array(matrix, dtype=float)
    im = ax.imshow(m, cmap="Oranges")
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            ax.text(j, i, fmt.format(m[i, j]), ha="center", va="center",
                    color="white" if m[i, j] > m.max() * 0.6 else DARK, fontsize=10)
    ax.set_xticks(range(len(col_labels)))
    ax.set_xticklabels(col_labels)
    ax.set_yticks(range(len(row_labels)))
    ax.set_yticklabels(row_labels)
    fig.colorbar(im, ax=ax, shrink=0.8)
    return _finish(fig, ax, title, subtitle, source, stem, "conditional frequency / contingency")


# 4. Time-series level vs rate of change
def level_and_growth(periods, level, growth, title, subtitle, source, stem, level_label="Level", growth_label="Growth (%)"):
    fig, ax = _new()
    ax.bar(periods, level, color=BLUE, alpha=0.8, label=level_label)
    ax.set_ylabel(level_label)
    ax2 = ax.twinx()
    ax2.plot(periods, growth, color=ORANGE, lw=2, marker="o", label=growth_label)
    ax2.set_ylabel(growth_label, color=ORANGE)
    ax2.spines["top"].set_visible(False)
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, frameon=True, facecolor=CREAM, edgecolor=GREY, framealpha=0.95, loc="upper left")
    return _finish(fig, ax, title, subtitle, source, stem, "time-series trend / second derivative")


def line_chart(x, series, title, subtitle, source, stem, ylabel="", shade=None):
    """series: dict name -> y. shade: list of (start, end) x ranges to shade (e.g. recessions)."""
    fig, ax = _new()
    for i, (name, y) in enumerate(series.items()):
        ax.plot(x, y, color=SERIES[i % len(SERIES)], lw=1.8, label=name)
    for s, e in (shade or []):
        ax.axvspan(s, e, color=GREY, alpha=0.15)
    ax.set_ylabel(ylabel)
    if len(series) > 1:
        ax.legend(frameon=False)
    return _finish(fig, ax, title, subtitle, source, stem, "time series")


# 5. Cross-sectional ranking
def ranking_bars(names, values, title, subtitle, source, stem, log=False, baseline=None, xlabel=""):
    order = np.argsort(values)
    names = [names[i] for i in order]
    values = [values[i] for i in order]
    fig, ax = _new((8, max(3, 0.3 * len(names) + 1.5)))
    colors = [GREEN if v >= (baseline or 0) else RED for v in values] if baseline is not None else [BLUE] * len(values)
    ax.barh(names, values, color=colors)
    if log:
        ax.set_xscale("log")
    if baseline is not None:
        ax.axvline(baseline, color=DARK, lw=1)
    ax.set_xlabel(xlabel)
    return _finish(fig, ax, title, subtitle, source, stem, "cross-sectional ranking")


# 6. Bivariate positioning (judgment unless both axes are measured)
def quadrant_scatter(x, y, labels, title, subtitle, source, stem, xlabel, ylabel, x_split=None, y_split=None,
                     quadrant_names=None, judgment=True):
    fig, ax = _new((7, 5.5))
    ax.scatter(x, y, s=50, color=ORANGE, edgecolor=DARK, zorder=3)
    for xi, yi, l in zip(x, y, labels):
        ax.annotate(l, (xi, yi), textcoords="offset points", xytext=(5, 4), fontsize=8)
    xs = np.median(x) if x_split is None else x_split
    ys = np.median(y) if y_split is None else y_split
    ax.axvline(xs, color=GREY, ls="--", lw=1)
    ax.axhline(ys, color=GREY, ls="--", lw=1)
    if quadrant_names:
        xl, xh = ax.get_xlim()
        yl, yh = ax.get_ylim()
        pos = [(xh, yh, "right", "top"), (xl, yh, "left", "top"), (xl, yl, "left", "bottom"), (xh, yl, "right", "bottom")]
        for (px, py, ha, va), q in zip(pos, quadrant_names):
            ax.text(px, py, q, ha=ha, va=va, fontsize=8, color=GREY, style="italic")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    method = "bivariate positioning (JUDGMENT, not measurement)" if judgment else "bivariate positioning (measured)"
    return _finish(fig, ax, title, subtitle, source, stem, method)


# 7. Lead-lag ordering
def lead_lag(signals, lags, title, subtitle, source, stem, unit="months"):
    """lags: negative = leads the event, positive = lags it."""
    order = np.argsort(lags)
    signals = [signals[i] for i in order]
    lags = [lags[i] for i in order]
    fig, ax = _new((8, max(3, 0.35 * len(signals) + 1.5)))
    ax.barh(signals, lags, color=[GREEN if l < 0 else RED for l in lags])
    ax.axvline(0, color=DARK, lw=1.2)
    ax.set_xlabel(f"Lead (-) / lag (+) versus event, {unit}")
    return _finish(fig, ax, title, subtitle, source, stem, "lead-lag ordering")


# 8. Supply-demand projection
def supply_demand(periods, supply, demand, title, subtitle, source, stem, unit=""):
    fig, ax = _new()
    ax.bar(periods, supply, color=BLUE, alpha=0.8, label="Supply")
    ax.plot(periods, demand, color=ORANGE, lw=2.2, marker="o", label="Demand")
    gap = np.array(demand) - np.array(supply)
    cross = np.where(np.diff(np.sign(gap)) != 0)[0]
    for c in cross:
        ax.axvline(c + 0.5, color=RED, ls="--", lw=1)
        ax.text(c + 0.5, ax.get_ylim()[1], " crossover", va="top", fontsize=8, color=RED)
    ax.set_ylabel(unit)
    ax.legend(frameon=False)
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    return _finish(fig, ax, title, subtitle, source, stem, "supply-demand projection")


# 9. Multi-criteria scorecard (judgment)
def scorecard_heatmap(candidates, criteria, scores, title, subtitle, source, stem, weights=None):
    s = np.array(scores, dtype=float)
    w = np.ones(len(criteria)) / len(criteria) if weights is None else np.array(weights) / np.sum(weights)
    comp = s @ w
    order = np.argsort(-comp)
    s, comp = s[order], comp[order]
    candidates = [candidates[i] for i in order]
    full = np.column_stack([s, comp])
    cols = list(criteria) + ["Composite"]
    fig, ax = _new((max(6, 0.9 * len(cols) + 2), max(3, 0.4 * len(candidates) + 1.5)))
    ax.grid(False)
    ax.imshow(full, cmap="RdYlGn", aspect="auto", vmin=np.nanmin(s), vmax=np.nanmax(s))
    for i in range(full.shape[0]):
        for j in range(full.shape[1]):
            ax.text(j, i, f"{full[i, j]:.1f}", ha="center", va="center", fontsize=8,
                    fontweight="bold" if j == len(cols) - 1 else "normal")
    ax.set_xticks(range(len(cols)))
    ax.set_xticklabels(cols, rotation=30, ha="right")
    ax.set_yticks(range(len(candidates)))
    ax.set_yticklabels(candidates)
    ax.axvline(len(cols) - 1.5, color=DARK, lw=2)
    return _finish(fig, ax, title, subtitle, source, stem, "multi-criteria scorecard (JUDGMENT, not measurement)")


# 10. Correlation / co-movement
def correlation_heatmap(names, corr, title, subtitle, source, stem):
    c = np.array(corr, dtype=float)
    fig, ax = _new((6.5, 5.5))
    ax.grid(False)
    im = ax.imshow(c, cmap="RdBu_r", vmin=-1, vmax=1)
    for i in range(len(names)):
        for j in range(len(names)):
            ax.text(j, i, f"{c[i, j]:.2f}", ha="center", va="center", fontsize=7,
                    color="white" if abs(c[i, j]) > 0.6 else DARK)
    ax.set_xticks(range(len(names)))
    ax.set_xticklabels(names, rotation=45, ha="right")
    ax.set_yticks(range(len(names)))
    ax.set_yticklabels(names)
    fig.colorbar(im, ax=ax, shrink=0.8)
    return _finish(fig, ax, title, subtitle, source, stem, "correlation")


def rolling_corr(x, corr_series, title, subtitle, source, stem, window_label=""):
    """corr_series: dict pair-name -> rolling correlation array."""
    fig, ax = _new()
    for i, (name, y) in enumerate(corr_series.items()):
        ax.plot(x, y, color=SERIES[i % len(SERIES)], lw=1.6, label=name)
    ax.axhline(0, color=DARK, lw=0.8)
    ax.set_ylim(-1, 1)
    ax.set_ylabel(f"Rolling correlation {window_label}")
    ax.legend(frameon=False)
    return _finish(fig, ax, title, subtitle, source, stem, "rolling correlation / co-movement")


def write_charts_md(path, exhibits, header_title, as_of, integrity_note):
    """exhibits: list of dicts with keys n, title, file (relative path without extension), method, source,
    takeaway, csv (optional). Writes a GitHub-friendly markdown index."""
    lines = [f"# {header_title}", "", f"As of {as_of}.", "", f"> **Data integrity:** {integrity_note}", ""]
    lines += ["| # | Finding | Method |", "|---|---|---|"]
    for e in exhibits:
        lines.append(f"| {e['n']} | [{e['title']}](#exhibit-{e['n']}) | {e['method']} |")
    lines.append("")
    for e in exhibits:
        lines += [f"## Exhibit {e['n']}", "", f"**{e['title']}**", "",
                  f"![Exhibit {e['n']}: {e['title']}]({e['file']}.svg)", "",
                  f"- **Takeaway:** {e['takeaway']}", f"- **Method:** {e['method']}", f"- **Sources:** {e['source']}"]
        if e.get("csv"):
            lines.append(f"- **Data:** [{os.path.basename(e['csv'])}]({e['csv']})")
        lines.append("")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path
