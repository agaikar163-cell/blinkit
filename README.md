# Blinkit

Quick-commerce delivery time and on-time SLA analysis across Mumbai and Bengaluru.

## How to Run (From Repository Root)
1. `python generate_data.py`
2. `python code/part_a.py`
3. `python code/part_b.py`
4. `python code/part_c.py`

*(The `data/` directory is excluded from the repository because `generate_data.py` reproduces it deterministically.)*

## Key Findings Snapshot
- **Clean orders:** 8971 across 28 days (Mumbai: 4483, Bengaluru: 4488)
- **Overall On-Time Rate (<= 10 min):** 53.2382% (Strict < 10 min: 51.8671%)
- **Top 3 Bottlenecks:** Whitefield | Evening Peak (16-21) (6.5811%), Koramangala | Evening Peak (16-21) (7.5734%), Andheri | Evening Peak (16-21) (8.5220%)
- **Top 3 Fixes by Minutes Saved:** evening_peak_capacity (11855.4098 min), shorter_radius_0_5km (6036.0359 min), fruits_veg_picking (1950.9500 min)
