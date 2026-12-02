"""
House Price Predictor - Flask app
Model: sklearn LinearRegression (mini_project_1.pkl)
Run:   python app.py   ->  http://127.0.0.1:5000
"""
import logging
import pickle
from pathlib import Path

import pandas as pd
from flask import Flask, jsonify, render_template, request

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "mini_project_1.pkl"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("house-price-app")

app = Flask(__name__)

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

FEATURES = list(model.feature_names_in_)
log.info("Model loaded. Features: %s", FEATURES)

# City model lo number ga undi. Mapping telisthe fill cheyandi:
# CITY_MAP = {0: "Seattle", 1: "Bellevue", 2: "Kent"}
CITY_MAP: dict[int, str] = {
    0: "Algona", 1: "Auburn", 2: "Beaux Arts Village", 3: "Bellevue",
    4: "Black Diamond", 5: "Bothell", 6: "Burien", 7: "Carnation",
    8: "Clyde Hill", 9: "Covington", 10: "Des Moines", 11: "Duvall",
    12: "Enumclaw", 13: "Fall City", 14: "Federal Way", 15: "Inglewood-Finn Hill",
    16: "Issaquah", 17: "Kenmore", 18: "Kent", 19: "Kirkland",
    20: "Lake Forest Park", 21: "Maple Valley", 22: "Medina", 23: "Mercer Island",
    24: "Milton", 25: "Newcastle", 26: "Normandy Park", 27: "North Bend",
    28: "Pacific", 29: "Preston", 30: "Ravensdale", 31: "Redmond",
    32: "Renton", 33: "Sammamish", 34: "SeaTac", 35: "Seattle",
    36: "Shoreline", 37: "Skykomish", 38: "Snoqualmie", 39: "Snoqualmie Pass",
    40: "Tukwila", 41: "Vashon", 42: "Woodinville", 43: "Yarrow Point",
}
FIELDS = [
    {"name": "bedrooms",      "label": "Bedrooms",             "min": 0,    "max": 20,      "step": 1,    "default": 3,    "group": "Rooms"},
    {"name": "bathrooms",     "label": "Bathrooms",            "min": 0,    "max": 10,      "step": 0.25, "default": 2,    "group": "Rooms"},
    {"name": "floors",        "label": "Floors",               "min": 1,    "max": 4,       "step": 0.5,  "default": 1,    "group": "Rooms"},
    {"name": "sqft_living",   "label": "Living area (sqft)",   "min": 100,  "max": 20000,   "step": 10,   "default": 1800, "group": "Size"},
    {"name": "sqft_above",    "label": "Above ground (sqft)",  "min": 0,    "max": 20000,   "step": 10,   "default": 1500, "group": "Size"},
    {"name": "sqft_basement", "label": "Basement (sqft)",      "min": 0,    "max": 10000,   "step": 10,   "default": 300,  "group": "Size"},
    {"name": "sqft_lot",      "label": "Lot size (sqft)",      "min": 100,  "max": 2000000, "step": 50,   "default": 5000, "group": "Size"},
    {"name": "yr_built",      "label": "Year built",           "min": 1800, "max": 2030,    "step": 1,    "default": 1995, "group": "Property"},
    {"name": "yr_renovated",  "label": "Year renovated (0 = never)", "min": 0, "max": 2030,  "step": 1,    "default": 0,    "group": "Property"},
    {"name": "condition",     "label": "Condition (1-5)",      "min": 1,    "max": 5,       "step": 1,    "default": 3,    "group": "Property"},
    {"name": "view",          "label": "View score (0-4)",     "min": 0,    "max": 4,       "step": 1,    "default": 0,    "group": "Property"},
    {"name": "waterfront",    "label": "Waterfront",           "min": 0,    "max": 1,       "step": 1,    "default": 0,    "group": "Property",
     "choices": [(0, "No"), (1, "Yes")]},
    {"name": "city",          "label": "City",                 "min": 0,    "max": 43,   "step": 1,    "default": 35,    "group": "Location",
     "choices": sorted(CITY_MAP.items()) if CITY_MAP else None},
]

_missing = set(FEATURES) - {f["name"] for f in FIELDS}
if _missing:
    raise RuntimeError(f"FIELDS is missing model features: {_missing}")

GROUPS = list(dict.fromkeys(f["group"] for f in FIELDS))


def validate(payload: dict) -> tuple[dict, list[str]]:
    clean, errors = {}, []
    for f in FIELDS:
        raw = payload.get(f["name"])
        try:
            value = float(raw)
        except (TypeError, ValueError):
            errors.append(f"{f['label']}: enter a valid number")
            continue
        if not (f["min"] <= value <= f["max"]):
            errors.append(f"{f['label']}: must be between {f['min']} and {f['max']}")
            continue
        clean[f["name"]] = value

    if not errors and 0 < clean["yr_renovated"] < clean["yr_built"]:
        errors.append("Year renovated cannot be earlier than year built")
    return clean, errors


@app.get("/")
def index():
    return render_template("index.html", fields=FIELDS, groups=GROUPS)


@app.post("/predict")
def predict():
    payload = request.get_json(silent=True) or request.form.to_dict()
    clean, errors = validate(payload)
    if errors:
        return jsonify(success=False, errors=errors), 400

    try:
        X = pd.DataFrame([clean], columns=FEATURES)
        price = float(model.predict(X)[0])
    except Exception:
        log.exception("Prediction failed")
        return jsonify(success=False, errors=["Prediction failed. Check the server log."]), 500

    price = max(price, 0.0)
    return jsonify(success=True, price=round(price, 2), formatted=f"${price:,.0f}")


@app.get("/health")
def health():
    return jsonify(status="ok", features=FEATURES)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)