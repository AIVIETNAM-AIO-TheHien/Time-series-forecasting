from pathlib import Path

import pandas as pd
import numpy as np
import json
from src.data_prep import build_features
from src.tune_hyperparams import tune_lgb

if __name__ == "__main__":
    print("=== TUNING LIGHTGBM PARAMETERS ===")
    # Load dữ liệu
    sales = pd.read_csv('data/raw/sales.csv', parse_dates=['Date'])
    feat = build_features(sales['Date'])
    feat['Revenue'] = sales['Revenue'].values
    NON_FEATURES = ['Date', 'Revenue', 'COGS']
    cols = [c for c in feat.columns if c not in NON_FEATURES]
    X = feat[cols].values.astype(float)
    y_rev = np.log1p(feat['Revenue'].values)
    dates = feat['Date']
    years = feat['year'].values
    w = np.full(len(years), 0.01)
    w[(years >= 2014) & (years <= 2018)] = 1.0
    
    best_params = tune_lgb(X, y_rev, w, dates, n_trials=30)
    
    # Lưu lại best_params
    out_path = Path("outputs/best_lgb_params.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f:
        json.dump(best_params, f, indent=4)
    print(f"Saved best params to {out_path}")
