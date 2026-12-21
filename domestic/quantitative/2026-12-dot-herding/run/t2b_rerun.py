"""POST-HOC check for deviation D4. The pre-registration says T2b uses the same 2,000 bootstrap draws as T2a;
run/analysis.py used 500 for T2b. This reruns T2b with 2,000 draws (seed 7), reusing analysis.py's T2 functions
unchanged, and writes outputs/t2b_rerun_2000.json. The original T2b result in results.json and tests.csv is untouched."""
import json, types
from pathlib import Path
ST = Path(__file__).resolve().parents[1]
src = (ST / "run/analysis.py").read_text()
# execute only the setup and T2 helper definitions (everything before the T2 loop), not the full study
head = src.split("decm = sorted(")[0]
ns = {"__file__": str(ST / "run/analysis.py")}; exec(compile(head, "analysis_head", "exec"), ns)
allm = sorted(ns["ind"].meeting.unique())
z = ns["t2_frame"](allm); ratio, _ = ns["lomo"](z); bs = ns["boot"](z, 2000)
import numpy as np
orig = json.load(open(ST / "outputs/results.json"))["T2b"]
out = dict(test="T2b rerun, 2,000 draws (D4 check)", n_obs=len(z), pooled_ratio=ratio, B=int(len(bs)),
           boot_ci90=[float(np.quantile(bs, .05)), float(np.quantile(bs, .95))], p=float(np.mean(bs >= 1)),
           original=dict(B=orig["B"], boot_ci90=orig["boot_ci90"], p=orig["p"], pooled_ratio=orig["pooled_ratio"]))
json.dump(out, open(ST / "outputs/t2b_rerun_2000.json", "w"), indent=1); print(out)
