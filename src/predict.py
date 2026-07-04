# Import required libraries
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# Path to the trained model
MODEL_PATH = "models/bert_fake_news_model"

# Load tokenizer
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)

# Load trained model
model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)

# Set model to evaluation mode
model.eval()


def predict_news(text):
    """
    Predict whether a news article is Fake or Real.
    Returns:
        prediction (str)
        confidence (float)
    """

    # Convert text into BERT tokens
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding="max_length",
        max_length=256
    )

    # Disable gradient calculation
    with torch.no_grad():

        # Pass input through BERT
        outputs = model(**inputs)

    # Get prediction scores
    logits = outputs.logits

    # Convert scores into probabilities
    probabilities = torch.softmax(logits, dim=1)

    # Predicted class
    predicted_class = torch.argmax(probabilities, dim=1).item()

    # Confidence score
    confidence = probabilities[0][predicted_class].item()

    # Convert class into label
    if predicted_class == 0:
        prediction = "Fake"
    else:
        prediction = "Real"

    return prediction, confidence