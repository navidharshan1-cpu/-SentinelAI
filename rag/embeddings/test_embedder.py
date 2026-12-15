from rag.embeddings.embedder import TextEmbedder

embedder = TextEmbedder()

texts = [
    "A company suffered a ransomware cyberattack.",
    "Hackers encrypted company files and demanded money.",
    "Football teams competed in an international tournament."
]

embeddings = embedder.generate_embeddings(texts)

print("\nEmbedding shape:", embeddings.shape)

print("\nSimilarity between sentences:")

similarity = embeddings @ embeddings.T

print(similarity)