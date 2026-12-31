# 🏠 House Price Predictor

A machine learning-based web application built using **Python, Flask, and Random Forest Regression** to predict house prices in **Mumbai, India, and Ames, Iowa, USA**.

The application provides interactive price predictions, locality information, EMI calculations, prediction history, downloadable reports, and an AI-powered chat assistant.

---

## 📌 Project Overview

House prices depend on several factors, including location, property size, number of bedrooms, construction quality, and available facilities.

This project uses machine learning to analyze housing datasets and estimate property prices based on user-provided details.

The application supports two housing markets:

- **Mumbai, India:** Predicts property prices based on locality, property type, area, bedrooms, bathrooms, and furnishing.
- **Ames, Iowa, USA:** Predicts property prices based on property quality, living area, garage capacity, basement area, bathrooms, construction year, and neighborhood.

---

## ✨ Features

### 🏡 House Price Prediction
- Predict house prices in Mumbai and Ames.
- Separate machine learning models for both locations.
- Interactive forms to enter property details.
- Random Forest Regression for price prediction.

### 💰 Financial Tools
- Currency conversion for USA house price predictions.
- EMI calculator for home loans.
- Year-wise and month-wise EMI schedules.
- Estimated loan repayment information.

### 📊 Prediction History
- Save previous house price predictions.
- View historical estimates.
- Download prediction reports in PDF and CSV formats.

### 📍 Location Insights
- Interactive locality maps.
- Compare prices between two localities.
- View locality-related property information.
- Display model accuracy and locality price insights.

### 🔐 User Authentication
- User registration and login.
- Logout functionality.
- Google OAuth 2.0 authentication.

### 🤖 AI Chat Assistant
- AI-powered assistant using Ollama.
- Uses the Llama 3.2 model.
- Answers questions related to housing, property prices, and home loans.
- Optional web search functionality.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Model Persistence | Joblib |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| Maps | Leaflet, OpenStreetMap |
| Charts and Reports | JavaScript, jsPDF, jsPDF-AutoTable |
| Currency Conversion | ExchangeRate-API |
| AI Integration | Ollama, Llama 3.2 |
| Authentication | Google OAuth 2.0 |
| Dataset Download | KaggleHub |

---

## 📂 Datasets Used

This project uses two publicly available Kaggle datasets for training separate house price prediction models.

### 1. Ames Housing Dataset

**Dataset:** [House Prices - Advanced Regression Techniques](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques)

- Platform: Kaggle Competition
- Location: Ames, Iowa, USA
- Target Variable: `SalePrice`
- File used: `train.csv`
- Purpose: Predict residential property prices in Ames.

**Download using KaggleHub:**

```python
import kagglehub

# Download latest version
path = kagglehub.competition_download(
    'house-prices-advanced-regression-techniques'
)

print("Path to competition files:", path)
```

### 2. Mumbai House Price Dataset

