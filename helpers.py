import os
import pandas as pd
import numpy as np

CLUSTER_MAP = {
    "andheri": "Andheri",
    "powai": "Powai",
    "thane": "Thane",
    "koramangala": "Koramangala",
    "whitefield": "Whitefield",
    "hsr layout": "HSR Layout",
    "hsr": "HSR Layout",
}

CATEGORY_MAP = {
    "dairy & bread": "Dairy & Bread",
    "dairy and bread": "Dairy & Bread",
    "fruits & vegetables": "Fruits & Vegetables",
    "fruits and vegetables": "Fruits & Vegetables",
    "fruits & veg": "Fruits & Vegetables",
    "snacks & beverages": "Snacks & Beverages",
    "snacks and beverages": "Snacks & Beverages",
    "personal care": "Personal Care",
    "household": "Household",
}

def standardize_text(series, mapping):
    return (
        series.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", " ", regex=True)
        .map(lambda x: mapping.get(x, x.title()))
    )

def assign_band(hour):
    if 6 <= hour < 11:
        return "Morning (06-11)"
    elif 11 <= hour < 16:
        return "Midday (11-16)"
    elif 16 <= hour < 21:
        return "Evening Peak (16-21)"
    else:
        return "Late Night (21-06)"

def save_kv(path, kv_dict):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for k, v in kv_dict.items():
            f.write(f"{k}={v}\n")

def load_kv(path):
    data = {}
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if "=" in line:
                    k, v = line.split("=", 1)
                    data[k.strip()] = v.strip()
    return data
