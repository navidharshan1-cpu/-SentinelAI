from risk_analysis.risk_scorer import analyze_risk

news_articles = [
    "A major company suffered a ransomware attack exposing customer data.",
    "Heavy rainfall caused severe flooding in several cities.",
    "Global stock markets increased following positive economic growth.",
    "Military conflict has increased tensions between neighbouring countries."
]

for article in news_articles:
    print("\nNews:", article)

    result = analyze_risk(article)

    print("Risk analysis:", result)
    print("-" * 60)