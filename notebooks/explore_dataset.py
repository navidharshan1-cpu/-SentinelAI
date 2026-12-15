from datasets import load_from_disk
import pandas as pd
import matplotlib.pyplot as plt

print("Loading SentinelAI dataset...")

dataset = load_from_disk("datasets/ag_news")

df = dataset["train"].to_pandas()

# Category names
categories = {
    0: "World",
    1: "Sports",
    2: "Business",
    3: "Sci/Tech"
}

df["category"] = df["label"].map(categories)

print("\nDataset Information")
print(df.info())

print("\nCategory Distribution")
print(df["category"].value_counts())

print("\nMissing Values")
print(df.isnull().sum())

print("\nSample News Articles")

for i in range(5):
    print("\nCategory:", df.iloc[i]["category"])
    print("Article:", df.iloc[i]["text"])

# Visualisation
df["category"].value_counts().plot(kind="bar")

plt.title("AG News Category Distribution")
plt.xlabel("Category")
plt.ylabel("Number of Articles")
plt.tight_layout()

plt.savefig("datasets/category_distribution.png")
plt.show()

print("\nDataset exploration completed!")
