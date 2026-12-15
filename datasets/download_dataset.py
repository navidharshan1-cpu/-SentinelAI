from datasets import load_dataset

print("Downloading AG News dataset...")

dataset = load_dataset("fancyzhx/ag_news")

print("\nDataset downloaded successfully!")
print(dataset)

print("\nTraining example:")
print(dataset["train"][0])

print("\nDataset splits:")
for split in dataset:
    print(split, len(dataset[split]))

dataset.save_to_disk("datasets/ag_news")

print("\nDataset saved to SentinelAI/datasets/ag_news")