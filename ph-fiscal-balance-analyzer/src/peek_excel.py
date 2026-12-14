from pathlib import Path
import pandas as pd

raw_dir = Path(__file__).resolve().parent.parent / "data" / "raw"
xlsx_files = list(raw_dir.glob("*.xlsx"))

if not xlsx_files:
    raise FileNotFoundError(
        f"No .xlsx file found in {raw_dir}. Move your downloaded Excel file there first."
    )

file_path = xlsx_files[0]
print("Reading file:", file_path.name)

excel_file = pd.ExcelFile(file_path)
print("Sheet names:", excel_file.sheet_names)

df = pd.read_excel(file_path, sheet_name=excel_file.sheet_names[0], header=None)
print(df.head(25).to_string())