import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(2026) # seed = reproducible
n = 500

df = pd.DataFrame({
    "batch_id": np.arange(1, n + 1), 
    "date": pd.date_range("2026-07-01", periods = n, freq = "8h"), 
    "product_code": rng.choice(["P1", "P2", "P3", "P4"], n, p = [0.35, 0.30, 0.20, 0.15]), 
    "line": rng.choice(["L1", "L2"], n), 
    "raw_material_lot": rng.choice(["R20", "R21", "R22", "R23", "R24", "R25"], n), 
})

# --- measurements, with planted problems ---

# viscosity: normal around 1500 cP; line L2 runs ~40 cP high (problem 3)
visc_base = rng.normal(1500, 60, n)
line_effect = np.where(df["line"] == "L2", 40, 0)
df["viscosity_cP"] = (visc_base + line_effect).round(0)

# solids %: normal, no problem planted (a "control" column)
df["solids_pct"] = rng.normal(45, 1.0, n).round(1)

# hits: poisson; base rate 0.5, P3 formula adds 0.9 (problem 1), lot R23 adds 0.8 (problem 2)
lam = (0.5
       + np.where(df["product_code"] == "P3", 0.9, 0)
       + np.where(df["raw_material_lot"] == "R23", 0.8, 0))
df["hits"] = rng.poisson(lam)

# cycle time: ~8 hr base + 1.5 hr per hit (each hit = retest + adjustment)
df["cycle_time_hr"] = (rng.normal(8, 0.6, n) + 1.5 * df["hits"]).round(1)

# --- make it messy (like real SAP exports) ---

# allow text in the viscosity column (needed for the typo below)
df["viscosity_cP"] = df["viscosity_cP"].astype(object)

# 10 batches where viscosity wasn't recorded
missing_rows = rng.choice(n, 10, replace=False)
df.loc[missing_rows, "viscosity_cP"] = np.nan

# one value typed with units, as text
df.loc[42, "viscosity_cP"] = "1520 cP"

# 2 duplicate rows (a batch got entered twice)
dupes = df.iloc[[100, 250]]
df = pd.concat([df, dupes], ignore_index=True)

# --- save ---
out = Path(__file__).parent / "data" / "batches_raw.csv"
df.to_csv(out, index=False)
print("saved:", out, df.shape)