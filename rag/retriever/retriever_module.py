import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


class DocumentRetriever:

    def __init__(self, embedder):
        self.embedder = embedder
        self.documents = []
        self.embeddings = None

    def add_documents(self, documents):

        self.documents = documents

        self.embeddings = self.embedder.generate_embeddings(
            documents
        )

        print(f"Successfully indexed {len(documents)} passages.")

    def search(self, query, top_k=3):

        if self.embeddings is None:
            raise ValueError("No documents have been indexed.")

        query_embedding = self.embedder.generate_embeddings(
            [query]
        )

        scores = cosine_similarity(
            query_embedding,
            self.embeddings
        )[0]

        best_indices = np.argsort(scores)[::-1][:top_k]

        results = []

        for index in best_indices:
            results.append({
                "text": self.documents[index],
                "similarity": float(scores[index])
            })

        return results