**Dataset:** [Mumbai House Price Data - 70K Entries](https://www.kaggle.com/datasets/kevinnadar22/mumbai-house-price-data-70k-entries)

- Platform: Kaggle
- Location: Mumbai, India
- Dataset size: Approximately 70,000 entries
- Purpose: Train the Mumbai house price prediction model.

**Download using KaggleHub:**

```python
import kagglehub

# Download latest version
path = kagglehub.dataset_download(
    "kevinnadar22/mumbai-house-price-data-70k-entries"
)

print("Path to dataset files:", path)
```

### Install KaggleHub

```bash
pip install kagglehub
```

**Note:** You may need to configure your Kaggle API credentials and accept the competition rules before downloading the Ames dataset. The Mumbai dataset is downloaded using the regular Kaggle dataset download function.

The download functions return the local directory paths. Check the downloaded files and use the appropriate CSV files in your project.

```python
import os

print("Downloaded dataset files:")
print(os.listdir(path))
```

### Dataset Preparation

For the application, prepare the datasets in the following structure:

```text
HousePricePrediction/
│
├── dataset/
│   ├── train.csv
│   └── mumbai_train.csv
```

- `train.csv`: Ames Housing dataset used for USA price prediction.
- `mumbai_train.csv`: Mumbai housing dataset used for Mumbai price prediction.

The Mumbai dataset may require preprocessing and column mapping to match the features expected by the application.

---

## 🧠 Machine Learning Models

### 1. Ames House Price Prediction

**Algorithm:** Random Forest Regressor

**Input Features:**
- Overall Quality
- Living Area
- Garage Capacity
- Basement Area
- Full Bathrooms
- Year Built
- Neighborhood

**Data Preprocessing:**
- Handle missing values.
- Encode categorical features.
- Prepare numerical features.
- Train the Random Forest model.

**Model Configuration:**

| Parameter | Value |
|---|---:|
| Algorithm | Random Forest Regressor |
| Number of Estimators | 200 |
| Minimum Samples per Leaf | 2 |
| Training Data | Ames Housing Dataset |
| Target Variable | SalePrice |

The model predicts house prices in USD.

### 2. Mumbai House Price Prediction

**Algorithm:** Random Forest Regressor

**Input Features:**
- Locality
- Property Type
- Area
- Number of Bedrooms
- Number of Bathrooms
- Furnishing Status

**Data Preprocessing:**
- Handle missing values.
- Encode categorical features.
- Prepare numerical features.
- Apply logarithmic transformation to the target price.
- Train the Random Forest model.

**Model Configuration:**

| Parameter | Value |
|---|---:|
| Algorithm | Random Forest Regressor |
| Number of Estimators | 60 |
| Minimum Samples per Leaf | 4 |
| Dataset | Mumbai Housing Dataset |
| Target Variable | Property Price |

The model predicts property prices in Indian Rupees (INR).

**Reported Model Performance:**

| Metric | Result |
|---|---:|
| R² Score | 0.69 |
| Mean Absolute Error | Approximately ₹53.8 lakh |
| Median Error | 15.5% |

*Note: These are the reported evaluation results for the Mumbai model. Actual performance may vary depending on the training data and preprocessing.*

### Model Evaluation

The Ames model uses an 80:20 train-test split:

- 80% of the data is used for training.
- 20% of the data is used for testing.
- R² score and average prediction error are calculated.

---

## 🏗️ Project Structure

```text
HousePricePrediction/
│
├── run.py                  # Application entry point
├── app.py                  # Ames prediction model and main page
├── mumbai.py               # Mumbai prediction functionality
├── pages.py                # Header, panels, maps and history
├── auth.py                 # User authentication and Google sign-in
├── ai_chat.py              # Ollama AI chat integration
├── mumbai_theme.py         # Mumbai interface styling
│
├── templates/
│   └── index.html          # Main application interface
│
├── models/
│   ├── house_price_model.pkl
│   └── mumbai_model.pkl
│
├── dataset/
│   ├── train.csv
│   └── mumbai_train.csv
│
├── requirements.txt
├── .gitignore
└── README.md
```

*The dataset files, local databases, credentials, and other sensitive files should not be committed to the repository.*

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.12 or above
- pip
- Git
- Kaggle account (for downloading datasets)
- Ollama (optional, for AI chat functionality)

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

If KaggleHub is not already included:

```bash
pip install kagglehub
```

### Step 4: Prepare the Datasets

Download the datasets using the KaggleHub code provided in the Datasets Used section.

Prepare the required CSV files and place them inside the `dataset/` directory.

Ensure the filenames match those expected by the application:

```text
dataset/train.csv
dataset/mumbai_train.csv
```

### Step 5: Configure Environment Variables

Set up the required credentials for Google OAuth and optional AI web search.

For example, on macOS/Linux:

```bash
export GOOGLE_CLIENT_ID="your-google-client-id"
export GOOGLE_CLIENT_SECRET="your-google-client-secret"
export OLLAMA_API_KEY="your-ollama-api-key"
```

Alternatively, use the local configuration files supported by the application.

Never upload credentials or API keys to GitHub.

### Step 6: Run the Application

```bash
python run.py
```

Open your browser and visit:

```text
http://localhost:5000
```

---

## 🤖 AI Chat Assistant Setup

The application optionally integrates Ollama to provide an AI-powered housing assistant.

### Step 1: Install Ollama

Download Ollama from:

https://ollama.com/

### Step 2: Download the Model

```bash
ollama pull llama3.2
```

### Step 3: Start Ollama

```bash
ollama serve
```

The application can now communicate with the locally running Ollama service.

### Optional: Enable Web Search

1. Visit https://ollama.com/settings/keys
2. Generate an API key.
3. Configure it using the `OLLAMA_API_KEY` environment variable or the supported local key file.

The AI assistant can answer questions related to property prices, housing, and home loans. Optional web search provides additional information through Ollama's search service.

---

## 🔑 Google OAuth 2.0 Configuration

The application supports Google sign-in.

To configure it:

1. Open [Google Cloud Console](https://console.cloud.google.com/).
2. Create or select a Google Cloud project.
3. Configure Google Auth Platform.
4. Set the audience to External and add test users if required.
5. Create an OAuth 2.0 Client ID.
6. Select Web Application as the application type.
7. Add the following authorized redirect URIs:

```text
http://localhost:5000/google/callback
http://127.0.0.1:5000/google/callback
```

8. Configure the client ID and client secret using environment variables or the supported local configuration file.

```text
GOOGLE_CLIENT_ID
GOOGLE_CLIENT_SECRET
```

Do not commit OAuth credentials to GitHub.

---

## 🗄️ Database

The application uses SQLite for storing application data.

| Database | Purpose |
|---|---|
| `users.db` | User registration and authentication |
| `history.db` | Previous house price predictions |

The database files are created and managed locally by the application.

---

## 🔒 Security Considerations

- Never upload `google_client.json`.
- Never upload `secret.key`.
- Never upload `ollama_key.txt`.
- Never commit local `.db` files.
- Keep API keys and OAuth credentials in environment variables.
- Do not expose Flask debug mode on a public production server.
- Use appropriate production security settings before deployment.

---

## 🚀 Future Enhancements

- Deploy the application to a cloud platform.
- Add more Indian cities and housing markets.
- Experiment with additional regression algorithms.
- Improve model accuracy through feature engineering and hyperparameter tuning.
- Add more interactive visualizations.
- Build advanced locality-based price analysis.
- Improve mobile responsiveness.

---

## 🙏 Credits and Acknowledgements

- **Kaggle:** Ames Housing and Mumbai Housing datasets.
- **OpenStreetMap:** Map data and geographic information.
- **Leaflet:** Interactive maps.
- **ExchangeRate-API:** Currency conversion.
- **Ollama:** Local AI model integration.
- **Wikimedia Commons:** Mumbai skyline photograph, credited to Cididity Hat under CC BY-SA.

---

## 👨‍💻 Author

**Rishi Sharma**

GitHub: [rishi2100](https://github.com/rishi2100)

Project Repository: [House Price Predictor](https://github.com/rishi2100/house-price-predictor)

---

⭐ If you find this project useful, consider giving the repository a star on GitHub!
