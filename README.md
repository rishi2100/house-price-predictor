# House Price Predictor

A Flask web app that estimates house prices for **Ames, Iowa (USA)** and **Mumbai (India)** using random forest models, with user accounts, maps, price tools and a local AI chat assistant.

Made by Rishi.

## Features

- Price estimates for Ames and Mumbai
- Currency conversion for USA estimates
- EMI calculator with year-wise and month-wise schedules
- Past estimates with PDF and CSV download
- Locality maps and a two-locality comparison
- Model accuracy and locality price panels
- Register, log in, log out and Google sign-in
- AI chat assistant that runs on Ollama, with optional web search
- Bengaluru: coming soon

## Tech stack

| Part | Used |
|---|---|
| Backend | Python, Flask, Werkzeug |
| Machine learning | scikit-learn 1.10.0, pandas, NumPy, joblib |
| Database | SQLite (`users.db`, `history.db`) |
| Frontend | HTML, CSS, JavaScript, SVG |
| Maps | Leaflet, OpenStreetMap |
| PDF export | jsPDF, jsPDF-AutoTable |
| Exchange rates | [ExchangeRate-API](https://www.exchangerate-api.com) |
| AI assistant | Ollama (`llama3.2`) |
| Sign-in | Google OAuth 2.0 |
| Container | Docker |

## Models

A random forest trains many decision trees and averages their predictions.

### Ames, Iowa

- **Inputs:** overall quality, living area, garage capacity, basement area, full bathrooms, year built, neighborhood
- **Pipeline:** missing values are filled and neighborhood is one-hot encoded, then the forest predicts the price in US dollars
- **Settings:** 200 trees, at least 2 samples per leaf
- **Data:** Ames Housing sales, 2006 to 2010
- **Accuracy:** the app retrains the same settings on 80% of `train.csv`, tests on the other 20% and shows R² and average error

### Mumbai

- **Inputs:** locality (100 options), property type, area, bedrooms, bathrooms, furnishing
- **Pipeline:** preprocessing, then a forest trained on the logarithm of the price, converted back to rupees
- **Settings:** 60 trees, at least 4 samples per leaf
- **Data:** property listings from 2024 (49,390 rows recorded with the model)

| Metric | Value |
|---|---|
| R² | 0.69 |
| Mean absolute error | about ₹53.8 lakh |
| Median error | 15.5% |

**Limits:** estimates are not property valuations. The Mumbai model predicts asking prices, not sale prices.

## Project structure

```
run.py            starts the app
app.py            Ames model and main page
mumbai.py         Mumbai page
pages.py          header, panels, maps, history, chat
auth.py           accounts and Google sign-in
ai_chat.py        Ollama connection
mumbai_theme.py   styling
templates/        index.html
models/           house_price_model.pkl, mumbai_model.pkl
dataset/          train.csv, mumbai_train.csv (not in the repository)
```

## Setup

You need Python 3.12 or newer.

1. Clone the repository and open its folder.
2. Add the datasets to `dataset/`:
   - `train.csv` from Kaggle's "House Prices: Advanced Regression Techniques"
   - `mumbai_train.csv` (needs `locality`, `latitude`, `longitude`, `price`, `area`)
3. Install and run:

```bash
python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

4. Open http://localhost:5000 and create an account.

## AI assistant setup

1. Install [Ollama](https://ollama.com/download) and open it.
2. Download the model: `ollama pull llama3.2`
3. Optional web search: create an API key at https://ollama.com/settings/keys and save it in `ollama_key.txt`, or set `OLLAMA_API_KEY`.

The assistant answers questions about houses, home loans and the app. With web search on, the city and your question are sent to Ollama's search service.

## Google sign-in setup

1. Open the [Google Cloud console](https://console.cloud.google.com/) and create a project.
2. Go to **Google Auth Platform** and register the app (name and support email).
3. Under **Audience**, choose **External** and add your Gmail address as a test user.
4. Under **Clients**, choose **Create client**, type **Web application**.
5. Add these **Authorized redirect URIs**:
   - `http://localhost:5000/google/callback`
   - `http://127.0.0.1:5000/google/callback`
6. Download the JSON **when the client is created** (the secret is not shown again). Save it as `google_client.json` in the project folder.

You can instead set `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`.

## Run with Docker (optional)

```bash
docker build -t house-price .
docker run --name house-app -p 127.0.0.1:5000:5000 house-price
```

Add `-e GOOGLE_CLIENT_ID=... -e GOOGLE_CLIENT_SECRET=... -e OLLAMA_API_KEY=...` for sign-in and web search. On Linux, also add `--add-host=host.docker.internal:host-gateway` and let Ollama accept connections from the container. Data saved in the container is lost if you remove it.

## Security

Never commit `secret.key`, `google_client.json`, `ollama_key.txt` or the `.db` files. This setup is for local use: `run.py` has debug mode on, so don't put it on a public server.

## Credits

- Mumbai skyline photo: Cididity Hat, Wikimedia Commons, CC BY-SA
- Map data: © OpenStreetMap contributors
- Exchange rates: ExchangeRate-API
