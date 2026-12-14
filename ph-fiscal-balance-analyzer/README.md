# Philippines Fiscal Balance Analyzer (1986–2024)

An institutional-style fiscal dashboard tracking the Philippines' National Government cash budget as a **% of GDP** from **1986 to 2024**, backed by PostgreSQL and visualized in Power BI.

## Data Source
- **Source:** Department of Finance (DOF) Statistical Bulletin (Table 62)
- **Coverage:** Annual data from **1986 to 2024** (% of GDP)

## Key Metrics (Dashboard Snapshot)
- **2024 Revenue Effort:** `16.71%` of GDP
- **2024 Total Expenditure:** `22.41%` of GDP
- **2024 Fiscal Balance:** `-5.70%` of GDP
- **Peak Deficit (2021):** `-8.60%` of GDP

## Tech Stack & Workflow
- **Data Cleaning:** Python scripts (`src/`)
- **Database Layer:** PostgreSQL (`public.vw_fiscal_balance_annual` and SQL analysis scripts in `sql/`)
- **Visualization:** Power BI Desktop (KPI cards + Line and Clustered Column combo chart sorted chronologically by `year`)

## Key Implementation Details
- **Percentage Formatting:** Kept `% of GDP` columns as `Decimal number` and applied custom format string `0.00"%"` in Power BI so values display accurately without multiplying by 100.
- **Chronological Axis:** Configured the combo chart's `year` axis in ascending chronological order (`1986`–`2024`) with markers on the fiscal balance line.