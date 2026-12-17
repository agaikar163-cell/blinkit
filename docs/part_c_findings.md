# Blinkit — Part C Findings

## Final OLS Model (n = 8971, R² = 0.7024)
Dropped `riders_per_open_order` due to multicollinearity with `evening_peak` (r = -0.9060).

## Ranked Fixes (Estimated Minutes Saved)
1. evening_peak_capacity: 11855.4098 min
2. shorter_radius_0_5km: 6036.0359 min
3. fruits_veg_picking: 1950.9500 min

Flagged clusters (mean residual > +0.5 min): none (highest: Koramangala at 0.3616 min).
