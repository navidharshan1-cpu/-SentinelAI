from pathlib import Path

from backend.reporting.report_generator import generate_report
from backend.risk_analysis.risk_scorer import analyze_risk
from backend.llm.rag_assistant import answer_question

from rag.document_processor.loader import load_pdf
from rag.embeddings.embedder import TextEmbedder
from rag.retriever.retriever import DocumentRetriever


def main():

    print("\n===== SENTINELAI STARTED =====")

    # 1. Load PDF
    project_root = Path(__file__).resolve().parent.parent
    pdf_path = project_root / "datasets" / "sample_report.pdf"

    print("\n[1] Loading PDF...")
    document = load_pdf(pdf_path)
    text = document["text"]

    print("PDF loaded:", document["filename"])
    print("Total pages:", document["total_pages"])

    # 2. Split document into page-aware passages
    print("\n[2] Splitting document...")

    chunk_size = 500
    overlap = 100

    chunks = []

    for page in document["pages"]:

        page_text = page["text"]

        for i in range(0, len(page_text), chunk_size - overlap):

            chunk_text = page_text[i:i + chunk_size]

            if chunk_text.strip():

                chunks.append({
                    "filename": page["filename"],
                    "page_number": page["page_number"],
                    "text": chunk_text
                })

    print("Total passages:", len(chunks))

    # 3. Generate embeddings
    print("\n[3] Loading embedding model...")
    embedder = TextEmbedder()

    # 4. Index documents
    print("\n[4] Indexing passages...")
    retriever = DocumentRetriever(embedder)
    retriever.add_documents(chunks)

    # 5. Search evidence
    question = (
        "What vulnerabilities and cybersecurity recommendations "
        "are discussed in this report?"
    )

    print("\n[5] Searching for evidence...")
    evidence = retriever.search(question, top_k=5)

    # 6. Generate AI answer
    print("\n[6] Generating SentinelAI answer...")
    result = answer_question(question, evidence)

    # 7. Analyze risk indicators
    print("\n[7] Analyzing risk indicators...")
    risk_result = analyze_risk(text + "\n" + result["answer"])

    print("\nRISK ANALYSIS:")
    print(risk_result)

    # 8. Generate report
    print("\n[8] Generating intelligence report...")

    report_result = {
        **result,
        "risk_analysis": risk_result
    }

    report_path = generate_report(report_result)

    print("\nREPORT CREATED:", report_path)

    # 9. Display AI analysis
    print("\n===== SENTINELAI INTELLIGENCE RESPONSE =====")
    print(result["answer"])

    # 10. Display supporting evidence with page numbers
    print("\n===== SUPPORTING EVIDENCE =====")

    for index, passage in enumerate(evidence, start=1):

        print(f"\nPassage {index}")
        print("Source:", passage["filename"])
        print("Page:", passage["page_number"])
        print("Similarity:", round(passage["similarity"], 3))
        print("Text:", passage["text"])

    # 11. Claim verification
    print("\n===== CLAIM VERIFICATION =====")

    for item in result.get("verification", []):

        print("\nClaim:", item["claim"])
        print("Support ratio:", item["support_ratio"])
        print("Status:", item["status"])

    print("\n===== SENTINELAI COMPLETED =====")


if __name__ == "__main__":
    main()