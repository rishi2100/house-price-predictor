"""Trains the Mumbai model. Run once: python train_mumbai.py"""
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer, TransformedTargetRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

BASE = Path(__file__).resolve().parent
NUM = ["area", "bedroom_num", "bathroom_num"]
CAT = ["locality", "property_type", "furnished"]

df = pd.read_csv(BASE / "dataset" / "mumbai_train.csv")
# Remove repeats and implausible rows (the raw file has prices stuck at 2147483647)
df = df[NUM + CAT + ["price"]].drop_duplicates()
ppsf = df.price / df.area
df = df[df.price.lt(2_000_000_000) & df.area.between(150, 10000) & ppsf.between(2000, 150000)
        & df.bedroom_num.between(1, 6) & df.bathroom_num.between(1, 7)].copy()
common = df.locality.value_counts()
df.loc[~df.locality.isin(common[common >= 20].index), "locality"] = "Other"

X_train, X_test, y_train, y_test = train_test_split(df[NUM + CAT], df.price, test_size=0.2, random_state=42)
pipe = Pipeline([
    ("prep", ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"), CAT)], remainder="passthrough")),
    ("forest", RandomForestRegressor(n_estimators=60, min_samples_leaf=4, random_state=42, n_jobs=-1)),
])
# Learn the log of the price, because prices range from lakhs to many crores
model = TransformedTargetRegressor(pipe, func=np.log, inverse_func=np.exp).fit(X_train, y_train)

pred = model.predict(X_test)
metrics = {
    "rows": len(df),
    "median_error_percent": round(float(np.median(np.abs(pred - y_test) / y_test) * 100), 1),
    "mean_absolute_error_inr": int(mean_absolute_error(y_test, pred)),
    "r2": round(float(r2_score(y_test, pred)), 2),
}
print(metrics)

info = {
    "model": model,
    "metrics": metrics,
    "localities": sorted(df.locality.unique()),
    "types": sorted(df.property_type.unique()),
    "furnished": sorted(df.furnished.unique()),
    "median_by_locality": df.groupby("locality").price.median().astype(int).to_dict(),
}
(BASE / "models").mkdir(exist_ok=True)
joblib.dump(info, BASE / "models" / "mumbai_model.pkl", compress=3)
print("Saved models/mumbai_model.pkl")
