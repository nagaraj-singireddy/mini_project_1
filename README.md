# 🏠 House Price Predictor

A lightweight machine learning web app that estimates house prices from property details. It serves a trained **scikit-learn Linear Regression** model through a **Flask** backend and a clean, responsive, dark-mode-aware web interface.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Flask](https://img.shields.io/badge/Flask-3.x-black)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.6.1-orange)
![License](https://img.shields.io/badge/License-MIT-green)

<!-- Add a screenshot: save it as docs/screenshot.png and uncomment the line below -->
<!-- ![App screenshot](docs/screenshot.png) -->

---

## ✨ Features

- **Instant predictions**: enter property details and get an estimated price in one click
- **Clean, responsive UI**: works on desktop and mobile, with automatic light/dark theme
- **Server-side validation**: range checks and logical checks (e.g. renovation year cannot be earlier than build year)
- **City dropdown**: 44 Washington State cities mapped to the model's encoded city codes
- **JSON API**: a simple `/predict` endpoint you can call from any client
- **Health check**: `/health` endpoint for monitoring and deployment
- **Single source of truth**: the form fields and the validation rules are generated from one `FIELDS` definition

---

## 🧠 Model

| Item | Details |
|---|---|
| Algorithm | Linear Regression (`sklearn.linear_model.LinearRegression`) |
| Model file | `mini_project_1.pkl` |
| Trained with | scikit-learn 1.6.1 |
| Target | House price (USD) |
| Input features | 13 |

**Input features**

| Feature | Description |
|---|---|
| `bedrooms` | Number of bedrooms |
| `bathrooms` | Number of bathrooms |
| `sqft_living` | Interior living area (sq ft) |
| `sqft_lot` | Lot size (sq ft) |
| `floors` | Number of floors |
| `waterfront` | 1 if waterfront property, else 0 |
| `view` | View quality score (0–4) |
| `condition` | Overall condition (1–5) |
| `sqft_above` | Area above ground level (sq ft) |
| `sqft_basement` | Basement area (sq ft) |
| `yr_built` | Year built |
| `yr_renovated` | Year renovated (0 if never) |
| `city` | Label-encoded city code (0–43) |

> **Note:** Linear regression is a simple baseline. Predictions are rough estimates, not professional property valuations.

---

## 📁 Project Structure

```
house_price_app/
├── app.py                 # Flask application (routes, validation, prediction)
├── mini_project_1.pkl     # Trained Linear Regression model
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html         # Frontend (form + results)
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or newer
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>

# 2. Create and activate a virtual environment
python -m venv .venv

# macOS / Linux
source .venv/bin/activate
# Windows
.venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Run the app

```bash
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

### Running in PyCharm

1. Open the project folder in PyCharm.
2. Set the interpreter to the `.venv` you created (Settings → Project → Python Interpreter).
3. Right-click `app.py` and choose **Run 'app'**.

---

## 🔌 API Reference

### `POST /predict`

Returns a price estimate for the given property.

**Request**

```bash
curl -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "bedrooms": 3, "bathrooms": 2, "sqft_living": 1800, "sqft_lot": 5000,
    "floors": 1, "waterfront": 0, "view": 0, "condition": 3,
    "sqft_above": 1500, "sqft_basement": 300,
    "yr_built": 1995, "yr_renovated": 0, "city": 35
  }'
```

**Success response (200)**

```json
{
  "success": true,
  "price": 363036.48,
  "formatted": "$363,036"
}
```

**Validation error response (400)**

```json
{
  "success": false,
  "errors": ["Bedrooms: must be between 0 and 20"]
}
```

### `GET /health`

Returns the app status and the list of model features.

```json
{ "status": "ok", "features": ["bedrooms", "bathrooms", "..."] }
```

---

## 🏙️ City Codes

The model was trained with label-encoded cities. The app shows city names and sends the matching code to the model.

<details>
<summary>View all 44 city codes</summary>

| Code | City | Code | City | Code | City |
|---|---|---|---|---|---|
| 0 | Algona | 15 | Inglewood-Finn Hill | 30 | Ravensdale |
| 1 | Auburn | 16 | Issaquah | 31 | Redmond |
| 2 | Beaux Arts Village | 17 | Kenmore | 32 | Renton |
| 3 | Bellevue | 18 | Kent | 33 | Sammamish |
| 4 | Black Diamond | 19 | Kirkland | 34 | SeaTac |
| 5 | Bothell | 20 | Lake Forest Park | 35 | Seattle |
| 6 | Burien | 21 | Maple Valley | 36 | Shoreline |
| 7 | Carnation | 22 | Medina | 37 | Skykomish |
| 8 | Clyde Hill | 23 | Mercer Island | 38 | Snoqualmie |
| 9 | Covington | 24 | Milton | 39 | Snoqualmie Pass |
| 10 | Des Moines | 25 | Newcastle | 40 | Tukwila |
| 11 | Duvall | 26 | Normandy Park | 41 | Vashon |
| 12 | Enumclaw | 27 | North Bend | 42 | Woodinville |
| 13 | Fall City | 28 | Pacific | 43 | Yarrow Point |
| 14 | Federal Way | 29 | Preston | | |

</details>

---

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **ML:** scikit-learn, pandas, NumPy
- **Frontend:** HTML5, CSS3, vanilla JavaScript (no external dependencies)

---

## ⚠️ Notes & Limitations

- The model file was saved with **scikit-learn 1.6.1**. Use the pinned version in `requirements.txt` to avoid version warnings or incompatibilities.
- A linear model can produce unrealistic values for extreme inputs. Negative predictions are clamped to `$0`.
- Predictions are based on the training data only, so they do not reflect the current market.
- **Security:** Pickle files can execute code when loaded. Only load `.pkl` files from sources you trust.
- `debug=True` in `app.py` is for local development only. Turn it off and use a production server (e.g. Gunicorn) when deploying.

---

## 🗺️ Roadmap

- [ ] Show model performance metrics (R², MAE) in the UI
- [ ] Prediction

## Author
**Singireddy Nagaraju**
