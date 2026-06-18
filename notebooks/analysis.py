"""
Supply Chain Delay Analysis
Author: Rafael Cruz-Camacho
Dataset: DataCo Smart Supply Chain (Kaggle)

Run this script from the project root:
    python notebooks/analysis.py

Output:
    data/clean/supply_chain_clean.csv  --> import into Tableau Public
    Reports printed to console
"""

import pandas as pd
import os

# ── Paths ────────────────────────────────────────────────────
RAW_DIR   = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
CLEAN_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'clean')

# Find the CSV in data/raw (works whatever Kaggle names it)
csv_files = [f for f in os.listdir(RAW_DIR) if f.endswith('.csv')]
if not csv_files:
    raise FileNotFoundError(
        "No CSV found in data/raw/. "
        "Download the dataset from Kaggle and place it there."
    )

raw_path = os.path.join(RAW_DIR, csv_files[0])
print(f"Loading: {raw_path}\n")

# ── Load ─────────────────────────────────────────────────────
df = pd.read_csv(raw_path, encoding='latin-1')
print(f"Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"\nColumns:\n{list(df.columns)}\n")

# ── Standardize column names ──────────────────────────────────
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# ── Key columns we need (DataCo dataset names) ────────────────
# Adjust these if your CSV has slightly different names
SCHEDULED_COL = 'days_for_shipment_(scheduled)'
REAL_COL      = 'days_for_shipping_(real)'
STATUS_COL    = 'delivery_status'
CATEGORY_COL  = 'category_name'
SHIP_MODE_COL = 'shipping_mode'
ORDER_DATE    = 'order_date_(dateorders)'
SALES_COL     = 'sales'
REGION_COL    = 'order_region'

# ── Check required columns exist ─────────────────────────────
available = df.columns.tolist()
required  = [SCHEDULED_COL, REAL_COL, STATUS_COL, SHIP_MODE_COL, CATEGORY_COL]
missing   = [c for c in required if c not in available]
if missing:
    print(f"⚠️  Could not find columns: {missing}")
    print("Available columns:", available)
    print("\nTry updating the column name variables at the top of this script.")
    exit(1)

# ── Clean ─────────────────────────────────────────────────────
# Drop rows missing critical fields
df = df.dropna(subset=[SCHEDULED_COL, REAL_COL, STATUS_COL])

# Create delay flag: actual days > scheduled days = late
df['is_late'] = (df[REAL_COL] > df[SCHEDULED_COL]).astype(int)

# Delay gap in days (positive = late, negative = early)
df['delay_days'] = df[REAL_COL] - df[SCHEDULED_COL]

# Parse order date if available
if ORDER_DATE in df.columns:
    df['order_date'] = pd.to_datetime(df[ORDER_DATE], errors='coerce')
    df['order_month'] = df['order_date'].dt.to_period('M').astype(str)

print("=== CLEANING DONE ===\n")

# ── Analysis 1: Overall delay rate ───────────────────────────
total     = len(df)
late      = df['is_late'].sum()
late_pct  = late / total * 100
print(f"Total shipments analyzed : {total:,}")
print(f"Late shipments           : {late:,}  ({late_pct:.1f}%)\n")

# ── Analysis 2: Delay rate by shipping mode ───────────────────
print("=== Delay Rate by Shipping Mode ===")
mode_summary = (
    df.groupby(SHIP_MODE_COL)['is_late']
    .agg(total_orders='count', late_orders='sum')
    .assign(delay_rate_pct=lambda x: (x['late_orders'] / x['total_orders'] * 100).round(1))
    .sort_values('delay_rate_pct', ascending=False)
)
print(mode_summary.to_string())
print()

# ── Analysis 3: Delay rate by product category ───────────────
print("=== Top 10 Categories by Delay Rate ===")
cat_summary = (
    df.groupby(CATEGORY_COL)['is_late']
    .agg(total_orders='count', late_orders='sum')
    .assign(delay_rate_pct=lambda x: (x['late_orders'] / x['total_orders'] * 100).round(1))
    .sort_values('delay_rate_pct', ascending=False)
    .head(10)
)
print(cat_summary.to_string())
print()

# ── Analysis 4: Delay rate by region ─────────────────────────
if REGION_COL in df.columns:
    print("=== Delay Rate by Region ===")
    region_summary = (
        df.groupby(REGION_COL)['is_late']
        .agg(total_orders='count', late_orders='sum')
        .assign(delay_rate_pct=lambda x: (x['late_orders'] / x['total_orders'] * 100).round(1))
        .sort_values('delay_rate_pct', ascending=False)
    )
    print(region_summary.to_string())
    print()

# ── Analysis 5: Average delay days by shipping mode ──────────
print("=== Avg Delay Days by Shipping Mode (late only) ===")
avg_delay = (
    df[df['is_late'] == 1]
    .groupby(SHIP_MODE_COL)['delay_days']
    .mean()
    .round(1)
    .sort_values(ascending=False)
)
print(avg_delay.to_string())
print()

# ── Export for Tableau ────────────────────────────────────────
# Keep only the columns Tableau needs (cleaner file)
keep_cols = [
    SHIP_MODE_COL, CATEGORY_COL, STATUS_COL,
    SCHEDULED_COL, REAL_COL,
    'is_late', 'delay_days',
]
if REGION_COL in df.columns:
    keep_cols.append(REGION_COL)
if SALES_COL in df.columns:
    keep_cols.append(SALES_COL)
if 'order_month' in df.columns:
    keep_cols.append('order_month')

clean_df = df[[c for c in keep_cols if c in df.columns]].copy()

out_path = os.path.join(CLEAN_DIR, 'supply_chain_clean.csv')
clean_df.to_csv(out_path, index=False)
print(f"✅ Clean data exported → {out_path}")
print(f"   Rows: {len(clean_df):,}   Columns: {len(clean_df.columns)}")
print("\nNext step: Open Tableau Public and connect to that CSV file.")
