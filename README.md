# 🏠 House Price Predictor

**An intelligent, machine learning-powered real estate price prediction platform built with Python and Flask.**

House Price Predictor is a full-stack web application that estimates residential property prices in **Ames, Iowa (USA), and Mumbai, India** using Random Forest regression models.

The application combines machine learning, interactive maps, property analysis, financial calculations, user authentication, historical predictions, and a locally running AI assistant to provide a comprehensive real estate experience.

**Developed by Rishi Sharma**

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Key Features](#-key-features)
- [Technology Stack](#-technology-stack)
- [Machine Learning Models](#-machine-learning-models)
- [Application Architecture](#-application-architecture)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [AI Assistant Configuration](#-ai-assistant-configuration)
- [Google OAuth Configuration](#-google-oauth-configuration)
- [Docker Deployment](#-docker-deployment)
- [Model Performance and Limitations](#-model-performance-and-limitations)
- [Security Considerations](#-security-considerations)
- [Future Enhancements](#-future-enhancements)
- [Credits and Acknowledgements](#-credits-and-acknowledgements)

---

## 🚀 Project Overview

Real estate pricing depends on several factors, including location, property size, construction quality, amenities, and market conditions.

This project uses machine learning to estimate property prices based on these characteristics.

It supports two different real estate markets:

| Market | Prediction Model | Currency |
|---|---|---|
| Ames, Iowa, USA | Random Forest Regression | USD ($) |
| Mumbai, India | Random Forest Regression | INR (₹) |
| Bengaluru, India | Planned | Coming Soon |

In addition to price prediction, users can explore localities, compare neighbourhoods, calculate home loan EMIs, download prediction reports, and interact with an AI-powered assistant.

---

## ✨ Key Features

### 1. Machine Learning-Based Price Prediction
- Predict property prices in Ames and Mumbai.
- Separate trained Random Forest models for each market.
- Input-based property price estimation.
- Data preprocessing and feature encoding.

### 2. Currency Conversion
- Convert US property estimates into other currencies.
- Exchange rate integration using ExchangeRate-API.

### 3. Home Loan EMI Calculator
- Calculate monthly loan instalments.
- Generate year-wise and month-wise repayment schedules.
- Understand loan repayment over the selected tenure.

### 4. Prediction History
- Store previous property estimates.
- Access historical prediction records.
- Export prediction reports in PDF and CSV formats.

### 5. Interactive Locality Maps
- Explore property locations using interactive maps.
- Compare two localities.
- View locality-related property information.

### 6. User Authentication
- User registration and login.
- Secure password hashing using Werkzeug.
- Logout functionality.
- Google OAuth 2.0 authentication.

### 7. AI-Powered Chat Assistant
- Locally hosted AI assistant using Ollama.
- Uses the Llama 3.2 model.
- Answers questions about real estate, home loans, and application features.
- Optional web search integration.

### 8. Model Insights
- Display model performance metrics.
- Explore locality price information.
- Review prediction accuracy and error measurements.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Model Serialization | Joblib |
| Frontend | HTML5, CSS3, JavaScript, SVG |
| Database | SQLite |
| Authentication | Flask, Werkzeug, Google OAuth 2.0 |
| Interactive Maps | Leaflet, OpenStreetMap |
| PDF Generation | jsPDF, jsPDF-AutoTable |
| Currency Conversion | ExchangeRate-API |
| AI Integration | Ollama, Llama 3.2 |
| Containerization | Docker |
| Version Control | Git, GitHub |

---

## 🤖 Machine Learning Models

The application uses two independent Random Forest Regression models.

Random Forest is an ensemble learning algorithm that builds multiple decision trees and combines their predictions to generate a final output.

### 1. Ames, Iowa House Price Prediction

**Dataset:** Ames Housing Dataset (2006–2010).

**Input Features:**
- Overall Quality
- Above-ground Living Area
- Garage Capacity
- Basement Area
- Full Bathrooms
- Year Built
- Neighborhood

**Model Workflow:**

1. Load the Ames Housing dataset.
2. Handle missing values.
3. Encode categorical features using One-Hot Encoding.
4. Train the Random Forest Regression model.
5. Evaluate the model using training and testing datasets.
6. Generate house price predictions in USD.

**Model Configuration:**

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Regressor |
| Number of Trees | 200 |
| Minimum Samples per Leaf | 2 |
| Train-Test Split | 80:20 |
| Evaluation | R² Score and Average Error |

### 2. Mumbai Property Price Prediction

**Dataset:** Mumbai property listing data from 2024.

The dataset contains approximately **49,390 records** used by the model.

**Input Features:**
- Locality (100 available options)
- Property Type
- Property Area
- Number of Bedrooms
- Number of Bathrooms
- Furnishing Status

**Model Workflow:**

1. Load the Mumbai property dataset.
2. Preprocess the input features.
3. Transform the target property price using logarithmic transformation.
4. Train the Random Forest Regression model.
5. Convert predictions back into Indian Rupees.
6. Display the estimated property price.

**Model Configuration:**

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Regressor |
| Number of Trees | 60 |
| Minimum Samples per Leaf | 4 |
| Target Transformation | Logarithmic |
| Prediction Currency | INR (₹) |

### Mumbai Model Performance

| Evaluation Metric | Result |
|---|---:|
| R² Score | 0.69 |
| Mean Absolute Error (MAE) | Approximately ₹53.8 lakh |
| Median Error | 15.5% |

*These are the reported evaluation results for the Mumbai model.*

---

## 🏗️ Application Architecture

The application follows a modular Flask architecture, separating authentication, machine learning, user interfaces, AI integration, and application logic.

**High-level workflow:**

```text
              USER
                |
                v
        FLASK WEB APPLICATION
                |
       +--------+---------+
       |                  |
       v                  v
  Authentication     Application Pages
       |                  |
       v                  v
   SQLite DB        Property Prediction
                          |
                   +------+------+
                   |             |
                   v             v
              Ames Model    Mumbai Model
                   |             |
                   +------+------+
                          |
                          v
                   Price Estimate
                          |
               +----------+----------+
               |          |          |
               v          v          v
           History      Reports    Maps
               |
               v
          SQLite DB

          AI Assistant
               |
               v
             Ollama
               |
               v
           Llama 3.2
```

---

## 📂 Project Structure

```text
HousePricePrediction/
│
├── run.py
├── app.py
├── mumbai.py
├── pages.py
├── auth.py
├── ai_chat.py
├── mumbai_theme.py
│
├── requirements.txt
├── Dockerfile
├── .gitignore
│
├── templates/
│   └── index.html
│
├── models/
│   ├── house_price_model.pkl
│   └── mumbai_model.pkl
│
├── dataset/
│   ├── train.csv
│   └── mumbai_train.csv
│
├── google_client.json
├── secret.key
├── ollama_key.txt
│
└── README.md
```

**Note:** Dataset files and sensitive configuration files are local dependencies and should not be committed to the repository. The directory structure above describes the application and its expected local files.

### Important Files

| File | Description |
|---|---|
| `run.py` | Application entry point |
| `app.py` | Ames prediction model and main application |
| `mumbai.py` | Mumbai property prediction |
| `pages.py` | Application interface, maps, history, and chat |
| `auth.py` | Authentication and Google sign-in |
| `ai_chat.py` | Ollama AI assistant integration |
| `mumbai_theme.py` | Mumbai interface styling |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Docker image configuration |

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.12 or newer
- pip
- Git
- Docker (optional)
- Ollama (optional, for AI assistant)

### Step 1: Clone the Repository

```bash
git clone https://github.com/rishi2100/house-price-predictor.git
```

Navigate to the project directory:

```bash
cd house-price-predictor
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Datasets

Create a `dataset/` directory and place the required datasets inside it.

**Ames Housing Dataset**

Download the dataset from Kaggle:

[House Prices: Advanced Regression Techniques](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques)

Place the training file at:

```text
dataset/train.csv
```

**Mumbai Property Dataset**

Prepare the Mumbai dataset with the required fields:

- locality
- latitude
- longitude
- price
- area

Place it at:

```text
dataset/mumbai_train.csv
```

### Step 5: Configure Required Model Files

Ensure the required trained model files are available in:

```text
models/
```

Expected files:

```text
house_price_model.pkl
mumbai_model.pkl
```

### Step 6: Run the Application

```bash
python run.py
```

Open your browser:

```text
http://localhost:5000
```

Register an account or sign in to start using the application.

---

## 🧠 AI Assistant Configuration

The application integrates a locally hosted AI assistant using Ollama.

### Step 1: Install Ollama

Download Ollama:

https://ollama.com/download

### Step 2: Download the Llama Model

```bash
ollama pull llama3.2
```

### Step 3: Start Ollama

```bash
ollama serve
```

### Step 4: Optional Web Search Integration

Create an API key:

https://ollama.com/settings/keys

Configure it using an environment variable:

```bash
export OLLAMA_API_KEY="your_api_key"
```

Alternatively, the application supports a local `ollama_key.txt` configuration file.

The assistant can answer questions related to real estate, home loans, and application functionality.

---

## 🔐 Google OAuth Configuration

The application supports Google sign-in through OAuth 2.0.

### Setup Instructions

1. Open [Google Cloud Console](https://console.cloud.google.com/).
2. Create a Google Cloud project.
3. Navigate to Google Auth Platform.
4. Configure the application name and support email.
5. Configure the Audience settings and add your Gmail address as a test user if using External testing.
6. Navigate to Clients.
7. Create an OAuth client.
8. Select Web Application.

Configure the following authorized redirect URIs:

```text
http://localhost:5000/google/callback
http://127.0.0.1:5000/google/callback
```

Download the OAuth client JSON file and save it locally as:

```text
google_client.json
```

Alternatively, configure the credentials through environment variables:

```bash
export GOOGLE_CLIENT_ID="your_client_id"
export GOOGLE_CLIENT_SECRET="your_client_secret"
```

**Security:** Never upload OAuth credentials or client secrets to GitHub.

---

## 📊 Model Performance and Limitations

Machine learning predictions depend on the quality, quantity, and distribution of training data.

The application provides estimated property prices, not certified property valuations.

Important considerations:

- The Ames model uses historical housing sales data from 2006–2010.
- The Mumbai model uses 2024 property listing data.
- Mumbai predictions estimate asking prices rather than confirmed transaction prices.
- Real estate market conditions change over time.
- Model performance may vary depending on the property location and input features.
- Predictions should not be treated as guaranteed market prices.

---

## 🔒 Security Considerations

Follow these practices when running or modifying the application:

- Never commit `google_client.json`.
- Never commit `secret.key`.
- Never commit `ollama_key.txt`.
- Never commit local database files.
- Store API keys and OAuth credentials securely.
- Keep debug mode disabled in production.
- Use environment variables for sensitive configuration.
- Restrict access to user and application data.

Add the following entries to `.gitignore`:

```gitignore
# Virtual environments
venv/
.venv/

# Python cache
__pycache__/
*.pyc

# Environment variables
.env

# OAuth credentials
google_client.json

# Application secrets
secret.key
ollama_key.txt

# Database files
*.db

# Local datasets
dataset/*.csv
```

---

## 🔮 Future Enhancements

Potential improvements for future versions include:

- [ ] Add Bengaluru property price prediction.
- [ ] Integrate more Indian real estate markets.
- [ ] Improve prediction accuracy through hyperparameter tuning.
- [ ] Add advanced exploratory data analysis dashboards.
- [ ] Integrate real-time property market datasets.
- [ ] Improve model evaluation and cross-validation.
- [ ] Add more detailed locality analytics.
- [ ] Introduce cloud-based application deployment.
- [ ] Improve automated testing and CI/CD workflows.

---

## 🙌 Credits and Acknowledgements

- **Ames Housing Dataset:** Kaggle – House Prices: Advanced Regression Techniques.
- **Map Data:** © OpenStreetMap contributors.
- **Mapping Library:** Leaflet.
- **Mumbai Skyline Image:** Cididity Hat, Wikimedia Commons, CC BY-SA.
- **Currency Conversion:** ExchangeRate-API.
- **AI Integration:** Ollama and Llama 3.2.
- **Machine Learning:** Scikit-learn.

---

## 👨‍💻 Author

**Rishi Sharma**

Interested in Python, Machine Learning, Data Engineering, and building practical software applications.

- GitHub: [@rishi2100](https://github.com/rishi2100)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python, Machine Learning, and ❤️**
