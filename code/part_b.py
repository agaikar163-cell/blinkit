import sys, os
sys.path.insert(0, os.path.abspath("."))
import pandas as pd
import numpy as np
from scipy import stats
from helpers import save_kv

df = pd.read_csv("data/orders_clean.csv")
df["cell"] = df["cluster"] + " | " + df["band"]

cell_tbl = (
    df.groupby("cell", as_index=False)
    .agg(
        orders=("order_id", "count"),
        on_time_pct=("on_time", lambda s: s.mean() * 100),
        mean_delivery_min=("delivery_min", "mean"),
    )
)
cell_tbl = cell_tbl[cell_tbl["orders"] >= 150].sort_values("on_time_pct", ascending=True).reset_index(drop=True)
cell_tbl.to_csv("outputs/part_b_cell_table.csv", index=False)

band_tbl = (
    df.groupby("band", as_index=False)
    .agg(
        orders=("order_id", "count"),
        on_time_pct=("on_time", lambda s: s.mean() * 100),
        mean_delivery_min=("delivery_min", "mean"),
    )
)
band_tbl.to_csv("outputs/part_b_band_table.csv", index=False)

cat_tbl = df.groupby("category", as_index=False).agg(on_time_pct=("on_time", lambda s: s.mean() * 100)).sort_values("on_time_pct")
cl_tbl = df.groupby("cluster", as_index=False).agg(on_time_pct=("on_time", lambda s: s.mean() * 100)).sort_values("on_time_pct")

top3 = cell_tbl.head(3)
fourth = cell_tbl.iloc[3]
b_cells = set(top3["cell"])

g1_a = df.loc[~df["cell"].isin(b_cells), "delivery_min"].values
g1_b = df.loc[df["cell"].isin(b_cells), "delivery_min"].values
t1, p1_two = stats.ttest_ind(g1_a, g1_b, equal_var=False)
v1a, v1b = np.var(g1_a, ddof=1), np.var(g1_b, ddof=1)
n1a, n1b = len(g1_a), len(g1_b)
df1 = (v1a/n1a + v1b/n1b)**2 / ((v1a/n1a)**2/(n1a-1) + (v1b/n1b)**2/(n1b-1))
p1_one = p1_two / 2 if t1 < 0 else 1 - p1_two / 2

g2_a = df.loc[df["cluster"] == "Thane", "delivery_min"].values
g2_b = df.loc[df["cluster"] == "Powai", "delivery_min"].values
t2, p2_two = stats.ttest_ind(g2_a, g2_b, equal_var=False)
v2a, v2b = np.var(g2_a, ddof=1), np.var(g2_b, ddof=1)
n2a, n2b = len(g2_a), len(g2_b)
df2 = (v2a/n2a + v2b/n2b)**2 / ((v2a/n2a)**2/(n2a-1) + (v2b/n2b)**2/(n2b-1))
p2_one = p2_two / 2 if t2 < 0 else 1 - p2_two / 2

results = {
    "cells_with_150_or_more": len(cell_tbl),
    "bottleneck_orders": int(top3["orders"].sum()),
    "bottleneck_1": top3.iloc[0]["cell"],
    "bottleneck_1_on_time_pct": f"{top3.iloc[0]['on_time_pct']:.4f}",
    "bottleneck_2": top3.iloc[1]["cell"],
    "bottleneck_2_on_time_pct": f"{top3.iloc[1]['on_time_pct']:.4f}",
    "bottleneck_3": top3.iloc[2]["cell"],
    "bottleneck_3_on_time_pct": f"{top3.iloc[2]['on_time_pct']:.4f}",
    "fourth_lowest_cell": fourth["cell"],
    "fourth_lowest_on_time_pct": f"{fourth['on_time_pct']:.4f}",
    "lowest_band": band_tbl.sort_values("on_time_pct").iloc[0]["band"],
    "lowest_band_on_time_pct": f"{band_tbl['on_time_pct'].min():.4f}",
    "lowest_category": cat_tbl.iloc[0]["category"],
    "lowest_category_on_time_pct": f"{cat_tbl.iloc[0]['on_time_pct']:.4f}",
    "lowest_cluster": cl_tbl.iloc[0]["cluster"],
    "lowest_cluster_on_time_pct": f"{cl_tbl.iloc[0]['on_time_pct']:.4f}",
    "test1_mean_a": f"{g1_a.mean():.4f}",
    "test1_mean_b": f"{g1_b.mean():.4f}",
    "test1_t": f"{t1:.4f}",
    "test1_df": f"{df1:.2f}",
    "test1_p_one_tail": f"{p1_one:.6f}",
    "test1_reject_h0": str(p1_one < 0.05),
    "test2_mean_a": f"{g2_a.mean():.4f}",
    "test2_mean_b": f"{g2_b.mean():.4f}",
    "test2_t": f"{t2:.4f}",
    "test2_df": f"{df2:.2f}",
    "test2_p_one_tail": f"{p2_one:.6f}",
    "test2_reject_h0": str(p2_one < 0.05),
}
save_kv("outputs/part_b_results.txt", results)
print("Part B complete.")
