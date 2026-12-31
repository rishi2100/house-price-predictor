
from flask import Flask, render_template, request
import pandas as pd
import joblib
from pathlib import Path

app = Flask(__name__)

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Load trained ML model
model_path = BASE_DIR / "models" / "house_price_model.pkl"
model = joblib.load(model_path)

# Load dataset to get neighborhood options
df = pd.read_csv(BASE_DIR / "dataset" / "train.csv")

neighborhoods = sorted(
    df["Neighborhood"].dropna().unique().tolist()
)


@app.route("/", methods=["GET", "POST"])
def home():

    prediction = None
    error = None

    if request.method == "POST":

        try:
            # Collect input values from HTML form
            overall_qual = int(request.form["overall_qual"])
            living_area = int(request.form["living_area"])
            garage_cars = int(request.form["garage_cars"])
            basement_area = int(request.form["basement_area"])
            full_bath = int(request.form["full_bath"])
            year_built = int(request.form["year_built"])
            neighborhood = request.form["neighborhood"]

            # Validate neighborhood
            if neighborhood not in neighborhoods:
                raise ValueError("Invalid neighborhood selected.")

            # Create DataFrame for prediction
            input_data = pd.DataFrame({
                "OverallQual": [overall_qual],
                "GrLivArea": [living_area],
                "GarageCars": [garage_cars],
                "TotalBsmtSF": [basement_area],
                "FullBath": [full_bath],
                "YearBuilt": [year_built],
                "Neighborhood": [neighborhood]
            })

            # Predict house price
            prediction = model.predict(input_data)[0]

            prediction = round(float(prediction), 2)

        except Exception as e:
            error = str(e)

    return render_template(
        "index.html",
        neighborhoods=neighborhoods,
        prediction=prediction,
        error=error, current_year=__import__("datetime").date.today().year, form_data=request.form or dict(overall_qual=7, living_area=1800, garage_cars=2, basement_area=900, full_bath=2, year_built=2005)
    )


if __name__ == "__main__":
    app.run(debug=True)
