# 🏠 House Price Predictor

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?logo=flask) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white) ![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite) ![Ollama](https://img.shields.io/badge/AI-Ollama-black)

A machine learning-powered real estate web application for estimating residential property prices in **Ames, Iowa (USA)** and **Mumbai, India**. It combines trained regression models, interactive maps, locality comparisons, home loan calculations, user authentication and a locally hosted AI assistant.

## 📑 Table of Contents

- [Project overview](#project-overview)
- [Features](#features)
- [Application menu](#application-menu)
- [Technology stack](#technology-stack)
- [Datasets](#datasets)
- [Machine learning](#machine-learning)
- [System architecture](#system-architecture)
- [Project structure](#project-structure)
- [Installation and setup](#installation-and-setup)
- [AI assistant](#ai-assistant)
- [Google sign-in](#google-sign-in)
- [Application routes](#application-routes)
- [Screenshots](#screenshots)
- [Security and limitations](#security-and-limitations)
- [Future enhancements](#future-enhancements)
- [Author](#author)

## Project overview

The objective is to make historical real estate data easier to explore and use for property price estimation. Users can enter property characteristics, receive a predicted price, compare localities, estimate loan repayments and revisit previous predictions through a single Flask application.

## Features

- **USA house price prediction:** estimates Ames house sale prices in USD, with currency conversion through an exchange-rate API.
- **Mumbai house price prediction:** estimates asking prices in INR, displayed in lakhs or crores.
- **Interactive maps:** Leaflet and OpenStreetMap, price-group filters, locality sorting and median price markers.
- **Locality analytics:** median price per square foot, standardized property estimates and two-locality comparisons.
- **Model insights:** R², mean absolute error and USA permutation feature importance.
- **EMI calculator:** monthly EMI, yearly payment, and monthly/yearly principal, interest and balance schedules.
- **Prediction history:** account-specific estimates stored in SQLite, with CSV and PDF exports.
- **Authentication:** registration, login, logout, password hashing and optional Google OAuth sign-in.
- **AI assistant:** Ollama with Llama 3.2, city-specific dataset context and optional web search.
- **Responsive interface:** HTML, CSS, JavaScript and animated city-themed backgrounds.

## Application menu

| Menu | Description | Status |
| --- | --- | --- |
| USA house prices | Ames predictor, analytics, EMI and history | Available |
| Mumbai prices | Mumbai predictor, analytics, EMI and history | Available |
| Maps | Explore and compare localities | Available |
| Bengaluru (soon) | Future city predictor | Coming soon |
| Ask AI | Floating property assistant on prediction pages | Available with Ollama |
| Log out | End the current session | Available |

## Technology stack

| Layer | Technologies |
| --- | --- |
| Frontend | HTML5, CSS3, JavaScript, Jinja2 |
| Backend | Python, Flask |
| Machine learning | scikit-learn, Random Forest (Ames), joblib |
| Data processing | pandas |
| Database | SQLite3 |
| AI | Ollama, Llama 3.2 |
| Maps | Leaflet, OpenStreetMap |
| Authentication | Werkzeug password hashing, Flask sessions, Google OAuth 2.0 |
| Reporting | CSV, jsPDF, jsPDF-AutoTable |
| External services | ExchangeRate-API, optional Ollama web search |

## Datasets

### 1. Ames Housing — USA

- Source: [House Prices – Advanced Regression Techniques (Kaggle)](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques)
- Local file: `dataset/train.csv`
- Target: `SalePrice` (USD)
- Historical sales period: 2006–2010.

```python
import kagglehub

path = kagglehub.competition_download("house-prices-advanced-regression-techniques")
print("Path to competition files:", path)
```

### 2. Mumbai House Price Data

- Source: [Mumbai House Price Data – 70K Entries (Kaggle)](https://www.kaggle.com/datasets/kevinnadar22/mumbai-house-price-data-70k-entries)
- Local file: `dataset/mumbai_train.csv`
- Target: `price` (INR)
- Historical property listings from 2024; asking prices rather than completed sales.

```python
import kagglehub

path = kagglehub.dataset_download("kevinnadar22/mumbai-house-price-data-70k-entries")
print("Path to dataset files:", path)
```

Install `kagglehub` if downloading the original datasets. Kaggle authentication or competition rules acceptance may be required. Use the supplied CSV files for the application; original downloads may require preparation and renaming to match the expected schema.

## Machine learning

### Model inputs

| Ames (USA) | Mumbai (India) |
| --- | --- |
| OverallQual — overall quality | locality — location |
| GrLivArea — living area | property_type — property category |
| GarageCars — garage capacity | area — area in sq ft |
| TotalBsmtSF — basement area | bedroom_num — bedrooms |
| FullBath — full bathrooms | bathroom_num — bathrooms |
| YearBuilt — construction year | furnished — furnishing status |
| Neighborhood — neighborhood | — |

### Prediction workflow

1. Collect property information from the web form.
2. Validate and convert inputs into a pandas DataFrame.
3. Load the appropriate serialized model using joblib.
4. Generate a regression prediction using `predict()`.
5. Format the result in USD or INR and display it in the browser.
6. Save the estimate to the signed-in user's history.

### Model evaluation

| Metric | Ames | Mumbai |
| --- | --- | --- |
| R² (regression score) | **0.88 (88% of variance explained)**  | **0.69 (69% of variance explained)** |
| MAE | **$18,849 (USD)**  | ₹53,78,946 (53.79 lakh) |
| Median absolute percentage error | Not reported | **15.5%** |
| Feature importance | Permutation importance | Not reported |
| Train-Test Split | 80:20 | Not reported |

Mumbai values are extracted from the saved model's `metrics` metadata, not independently recomputed. Both artifacts were serialized with scikit-learn 1.10.0; loading failed in the available 1.8.0 environment. No Ames score is invented. R² is not classification accuracy.

To reproduce the Ames score in the original training environment, run from the project root:

```python
import joblib
import pandas as pd
from sklearn.base import clone
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

model = joblib.load("models/house_price_model.pkl")
df = pd.read_csv("dataset/train.csv")
cols = ["OverallQual", "GrLivArea", "GarageCars", "TotalBsmtSF",
        "FullBath", "YearBuilt", "Neighborhood"]
X_train, X_test, y_train, y_test = train_test_split(
    df[cols], df["SalePrice"], test_size=0.2, random_state=42
)
pred = clone(model).fit(X_train, y_train).predict(X_test)
print(f"R²: {r2_score(y_test, pred):.4f}")
print(f"MAE: ${mean_absolute_error(y_test, pred):,.2f}")
print(joblib.load("models/mumbai_model.pkl")["metrics"])
```

## System architecture

```mermaid
flowchart TD
    A[User browser] --> B[Flask application]
    B --> C[Authentication and sessions]
    B --> D[Property prediction]
    D --> E[Ames model]
    D --> F[Mumbai model]
    B --> G[Locality analytics and maps]
    G --> H[CSV datasets]
    B --> I[SQLite prediction history]
    B --> J[AI assistant]
    J --> K[Local Ollama / Llama 3.2]
    J -. Optional .-> L[Ollama web search]
    B --> M[EMI and export interface]
```

## Project structure

Arrange the supplied files as follows, matching the paths expected by the source code:

```text
HousePricePrediction/
├── app.py                    # Ames prediction and Flask application
├── ai_chat.py                # Base Ollama chat integration
├── auth.py                   # Authentication and Google OAuth
├── mumbai.py                 # Mumbai prediction and assistant page
├── mumbai_theme.py           # Mumbai page styling
├── pages.py                  # Maps, analytics, EMI, history and AI
├── extras.py                 # Alternative helper module (not loaded by run.py)
├── run.py                    # Full application entry point
├── dataset/
│   ├── train.csv
│   └── mumbai_train.csv
├── models/
│   ├── house_price_model.pkl
│   └── mumbai_model.pkl
├── templates/
│   └── index.html
└── README.md
```

`users.db`, `history.db` and `secret.key` are created automatically when the application starts. Rename the uploaded `house_price_model(1).pkl` to `house_price_model.pkl` when placing it in `models/`.

## Installation and setup

### 1. Get the project

Download or clone your GitHub repository and open a terminal in the project directory.

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

macOS / Linux:

```bash
source venv/bin/activate
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install flask pandas scikit-learn joblib
```

Optional dataset download dependency:

```bash
python -m pip install kagglehub
```

Use the same scikit-learn version used to train the serialized models. A pinned requirements file was not supplied.

### 4. Place datasets, models and template

Follow the directory structure above. Both models and both CSV files are required by the full application.

### 5. Start the application

```bash
python run.py
```

Open **http://127.0.0.1:5000** in your browser. Register an account, log in, select a city and enter the property details.

## AI assistant

### Ollama LLM setup

Ollama runs the Llama 3.2 large language model locally; it is separate from the house-price regression models. Install [Ollama](https://ollama.com/download) for macOS or Windows. On Linux, use the official installer:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Download the model and start the service if it is not already running:

```bash
ollama pull llama3.2
ollama serve
```

If Ollama is already running, there is no need to start a second server. The application connects to `http://127.0.0.1:11434/api/chat`.

Verify the installation in another terminal:

```bash
ollama list
ollama run llama3.2
curl http://127.0.0.1:11434/api/tags
```

Exit the interactive model with `/bye`, keep the Ollama service running, and launch `python run.py`. No Google Cloud or Ollama API key is required for local inference. Do not expose the Ollama port publicly.

Example questions:

- Explain my estimate.
- Is this price high for this area?
- Which localities cost most?
- How accurate is the model?
- How does a home loan EMI work?

Optional hosted web search can be enabled with an Ollama API key:

```bash
export OLLAMA_API_KEY="your_api_key"
```

Alternatively, the application reads `ollama_key.txt` from the project root. Without a key, the assistant uses the local model and application data. Optional web search sends the city and question to the hosted service.

## Google sign-in

Google sign-in is optional; ordinary username/password registration works without it.

### Google Cloud Platform (GCP) OAuth setup

1. Open [Google Cloud Console](https://console.cloud.google.com/) and create or select a project.
2. Open Google Auth Platform and configure Branding, Audience and Data Access (OAuth consent screen). Choose External for personal Google accounts, and add your email as a test user while in testing mode.
3. Under Clients, create an OAuth client with application type **Web application**.
4. Add `http://127.0.0.1:5000/google/callback` to Authorized redirect URIs. Use the exact hostname you open in your browser.
5. Copy the client ID and secret, then configure the application:

```bash
export GOOGLE_CLIENT_ID="your_client_id"
export GOOGLE_CLIENT_SECRET="your_client_secret"
python run.py
```

Windows PowerShell:

```powershell
$env:GOOGLE_CLIENT_ID="your_client_id"
$env:GOOGLE_CLIENT_SECRET="your_client_secret"
python run.py
```

Alternatively, download the web-client JSON credentials and save as `google_client.json` in the project root. The app requests `openid email`, validates OAuth state and checks that the email is verified. Never commit credentials. For production, register the exact HTTPS callback URL and complete any applicable Google publishing requirements.

## Application routes

| Route | Method | Purpose |
| --- | --- | --- |
| `/` | GET, POST | Ames prediction |
| `/mumbai` | GET, POST | Mumbai prediction |
| `/maps` | GET | Maps and locality comparison |
| `/bengaluru` | GET | Coming-soon page |
| `/assistant` | GET | Assistant page |
| `/chat` | POST | AI chat JSON endpoint |
| `/register` | GET, POST | Account creation |
| `/login` | GET, POST | Sign in |
| `/logout` | POST | Sign out |
| `/google` | GET | Google OAuth initiation |
| `/google/callback` | GET | Google OAuth callback |
| `/history/<city>.csv` | GET | Export account history (`usa` or `mumbai`) |

## Screenshots

Add actual application screenshots to a `screenshots/` directory and embed them here after capturing them.

[Login]

<img width="1562" height="899" alt="image" src="https://github.com/user-attachments/assets/c6e152d4-40eb-41c0-9207-207cbcb830d7" />

[USA predictor]

<img width="1557" height="856" alt="image" src="https://github.com/user-attachments/assets/14b2ba21-54ef-4685-bb34-d611efde29aa" />

<img width="1552" height="841" alt="image" src="https://github.com/user-attachments/assets/0c950fdf-fee4-4e4c-9815-b67ea2ff0fdd" />

<img width="1563" height="523" alt="image" src="https://github.com/user-attachments/assets/e7301073-ea5f-46a4-99ef-bb12eeba7c57" />

<img width="1557" height="757" alt="image" src="https://github.com/user-attachments/assets/ccee4875-b0d8-43d2-a8b9-d72b7fc679fc" />

<img width="1552" height="690" alt="image" src="https://github.com/user-attachments/assets/ccf4131d-02c6-4830-bae3-5ad56963d8ae" />

<img width="1491" height="713" alt="image" src="https://github.com/user-attachments/assets/4141a10b-6193-4218-b814-213b3f8f5e94" />

[Mumbai predictor]

<img width="1560" height="692" alt="image" src="https://github.com/user-attachments/assets/95d9e078-49fc-4c01-ae01-badb71abfec5" />

<img width="1563" height="856" alt="image" src="https://github.com/user-attachments/assets/716f106c-c27f-4a6d-8c20-efad6e16028c" />

[Maps]

<img width="1560" height="847" alt="image" src="https://github.com/user-attachments/assets/21d316ba-3bb3-4926-8848-b74c9907ed36" />

[AI assistant]

<img width="318" height="561" alt="image" src="https://github.com/user-attachments/assets/97664a7c-38e4-4dc9-bf71-02e459910feb" />

<img width="319" height="800" alt="image" src="https://github.com/user-attachments/assets/74218073-571d-4e8f-ad80-20f3a4f3a7a1" />

## Security and limitations

- Keep `secret.key`, `users.db`, `history.db`, `google_client.json`, `ollama_key.txt`, `.env` and `venv/` out of version control using `.gitignore`.
- Only load trusted pickle/joblib artifacts; deserialization can execute code.
- The development entry point enables Flask debug mode. Disable it and use a production WSGI server, HTTPS and hardened session/CSRF settings before public deployment.
- Historical estimates are not current market valuations. Ames results cover Ames only, not the entire USA; Mumbai results reflect historical asking prices.
- Map locations for Ames are approximate. Mumbai marker positions are derived from listing coordinates.
- Maps, currency conversion, browser PDF libraries, Google sign-in and optional web search require internet connectivity.
- AI-generated responses may contain errors; verify important information independently.

## Future enhancements

- Bengaluru property price prediction.
- Additional cities and regularly refreshed datasets.
- Reproducible model training scripts and pinned dependencies.
- Automated testing and model monitoring.
- Production deployment and security hardening.

## Author

**Rishi Sharma** — Machine Learning and Full-Stack Python Project

## Acknowledgements

Kaggle dataset contributors, scikit-learn, Flask, Ollama, Leaflet, OpenStreetMap and ExchangeRate-API. Mumbai skyline image: [Cididity Hat, Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Mumbai_Skyline_at_Night.jpg), CC BY-SA. Refer to the original datasets and third-party projects for their respective terms. No repository license was supplied.

---

<p align="center">Made with ❤️ by Rishi</p>
