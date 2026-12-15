import re

from backend.llm.ollama_client import generate_response
from backend.verification.claim_verifier import verify_evidence


def answer_question(question, retrieved_passages):

    context_parts = []
    evidence_map = {}

    for index, item in enumerate(retrieved_passages, start=1):

        evidence_id = f"E{index}"

        filename = item.get("filename", "Unknown")
        page_number = item.get("page_number", "Unknown")

        evidence_map[evidence_id] = {
            "filename": filename,
            "page_number": page_number
        }

        context_parts.append(
            f"""
[{evidence_id}]
Source: {filename}
Page: {page_number}

Document text:
{item['text']}
"""
        )

    context = "\n".join(context_parts)

    prompt = f"""
You are SentinelAI, an evidence-based cybersecurity intelligence analyst.

Answer the question using ONLY the supplied document passages.

STRICT RULES:

1. Never invent facts, vulnerabilities, dates or statistics.
2. Every factual finding must be supported by a supplied passage.
3. Do not combine unrelated recommendations.
4. Do not repeat the same recommendation.
5. Do not invent recommendations.
6. Distinguish documented incidents from potential risks.
7. Do not claim that a vulnerability exists unless the evidence supports it.
8. Do not claim that the entire report lacks information when only selected passages are provided.
9. Do not invent evidence IDs.
10. Cite each factual finding using the evidence ID of the passage that directly supports it.
11. If multiple passages support a finding, cite each relevant evidence ID.
12. If no passage supports a finding, state that evidence is insufficient.
13. Do not use an evidence ID merely because its passage discusses a related topic.

DOCUMENT EVIDENCE:

{context}

USER QUESTION:

{question}

RESPONSE STRUCTURE:

1. EXECUTIVE SUMMARY
Provide a concise summary supported by the evidence.

2. KEY FINDINGS
List documented findings with evidence IDs.

3. CYBERSECURITY RISKS
Separate observed incidents from potential risks.
Cite the supporting evidence.

4. RECOMMENDATIONS
List only recommendations explicitly present in the passages.
Avoid duplicates.
Cite each recommendation separately.

5. EVIDENCE LIMITATIONS
Explain what cannot be established from the retrieved passages.

CITATION RULE:

Use ONLY this citation format:
[E1]
[E2]

Do not write filenames or page numbers yourself.
SentinelAI will attach the correct source and page automatically.

Accuracy is more important than answer length.
"""

    print("\nGenerating evidence-based analysis...")

    answer = generate_response(prompt)

    # Convert evidence IDs into actual PDF citations.
    def replace_evidence_id(match):

        evidence_id = match.group(1)

        if evidence_id not in evidence_map:
            return match.group(0)

        source = evidence_map[evidence_id]

        return (
            f"[Source: {source['filename']}, "
            f"Page: {source['page_number']}]"
        )

    answer = re.sub(
        r"\[(E\d+)\]",
        replace_evidence_id,
        answer
    )

    print("\nVerifying generated claims...")

    verification = verify_evidence(
        answer,
        retrieved_passages
    )

    return {
        "question": question,
        "answer": answer,
        "evidence": retrieved_passages,
        "verification": verification
    }