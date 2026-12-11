"""fed-watchers data explorer (local, read-only).

    streamlit run tools/explorer/app.py

Reads data/raw/fred/*.csv (series listed in data/DATA_DICTIONARY.md) and the data catch
(data/catch/observations.parquet, first_prints.parquet). Never writes to data/.
"""
import os
import sys

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import loader as L  # noqa: E402

st.set_page_config(page_title="fed-watchers data explorer", layout="wide")


@st.cache_data(show_spinner="Loading data/raw/fred and data/catch ...")
def load():
    long, skipped = L.load_all()
    return long, L.catalogue(long), skipped


long, cat, skipped = load()
labels = dict(zip(cat.key, cat.label))

st.sidebar.title("Series")
default = [k for k in ["PAYEMS | catch/observations", "CPILFESL | catch/observations"] if k in labels]
keys = st.sidebar.multiselect("Series (name and units)", list(cat.key), default=default,
                              format_func=lambda k: labels[k])

picks = []
for k in keys:
    row = cat[cat.key == k].iloc[0]
    with st.sidebar.expander(f"{row.series_id} ({row.source})", expanded=True):
        st.caption(f"{row['name']} [{row.units}], {row.frequency}, {row.start:%Y-%m-%d} to {row.end:%Y-%m-%d}")
        tr = st.selectbox("Transform", L.TRANSFORMS, key=f"t_{k}",
                          index=1 if row.series_id == "PAYEMS" else 3 if row.units.startswith("index") else 0)
        fvc = False
        has_first = ((cat.series_id == row.series_id) & (cat.source == L.SRC_FIRST)).any()
        if row.source == L.SRC_CURRENT and has_first:
            fvc = st.toggle("First print vs current", key=f"f_{k}")
        axis = st.radio("Axis", ["left", "right"], key=f"a_{k}", horizontal=True,
                        index=1 if (len(picks) == 1) else 0)
        picks.append(dict(series_id=row.series_id, source=row.source, transform=tr, first_vs_current=fvc, axis=axis))

lo = long.date.min().date()
hi = long.date.max().date()
st.sidebar.title("Window")
start, end = st.sidebar.slider("Date range", min_value=lo, max_value=hi,
                               value=(max(lo, pd.Timestamp("2015-01-01").date()), hi), format="YYYY-MM")
how_align = st.sidebar.radio("Frequency alignment", list(L.ALIGN), horizontal=True,
                             help="Transforms are computed at each series' native frequency, then aligned "
                                  "(last value in each month or week, weeks ending Friday).")

st.title("fed-watchers data explorer")
st.caption("Read-only view of data/raw/fred (series in DATA_DICTIONARY.md) and the data catch. "
           "First-print m/m and y/y changes use the prior values from the same vintage.")
if skipped:
    st.info("Skipped (git-ignored or missing): " + ", ".join(skipped))

if not picks:
    st.warning("Pick at least one series in the sidebar.")
    st.stop()

lines = L.build(long, picks, start, end, how_align)
if lines.empty:
    st.warning("No data for this selection and window.")
    st.stop()

fig = make_subplots(specs=[[{"secondary_y": True}]])
for lab, g in lines.groupby("label", sort=False):
    fig.add_trace(go.Scatter(x=g.date, y=g.value, name=lab + (" [R]" if g.axis.iloc[0] == "right" else ""),
                             mode="lines+markers" if len(g) < 60 else "lines", connectgaps=False),
                  secondary_y=g.axis.iloc[0] == "right")
left = sorted({p["transform"] for p in picks if p["axis"] == "left"})
right = sorted({p["transform"] for p in picks if p["axis"] == "right"})
fig.update_yaxes(title_text="Left: " + ", ".join(left) if left else None, secondary_y=False)
fig.update_yaxes(title_text="Right: " + ", ".join(right) if right else None, secondary_y=True, showgrid=False)
fig.update_layout(height=560, hovermode="x unified", legend=dict(orientation="h", y=-0.15),
                  margin=dict(l=10, r=10, t=30, b=10))
st.plotly_chart(fig, use_container_width=True)

wide = lines.pivot_table(index="date", columns="label", values="value", aggfunc="last").sort_index()
wide.index = wide.index.strftime("%Y-%m-%d")
st.subheader(f"Plotted data ({len(wide)} rows)")
st.dataframe(wide, use_container_width=True)
st.download_button("Download CSV", wide.to_csv().encode("utf-8"),
                   file_name=f"explorer_{start:%Y%m%d}_{end:%Y%m%d}.csv", mime="text/csv")
