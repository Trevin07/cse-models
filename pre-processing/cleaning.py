"""
Merge SHARES.xlsx (CLOSING-PRICE, PE-RATIO, DIVIDEND, VOLUME, CAP sheets)
into a single long-format sheet, then forward-fill the low-frequency
metrics (PE_Ratio, Dividend, Volume, Cap) so every daily row has a value
usable for model training.

Fill method: LOCF (Last Observation Carried Forward), applied per Share,
FORWARD ONLY (never backward) to avoid look-ahead bias:
  - A quarterly/monthly reading is carried forward to every later date
    until the next reading replaces it (it was genuinely "the known
    value" during that period).
  - Dates BEFORE a share's very first reading are left as NaN — there is
    no legitimate historical value to use there, and back-filling would
    leak future information into the past.

Closing_Price is left untouched (it's already a genuine daily series).

Output columns:
  Date, Share, Closing_Price,
  PE_Ratio, PE_Ratio_was_filled,
  Dividend, Dividend_was_filled,
  Volume,   Volume_was_filled,
  Cap,      Cap_was_filled
"""

import pandas as pd
from functools import reduce

# ---- EDIT THESE TWO PATHS FOR YOUR MACHINE ----
SRC = "SHARES.xlsx"                          # path to your source file
OUT = ".data/CLEANED-SHARES-FILLED.xlsx"           # path to save the output
# ------------------------------------------------

SHEET_METRIC = {
    "CLOSING-PRICE": "Closing_Price",
    "PE-RATIO": "PE_Ratio",
    "DIVIDEND": "Dividend",
    "VOLUME": "Volume",
    "CAP": "Cap",
}

# Metrics that should be forward-filled (everything except price)
FILL_METRICS = ["PE_Ratio", "Dividend", "Volume", "Cap"]


def ticker(col: str) -> str:
    """Extract stable ticker prefix, e.g. 'AEL SL Equity  (R2)' -> 'AEL'.
    Needed because the (R1)/(L2)/etc. venue suffix is NOT consistent for
    the same company across sheets, so we must match on the ticker only."""
    return col.split(" SL Equity")[0].strip()


def load_long(xls: pd.ExcelFile, sheet: str, metric: str) -> pd.DataFrame:
    df = pd.read_excel(xls, sheet_name=sheet)
    df["Date"] = pd.to_datetime(df["Date"])
    share_cols = [c for c in df.columns if c != "Date"]

    long_df = df.melt(id_vars="Date", value_vars=share_cols,
                       var_name="RawShare", value_name=metric)
    long_df["Share"] = long_df["RawShare"].map(ticker)
    return long_df[["Date", "Share", metric]]


def main():
    xls = pd.ExcelFile(SRC)

    long_tables = [
        load_long(xls, sheet, metric) for sheet, metric in SHEET_METRIC.items()
    ]

    # Full outer join on (Date, Share) -> keeps every date/share combo
    # from every sheet; missing values stay NaN.
    merged = reduce(
        lambda left, right: pd.merge(left, right, on=["Date", "Share"], how="outer"),
        long_tables,
    )

    # Sort so ffill runs in correct chronological order within each share
    merged = merged.sort_values(["Share", "Date"]).reset_index(drop=True)

    # Forward-fill per share, forward only (no look-ahead bias).
    # groupby(...).ffill() carries the last known value forward within each
    # share and automatically leaves leading NaNs (before a share's first
    # ever reading) untouched.
    for metric in FILL_METRICS:
        was_missing = merged[metric].isna()
        merged[metric] = merged.groupby("Share")[metric].ffill()
        still_missing = merged[metric].isna()
        merged[f"{metric}_was_filled"] = was_missing & ~still_missing

    # Final column order
    ordered_cols = ["Date", "Share", "Closing_Price"]
    for metric in FILL_METRICS:
        ordered_cols += [metric, f"{metric}_was_filled"]
    merged = merged[ordered_cols]

    merged.to_excel(OUT, sheet_name="CLEANED-SHARES-FILLED", index=False)

    print("Saved:", OUT)
    print("Shape:", merged.shape)
    print(merged.head(10))
    print("\nFill summary (rows filled vs still-missing per metric):")
    for metric in FILL_METRICS:
        filled = merged[f"{metric}_was_filled"].sum()
        still_na = merged[metric].isna().sum()
        print(f"  {metric}: filled={filled}, still_missing(leading NaNs)={still_na}")


if __name__ == "__main__":
    main()