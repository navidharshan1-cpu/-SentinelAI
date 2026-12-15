from pathlib import Path

from rag.document_processor.loader import load_pdf
from rag.embeddings.embedder import TextEmbedder
from rag.retriever.retriever import DocumentRetriever


# 1. Load the CISA PDF
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PDF_PATH = PROJECT_ROOT / "datasets" / "sample_report.pdf"

print("\nLoading CISA report...")

document = load_pdf(PDF_PATH)

print("PDF loaded:", document["filename"])
print("Pages:", document["total_pages"])


# 2. Split extracted text into passages
text = document["text"]

chunk_size = 500
overlap = 100

chunks = [
    text[i:i + chunk_size]
    for i in range(0, len(text), chunk_size - overlap)
    if text[i:i + chunk_size].strip()
]

print("\nTotal passages:", len(chunks))


# 3. Generate embeddings
embedder = TextEmbedder()


# 4. Index passages
retriever = DocumentRetriever(embedder)

retriever.add_documents(chunks)


# 5. Ask a question
question = "What cybersecurity threats and vulnerabilities are discussed in this report?"

print("\nQuestion:", question)

results = retriever.search(question, top_k=3)


# 6. Display retrieved evidence
print("\nMOST RELEVANT PASSAGES")

for number, result in enumerate(results, start=1):

    print(f"\nPassage {number}")
    print("Similarity:", round(result["similarity"], 4))
    print("Text:", result["text"])
    print("-" * 60)