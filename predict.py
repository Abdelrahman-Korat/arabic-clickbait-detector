
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "arabic_clickbait_detector.pkl"

THRESHOLD = 0.5064

model = joblib.load(MODEL_PATH)


def predict_clickbait(title):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("Please enter a valid Arabic title.")

    probability = model.predict_proba([title])[0]

    clickbait_index = list(model.classes_).index(1)
    clickbait_probability = probability[clickbait_index]

    prediction = int(clickbait_probability >= THRESHOLD)

    return {
        "prediction": "Clickbait" if prediction == 1 else "Normal",
        "clickbait_probability": round(float(clickbait_probability), 4),
        "confidence": (
            "High" if clickbait_probability >= 0.80 or clickbait_probability <= 0.20
            else "Medium" if clickbait_probability >= 0.65 or clickbait_probability <= 0.35
            else "Low"
        )
    }


if __name__ == "__main__":
    title = input("Enter an Arabic title: ")

    result = predict_clickbait(title)

    print("\\nPrediction:", result["prediction"])
    print("Clickbait Probability:", result["clickbait_probability"])
    print("Confidence:", result["confidence"])
