from classifier import classify_news

news_articles = [
    "The government announced new international trade policies.",
    "Manchester City defeated Arsenal in the football final.",
    "Microsoft announced a new artificial intelligence platform.",
    "Global stock markets increased following economic growth."
]

for article in news_articles:

    result = classify_news(article)

    print("\nNews:", article)
    print("Category:", result["category"])
    print("Confidence:", result["confidence"], "%")