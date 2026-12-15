from rag.document_processor.loader import load_pdf

pdf_path = "datasets/sample_report.pdf"

try:
    result = load_pdf(pdf_path)

    print("PDF loaded successfully!")
    print("Filename:", result["filename"])
    print("Total pages:", result["total_pages"])
    print("\nExtracted text:")
    print(result["text"][:1000])

except Exception as error:
    print("Error:", error)