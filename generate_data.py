import os
import numpy as np
import pandas as pd

np.random.seed(42)
os.makedirs("data", exist_ok=True)

n_base = 9000
clusters = [
    ("Andheri", "Mumbai", [1, 2]),
    ("Powai", "Mumbai", [3, 4]),
    ("Thane", "Mumbai", [5, 6]),
    ("Koramangala", "Bengaluru", [7, 8]),
    ("Whitefield", "Bengaluru", [9, 10]),
    ("HSR Layout", "Bengaluru", [11, 12]),
]
categories = [
    "Dairy & Bread",
    "Fruits & Vegetables",
    "Snacks & Beverages",
    "Personal Care",
    "Household",
]

rows = []
start_date = pd.Timestamp("2026-11-01")
for i in range(1, n_base + 1):
    cl, city, stores = clusters[np.random.randint(0, len(clusters))]
    store_id = int(np.random.choice(stores))
    cat = np.random.choice(categories, p=[0.25, 0.25, 0.25, 0.13, 0.12])
    day_offset = int(np.random.randint(0, 28))
    hour = int(np.random.choice(
        list(range(6, 24)),
        p=[0.03, 0.04, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.08, 0.10, 0.11, 0.09, 0.06, 0.04, 0.03, 0.02]
    ))
    minute = int(np.random.randint(0, 60))
    ts = start_date + pd.Timedelta(days=day_offset, hours=hour, minutes=minute)
    items = int(np.random.randint(1, 8))
    dist = round(float(np.clip(np.random.normal(2.1, 0.7), 0.5, 5.5)), 2)
    is_peak = 1 if 16 <= hour < 21 else 0
    is_fv = 1 if cat == "Fruits & Vegetables" else 0
    riders = round(float(np.clip(1.6 - 0.85 * is_peak + np.random.normal(0, 0.2), 0.3, 2.5)), 2)

    cluster_penalty = 0.0
    if cl in ("Andheri", "Koramangala", "Whitefield") and is_peak:
        cluster_penalty = 1.6

    delivery_min = (
        4.2
        + 0.35 * items
        + 1.35 * dist
        + 2.1 * is_peak
        + 0.85 * is_fv
        + cluster_penalty
        + np.random.normal(0, 1.1)
    )
    delivery_min = round(float(max(3.0, delivery_min)), 1)

    rows.append({
        "order_id": i,
        "store_id": store_id,
        "cluster": cl,
        "city": city,
        "category": cat,
        "order_ts": ts.strftime("%Y-%m-%d %H:%M:%S"),
        "items": items,
        "distance_km": dist,
        "riders_per_open_order": riders,
        "delivery_min": delivery_min,
    })

df = pd.DataFrame(rows)

dup_sample = df.sample(60, random_state=42)
df = pd.concat([df, dup_sample], ignore_index=True)

df.loc[df.sample(frac=0.04, random_state=1).index, "cluster"] = " andheri "
df.loc[df.sample(frac=0.03, random_state=2).index, "cluster"] = "HSR"
df.loc[df.sample(frac=0.04, random_state=3).index, "category"] = "Fruits and Vegetables"
df.loc[df.sample(frac=0.03, random_state=4).index, "category"] = "fruits & veg"

df.loc[df.sample(45, random_state=5).index, "delivery_min"] = np.nan
df.loc[df.sample(15, random_state=6).index, "delivery_min"] = 125.0
df.loc[df.sample(12, random_state=7).index, "distance_km"] = 24.5

df.to_csv("data/orders_raw.csv", index=False)
print(f"Generated data/orders_raw.csv with {len(df)} rows.")
