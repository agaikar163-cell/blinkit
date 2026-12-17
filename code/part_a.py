import sys, os
sys.path.insert(0, os.path.abspath("."))
import pandas as pd
import numpy as np
from helpers import CLUSTER_MAP, CATEGORY_MAP, standardize_text, assign_band, save_kv

df = pd.read_csv("data/orders_raw.csv")
raw_rows = len(df)
df = df.drop_duplicates().copy()
rows_after_dedupe = len(df)
duplicate_rows = raw_rows - rows_after_dedupe

distinct_cluster_spellings_before = df["cluster"].nunique()
distinct_category_spellings_before = df["category"].nunique()
blank_delivery_min = int(df["delivery_min"].isna().sum())
impossible_delivery = int((df["delivery_min"] > 90).sum())
impossible_distance = int((df["distance_km"] > 10).sum())

valid_delivery = df.loc[df["delivery_min"].notna() & (df["delivery_min"] <= 90), "delivery_min"]
valid_distance = df.loc[df["distance_km"].notna() & (df["distance_km"] <= 10), "distance_km"]
median_valid_delivery = float(valid_delivery.median())
median_valid_distance = float(valid_distance.median())

df.loc[df["delivery_min"] > 90, "delivery_min"] = median_valid_delivery
df.loc[df["distance_km"] > 10, "distance_km"] = median_valid_distance

df["cluster"] = standardize_text(df["cluster"], CLUSTER_MAP)
df["category"] = standardize_text(df["category"], CATEGORY_MAP)
distinct_cluster_after = df["cluster"].nunique()
distinct_category_after = df["category"].nunique()

df = df.dropna(subset=["delivery_min"]).copy()
rows_clean = len(df)

df["order_ts"] = pd.to_datetime(df["order_ts"])
df["order_date"] = df["order_ts"].dt.date
df["order_hour"] = df["order_ts"].dt.hour
df["band"] = df["order_hour"].apply(assign_band)
df["on_time"] = (df["delivery_min"] <= 10.0).astype(int)
df["on_time_strict"] = (df["delivery_min"] < 10.0).astype(int)
df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
df["evening_peak"] = (df["band"] == "Evening Peak (16-21)").astype(int)

os.makedirs("data", exist_ok=True)
df.to_csv("data/orders_clean.csv", index=False)

results = {
    "raw_rows": raw_rows,
    "duplicate_rows": duplicate_rows,
    "rows_after_dedupe": rows_after_dedupe,
    "blank_delivery_min": blank_delivery_min,
    "impossible_delivery": impossible_delivery,
    "impossible_distance": impossible_distance,
    "median_valid_delivery": f"{median_valid_delivery:.4f}",
    "median_valid_distance": f"{median_valid_distance:.4f}",
    "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
    "distinct_cluster_after": distinct_cluster_after,
    "distinct_category_spellings_before": distinct_category_spellings_before,
    "distinct_category_after": distinct_category_after,
    "rows_clean": rows_clean,
    "distinct_order_dates": int(df["order_date"].nunique()),
    "orders_mumbai": int((df["city"] == "Mumbai").sum()),
    "orders_bengaluru": int((df["city"] == "Bengaluru").sum()),
    "on_time_pct": f"{df['on_time'].mean() * 100:.4f}",
    "on_time_pct_strict": f"{df['on_time_strict'].mean() * 100:.4f}",
    "mean_delivery_min": f"{df['delivery_min'].mean():.4f}",
    "median_delivery_min": f"{df['delivery_min'].median():.4f}",
    "evening_peak_orders": int(df["evening_peak"].sum()),
    "fruits_veg_orders": int(df["fruits_veg"].sum()),
}
save_kv("outputs/part_a_results.txt", results)
print("Part A complete.")
