CREATE TABLE IF NOT EXISTS ng_cash_budget_gdp_annual (
    metric_code     TEXT NOT NULL,
    metric_name     TEXT NOT NULL,
    year            INT NOT NULL,
    pct_gdp         NUMERIC(8, 4) NOT NULL,
    is_preliminary  BOOLEAN NOT NULL DEFAULT FALSE,
    PRIMARY KEY (metric_code, year)