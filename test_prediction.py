# Import the prediction function
from src.predict import predict_news

# Sample news article
news = """
NASA successfully launched a new satellite to monitor climate change.
"""

# Get prediction
prediction, confidence = predict_news(news)

# Print result
print("Prediction :", prediction)
print("Confidence :", round(confidence * 100, 2), "%")