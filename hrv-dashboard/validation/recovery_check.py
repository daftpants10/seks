"""Recovery check: does dfa_alpha return the alpha a synthetic series was built with?

1. cd hrv-dashboard/validation && npm install generate-fractal-signal dfa-variability
2. node generate_synthetic.js        (writes synthetic.json: 4 alphas x 200 series x 150 beats)
3. python recovery_check.py          (run from hrv-dashboard/validation)
"""
import json, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from analysis.dfa import dfa_alpha

data = json.load(open(Path(__file__).with_name("synthetic.json")))
by_target = {}
for row in data:
    by_target.setdefault(row["target"], []).append((dfa_alpha(row["series"]), row["js_alpha1"]))

print("target  ours mean (SD)   fractality mean (SD)   r")
ours_all, js_all = [], []
for target, pairs in by_target.items():
    ours = np.array([p[0] for p in pairs]); js = np.array([p[1] for p in pairs], dtype=float)
    ours_all += list(ours); js_all += list(js)
    print(f"{target:.2f}    {ours.mean():.3f} ({ours.std(ddof=1):.3f})    {js.mean():.3f} ({js.std(ddof=1):.3f})    {np.corrcoef(ours, js)[0, 1]:.3f}")
diff = np.array(ours_all) - np.array(js_all)
print(f"agreement: mean diff {diff.mean():.4f}, SD {diff.std(ddof=1):.4f}, r {np.corrcoef(ours_all, js_all)[0, 1]:.4f}")
