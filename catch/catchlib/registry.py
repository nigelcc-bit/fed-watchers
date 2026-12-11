"""Release registry: one YAML per release in catch/registry/."""
import os

import yaml

CATCH_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRY_DIR = os.path.join(CATCH_DIR, "registry")

REQUIRED = ["id", "name", "agency", "fred_series", "fred_release_id", "frequency", "units",
            "default_transform", "surprise_unit", "tier", "visibility"]
TRANSFORMS = {"level", "mom_change", "mom_pct", "yoy_pct"}
FREQUENCIES = {"monthly", "weekly"}


class RegistryError(ValueError):
    pass


def validate(entry, fname="?"):
    missing = [k for k in REQUIRED if k not in entry]
    if missing:
        raise RegistryError(f"{fname}: missing fields {missing}")
    if entry["default_transform"] not in TRANSFORMS:
        raise RegistryError(f"{fname}: default_transform must be one of {sorted(TRANSFORMS)}")
    if entry["frequency"] not in FREQUENCIES:
        raise RegistryError(f"{fname}: frequency must be one of {sorted(FREQUENCIES)}")
    if entry["tier"] != 1:
        raise RegistryError(f"{fname}: tier must be 1 in registry v1")
    if entry["visibility"] not in ("public", "local"):
        raise RegistryError(f"{fname}: visibility must be public or local")
    if (entry["fred_series"] is None) != (entry["fred_release_id"] is None):
        raise RegistryError(f"{fname}: fred_series and fred_release_id must both be set or both null")
    if entry["fred_series"] is None and not entry.get("schedule_rule"):
        raise RegistryError(f"{fname}: a non-FRED release needs a schedule_rule")
    t = entry.get("typical_time_et")
    if t is not None and not (isinstance(t, str) and len(t) == 5 and t[2] == ":"):
        raise RegistryError(f"{fname}: typical_time_et must be a quoted 'HH:MM' string")
    if os.path.splitext(os.path.basename(fname))[0] not in (entry["id"], "?"):
        raise RegistryError(f"{fname}: file name must match id {entry['id']}")
    return entry


def load(registry_dir=REGISTRY_DIR):
    out = {}
    for f in sorted(os.listdir(registry_dir)):
        if not f.endswith(".yaml"):
            continue
        path = os.path.join(registry_dir, f)
        with open(path, encoding="utf-8") as fh:
            entry = validate(yaml.safe_load(fh), path)
        if entry["id"] in out:
            raise RegistryError(f"duplicate id {entry['id']}")
        out[entry["id"]] = entry
    return out


def fred_entries(reg):
    return {k: v for k, v in reg.items() if v["fred_series"]}
