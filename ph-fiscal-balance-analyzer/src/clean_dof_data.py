from pathlib import Path
import re
import pandas as pd

project_root = Path(__file__).resolve().parent.parent
raw_dir = project_root / "data" / "raw"
processed_dir = project_root / "data" / "processed"
processed_dir.mkdir(parents=True, exist_ok=True)

xlsx_files = list(raw_dir.glob("*.xlsx"))
if not xlsx_files:
    raise FileNotFoundError(f"No .xlsx file found in {raw_dir}")

file_path = xlsx_files[0]
raw_df = pd.read_excel(file_path, sheet_name="Table 62.Revenue and Tax Effort", header=None)

# Row 4 holds 'Particulars' and years (1986..2024); rows 5..11 hold the fiscal series
header_row = raw_df.iloc[4]
data_slice = raw_df.iloc[5:12].copy()

# Map column index -> integer year (e.g. 1986, ..., 2024)
year_cols = {}
for col_idx, val in header_row.items():
    if col_idx == 0 or pd.isna(val):
        continue
    try:
        yr = int(float(val))
        if 1900 <= yr <= 2100:
            year_cols[col_idx] = yr
    except (ValueError, TypeError):
        continue

keep_cols = [0] + list(year_cols.keys())
sub = data_slice[keep_cols].copy()
sub.rename(columns={0: "raw_metric", **year_cols}, inplace=True)

# Clean metric labels and strip trailing footnote numbers like "2/"
def clean_label(text: str) -> tuple[str, str]:
    s = re.sub(r"\s+", " ", str(text).strip())
    s_clean = re.sub(r"\d+/$", "", s).strip()
    code = re.sub(r"[^a-z0-9]+", "_", s_clean.lower()).strip("_")
    return code, s_clean

codes_and_names = sub["raw_metric"].apply(clean_label)
sub["metric_code"] = [x[0] for x in codes_and_names]
sub["metric_name"] = [x[1] for x in codes_and_names]

long_df = sub.melt(
    id_vars=["metric_code", "metric_name"],
    value_vars=list(year_cols.values()),
    var_name="year",
    value_name="pct_gdp",
)

long_df["year"] = long_df["year"].astype(int)
long_df["pct_gdp"] = pd.to_numeric(long_df["pct_gdp"], errors="coerce")
long_df = long_df.dropna(subset=["pct_gdp"]).sort_values(["metric_code", "year"]).reset_index(drop=True)

# Flag 2024 as preliminary per note on row 0 col 39
long_df["is_preliminary"] = long_df["year"] == 2024

out_path = processed_dir / "ng_cash_budget_gdp_annual.csv"
long_df.to_csv(out_path, index=False)

print(f"Saved {len(long_df)} clean rows to {out_path}")
print(long_df.head(10).to_string(index=False))