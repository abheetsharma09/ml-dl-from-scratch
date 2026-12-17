"""Views for the SMS Spam Classifier website."""
from pathlib import Path
import pickle
import re

from django.shortcuts import render

# Load the saved vectorizer and Naive Bayes model once when the server starts.
MODEL_PATH = Path(__file__).resolve().parent / "model_pkl" / "model_NB.pkl"
with open(MODEL_PATH, "rb") as file:
    loaded_payload = pickle.load(file)

loaded_vectorizer = loaded_payload["vectorizer"]
loaded_model = loaded_payload["model"]


def _vectorize(text):
    """Apply preprocessing and vectorize an SMS message."""
    cleaned_text = text.lower().strip()
    cleaned_text = re.sub(r"\s+", " ", cleaned_text)
    return loaded_vectorizer.transform([cleaned_text])


def predict_message(text):
    """Predict whether an SMS message is 'Spam' or 'Ham' (Not Spam)."""
    vectorized_text = _vectorize(text)
    prediction = loaded_model.predict(vectorized_text)[0]
    return "Spam" if prediction == 1 else "Ham"


def predict_with_confidence(text):
    """Return ('Spam' or 'Ham', confidence_percent)."""
    vectorized_text = _vectorize(text)
    probabilities = loaded_model.predict_proba(vectorized_text)[0]
    prediction = loaded_model.predict(vectorized_text)[0]
    label = "Spam" if prediction == 1 else "Ham"
    confidence = round(max(probabilities) * 100)
    return label, confidence


def home(request):
    """Show the gamified SMS scanner and display the prediction when submitted."""
    message = ""
    prediction = None
    confidence = None

    if request.method == "POST":
        message = request.POST.get("message", "").strip()
        if message:
            prediction, confidence = predict_with_confidence(message)

    return render(
        request,
        "home.html",
        {
            "message": message,
            "prediction": prediction,
            "confidence": confidence,
        },
    )
