import re
import torch

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

MODEL_NAME = "typeform/distilbert-base-uncased-mnli"

_tokenizer = None
_model = None


def load_nli_model():

    global _tokenizer, _model

    if _model is None:

        print("Loading NLI verification model...")

        _tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

        _model = AutoModelForSequenceClassification.from_pretrained(
            MODEL_NAME
        )

        _model.eval()

        print("NLI model loaded successfully!")


def check_claim(claim, evidence):

    load_nli_model()

    inputs = _tokenizer(
        evidence,
        claim,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    with torch.no_grad():
        outputs = _model(**inputs)

    probabilities = torch.softmax(
        outputs.logits,
        dim=-1
    )[0]

    labels = {
        str(label).upper(): index
        for index, label in _model.config.id2label.items()
    }

    return {
        "entailment_score": round(
            float(probabilities[labels["ENTAILMENT"]]), 4
        ),
        "contradiction_score": round(
            float(probabilities[labels["CONTRADICTION"]]), 4
        ),
        "neutral_score": round(
            float(probabilities[labels["NEUTRAL"]]), 4
        )
    }


def classify_claim(scores):

    entailment = scores["entailment_score"]
    contradiction = scores["contradiction_score"]

    if entailment >= 0.75 and entailment > contradiction:
        return "Supported"

    if contradiction >= 0.85 and contradiction > entailment:
        return "Contradicted"

    return "Not enough evidence"


def extract_claims(answer):
    
    # Remove citations in square brackets and parentheses.
    answer = re.sub(
        r"\s*[\[(]\s*Source:.*?\.pdf,\s*Page:\s*\d+\s*[\])]",
        "",
        answer,
        flags=re.IGNORECASE
    )

    claims = []

    for line in answer.splitlines():

        line = line.strip()

        if not line or line.startswith("#"):
            continue

        line = re.sub(
            r"^\s*(?:[-*•]|\d+[.)])\s*",
            "",
            line
        )

        line = line.replace("**", "").strip()

        if not line:
            continue

        sentences = re.split(
            r"(?<=[.!?])\s+(?=[A-Z0-9])",
            line
        )

        for sentence in sentences:

            claim = sentence.strip()

            if len(claim.split()) >= 5:
                claims.append(claim)

    return claims


def verify_evidence(answer, retrieved_passages):

    if not retrieved_passages:
        return []

    claims = extract_claims(answer)

    results = []

    for claim in claims:

        passage_results = []

        for passage in retrieved_passages:

            scores = check_claim(
                claim,
                passage["text"]
            )

            passage_results.append({
                **scores,
                "filename": passage.get("filename"),
                "page_number": passage.get("page_number")
            })

        # Select the passage with the strongest entailment.
        best_support = max(
            passage_results,
            key=lambda item: item["entailment_score"]
        )

        # Use contradiction from the SAME passage.
        # Do not combine unrelated passage scores.
        final_scores = {
            "entailment_score": best_support["entailment_score"],
            "contradiction_score": best_support["contradiction_score"],
            "neutral_score": best_support["neutral_score"]
        }

        status = classify_claim(final_scores)

        results.append({
            "claim": claim,
            "support_ratio": final_scores["entailment_score"],
            "entailment_score": final_scores["entailment_score"],
            "contradiction_score": final_scores["contradiction_score"],
            "neutral_score": final_scores["neutral_score"],
            "status": status,
            "source": best_support["filename"],
            "page_number": best_support["page_number"]
        })

    return results