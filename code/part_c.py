import sys, os
sys.path.insert(0, os.path.abspath("."))
import pandas as pd
import numpy as np
from scipy import stats
from helpers import save_kv

df = pd.read_csv("data/orders_clean.csv")
y = df["delivery_min"].values
n = len(y)

corr_riders_peak = float(df["riders_per_open_order"].corr(df["evening_peak"]))
corr_items_dist = float(df["items"].corr(df["distance_km"]))

def fit_ols(X_df, y_vec):
    cols = ["intercept"] + list(X_df.columns)
    X = np.column_stack([np.ones(len(y_vec)), X_df.values])
    beta, _, _, _ = np.linalg.lstsq(X, y_vec, rcond=None)
    y_hat = X @ beta
    resid = y_vec - y_hat
    ss_res = float(np.sum(resid**2))
    ss_tot = float(np.sum((y_vec - y_vec.mean())**2))
    r2 = 1.0 - ss_res / ss_tot
    dof = len(y_vec) - X.shape[1]
    sigma2 = ss_res / dof
    cov = sigma2 * np.linalg.inv(X.T @ X)
    se = np.sqrt(np.diag(cov))
    t_vals = beta / se
    p_vals = 2 * (1 - stats.t.cdf(np.abs(t_vals), dof))
    return cols, beta, se, t_vals, p_vals, r2, resid

cols_f, beta_f, se_f, t_f, p_f, r2_f, _ = fit_ols(
    df[["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]], y
)
full_map = dict(zip(cols_f, beta_f))

cols, beta, se, t_vals, p_vals, r2, resid = fit_ols(
    df[["items", "distance_km", "evening_peak", "fruits_veg"]], y
)
reg_df = pd.DataFrame({
    "term": cols,
    "coef": beta,
    "std_err": se,
    "t": t_vals,
    "p_value": p_vals,
})
reg_df.to_csv("outputs/part_c_regression.csv", index=False)
coef_map = dict(zip(cols, beta))

df["resid"] = resid
cl_resid = df.groupby("cluster")["resid"].mean().sort_values(ascending=False)
flagged = [cl for cl, v in cl_resid.items() if v > 0.5]

fixes = sorted([
    ("evening_peak_capacity", coef_map["evening_peak"] * int(df["evening_peak"].sum())),
    ("fruits_veg_picking", coef_map["fruits_veg"] * int(df["fruits_veg"].sum())),
    ("shorter_radius_0_5km", coef_map["distance_km"] * 0.5 * n),
], key=lambda x: x[1], reverse=True)

results = {
    "model_n": n,
    "corr_riders_evening_peak": f"{corr_riders_peak:.4f}",
    "corr_items_distance": f"{corr_items_dist:.4f}",
    "full_model_r2": f"{r2_f:.4f}",
    "full_model_coef_riders": f"{full_map['riders_per_open_order']:.4f}",
    "full_model_coef_evening_peak": f"{full_map['evening_peak']:.4f}",
    "model_r2": f"{r2:.4f}",
    "coef_intercept": f"{coef_map['intercept']:.4f}",
    "coef_items": f"{coef_map['items']:.4f}",
    "coef_distance_km": f"{coef_map['distance_km']:.4f}",
    "coef_evening_peak": f"{coef_map['evening_peak']:.4f}",
    "coef_fruits_veg": f"{coef_map['fruits_veg']:.4f}",
    "fix_rank_1": fixes[0][0],
    "fix_rank_1_minutes_saved": f"{fixes[0][1]:.4f}",
    "fix_rank_2": fixes[1][0],
    "fix_rank_2_minutes_saved": f"{fixes[1][1]:.4f}",
    "fix_rank_3": fixes[2][0],
    "fix_rank_3_minutes_saved": f"{fixes[2][1]:.4f}",
    "clusters_flagged_residual_gt_0_5": ", ".join(flagged) if flagged else "none",
    "top_residual_cluster": cl_resid.index[0],
    "top_residual_cluster_mean": f"{cl_resid.iloc[0]:.4f}",
}
save_kv("outputs/part_c_results.txt", results)
print("Part C complete.")
