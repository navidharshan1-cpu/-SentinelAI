import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = str(PROJECT_ROOT / "models" / "text_classifier")

CATEGORIES = ["World", "Sports", "Business", "Sci/Tech"]

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

print("Loading SentinelAI BERT model...")

tokenizer = AutoTokenizer.from_pretrained(
    "google-bert/bert-base-uncased"
)

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_PATH
)

model.to(device)
model.eval()

print("SentinelAI BERT loaded successfully!")


def classify_news(text):

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=128
    )

    inputs = {
        key: value.to(device)
        for key, value in inputs.items()
    }

    with torch.no_grad():
        outputs = model(**inputs)

    probabilities = torch.softmax(outputs.logits, dim=1)

    prediction = torch.argmax(probabilities, dim=1).item()

    return {
        "category": CATEGORIES[prediction],
        "confidence": round(
            probabilities[0][prediction].item() * 100, 2
        )
    }