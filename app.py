print("✅ app.py is running")

# Import Flask modules
from flask import Flask, render_template, request

# Import prediction function
from src.predict import predict_news

# Import database functions
from src.database import (
    create_database,
    save_prediction,
    get_predictions
)

# Create database and table when the app starts
create_database()

# Create Flask application
app = Flask(__name__)


# ---------------------------------
# Home Page
# ---------------------------------
@app.route("/", methods=["GET", "POST"])
def home():

    # Variables
    prediction = None
    confidence = None
    news = ""

    # If form submitted
    if request.method == "POST":

        # Read textarea
        news = request.form["news"]

        # Predict
        prediction, confidence = predict_news(news)

        # Save prediction
        save_prediction(
            news,
            prediction,
            confidence
        )

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence,
        news=news
    )


# ---------------------------------
# Prediction History Page
# ---------------------------------
@app.route("/history")
def history():

    predictions = get_predictions()

    return render_template(
        "history.html",
        predictions=predictions
    )


# ---------------------------------
# Run Flask Application
# ---------------------------------
if __name__ == "__main__":
    app.run(debug=True)