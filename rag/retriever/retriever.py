import numpy as np

from sklearn.metrics.pairwise import cosine_similarity


class DocumentRetriever:

    def __init__(self, embedder):
        self.embedder = embedder
        self.documents = []
        self.embeddings = None

    def add_documents(self, documents):

        if not documents:
            raise ValueError("Cannot index an empty document list.")

        self.documents = documents

        texts = [
            item["text"] if isinstance(item, dict) else item
            for item in documents
        ]

        self.embeddings = self.embedder.generate_embeddings(texts)

        print(f"Successfully indexed {len(documents)} passages.")

    def search(self, query, top_k=5):

        if self.embeddings is None:
            raise ValueError("No documents have been indexed.")

        if not query or not query.strip():
            raise ValueError("Search query cannot be empty.")

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        query_embedding = self.embedder.generate_embeddings([query])

        scores = cosine_similarity(
            query_embedding,
            self.embeddings
        )[0]

        top_k = min(top_k, len(self.documents))

        best_indices = np.argsort(scores)[::-1][:top_k]

        results = []

        for index in best_indices:

            document = self.documents[index]

            if isinstance(document, dict):
                result = document.copy()
            else:
                result = {
                    "text": document,
                    "filename": None,
                    "page_number": None
                }

            result["similarity"] = float(scores[index])

            results.append(result)

        return results