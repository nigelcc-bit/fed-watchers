"""Append-only Parquet store in data/catch/.

Rows are only ever added. Existing rows are never changed or dropped; a
correction is a new row, and readers take the latest row per key with
`latest()`. `Store.append` re-reads the file after writing and fails if the
old rows are not an unchanged prefix of the new file.
"""
import os

import pandas as pd

CATCH_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_DIR = os.path.dirname(CATCH_DIR)
DEFAULT_DATA_DIR = os.path.join(REPO_DIR, "data", "catch")

S, F, I = "string", "float64", "Int64"
SCHEMAS = {
    "releases": {"release_id": I, "series_id": S, "release_date": S, "release_time_et": S,
                 "reference_period": S, "source": S, "time_basis": S, "recorded_at": S},
    "observations": {"series_id": S, "period": S, "value": F, "vintage_date": S, "source": S,
                     "recorded_at": S},
    "first_prints": {"series_id": S, "period": S, "value": F, "prior_value": F, "prior12_value": F,
                     "release_date": S, "fetched_at": S, "source": S},
    "revisions": {"series_id": S, "period": S, "old_value": F, "new_value": F, "detected_at": S,
                  "vintage_date": S},
    "reactions": {"release_date": S, "series_id": S, "d2y_bp": F, "d10y_bp": F, "dreal10_bp": F,
                  "dbe10_bp": F, "spx_pct": F, "status": S, "recorded_at": S},
    "surprises": {"release_date": S, "series_id": S, "reference_period": S, "actual": F, "consensus": F,
                  "surprise": F, "surprise_z": F, "consensus_source": S, "recorded_at": S},
    "run_log": {"run_at": S, "mode": S, "releases_seen": I, "new_prints": I, "revisions": I,
                "reactions_filled": I, "failures": S, "notes": S},
}


class AppendOnlyError(RuntimeError):
    pass


def conform(table, df):
    cols = SCHEMAS[table]
    df = df.copy()
    for c in cols:
        if c not in df.columns:
            df[c] = pd.NA
    df = df[list(cols)]
    for c, t in cols.items():
        if t == S:
            df[c] = df[c].astype("object").where(df[c].notna(), None).astype(S)
        elif t == F:
            df[c] = pd.to_numeric(df[c], errors="coerce").astype(F)
        else:
            df[c] = pd.to_numeric(df[c], errors="coerce").astype(I)
    return df.reset_index(drop=True)


class Store:
    def __init__(self, data_dir=None):
        self.data_dir = data_dir or os.environ.get("CATCH_DATA_DIR") or DEFAULT_DATA_DIR
        os.makedirs(self.data_dir, exist_ok=True)

    def path(self, table):
        return os.path.join(self.data_dir, f"{table}.parquet")

    def read(self, table):
        p = self.path(table)
        if not os.path.exists(p):
            return conform(table, pd.DataFrame())
        return conform(table, pd.read_parquet(p))

    def append(self, table, rows):
        """Append rows. Returns the number of rows added."""
        new = conform(table, pd.DataFrame(rows) if not isinstance(rows, pd.DataFrame) else rows)
        if new.empty:
            return 0
        old = self.read(table)
        out = pd.concat([old, new], ignore_index=True) if len(old) else new
        p = self.path(table)
        tmp = p + ".tmp"
        out.to_parquet(tmp, index=False)
        os.replace(tmp, p)
        check = self.read(table)
        if len(check) != len(old) + len(new) or not check.iloc[: len(old)].equals(old):
            raise AppendOnlyError(f"{table}: stored rows changed during append")
        return len(new)

    def ensure_all(self):
        for t in SCHEMAS:
            if not os.path.exists(self.path(t)):
                conform(t, pd.DataFrame()).to_parquet(self.path(t), index=False)


def latest(df, keys):
    """Latest row per key (file order is time order)."""
    if df.empty:
        return df
    return df.drop_duplicates(keys, keep="last").reset_index(drop=True)
