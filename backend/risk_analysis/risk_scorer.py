import re

RISK_KEYWORDS = {
    "Cybersecurity": [
        "cyberattack", "ransomware", "data breach",
        "hacking", "malware"
    ],
    "Geopolitical": [
        "war", "military conflict", "sanctions",
        "invasion", "terrorism"
    ],
    "Financial": [
        "stock crash", "bankruptcy", "financial crisis",
        "market collapse", "inflation"
    ],
    "Environmental": [
        "flood", "flooding", "earthquake",
        "wildfire", "drought", "hurricane",
        "heavy rainfall", "storm"
    ],
    "Supply Chain": [
        "supply disruption", "shortage",
        "shipping delay", "port closure"
    ]
}


def analyze_risk(text):
    text = text.lower()
    detected_risks = []

    for category, keywords in RISK_KEYWORDS.items():
        matched_keywords = [
            keyword for keyword in keywords
            if re.search(r"\b" + re.escape(keyword) + r"\b", text)
        ]

        if matched_keywords:
            detected_risks.append({
                "category": category,
                "matched_keywords": matched_keywords
            })

    return {
        "risk_level": (
            "Potential risk indicators detected"
            if detected_risks
            else "No listed indicators detected"
        ),
        "detected_risks": detected_risks
    }