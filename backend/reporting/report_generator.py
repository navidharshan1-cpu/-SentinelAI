from datetime import datetime
from pathlib import Path


def generate_report(result):

    report_folder = Path("reports")
    report_folder.mkdir(exist_ok=True)

    filename = (
        "SentinelAI_Report_"
        + datetime.now().strftime("%Y%m%d_%H%M%S")
        + ".txt"
    )

    report_path = report_folder / filename

    with open(report_path, "w", encoding="utf-8") as file:

        # Report Header
        file.write("=" * 70 + "\n")
        file.write("SENTINELAI INTELLIGENCE REPORT\n")
        file.write("=" * 70 + "\n\n")

        file.write(
            "Generated: "
            + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            + "\n\n"
        )

        file.write(
            "NOTE: This report contains AI-generated analysis. "
            "Findings require human review.\n\n"
        )

        # Research Question
        file.write("=" * 70 + "\n")
        file.write("1. RESEARCH QUESTION\n")
        file.write("=" * 70 + "\n\n")

        file.write(result.get("question", "Not provided") + "\n\n")

        # AI Analysis
        file.write("=" * 70 + "\n")
        file.write("2. AI ANALYSIS\n")
        file.write("=" * 70 + "\n\n")

        file.write(result.get("answer", "Analysis unavailable") + "\n\n")

        # Risk Analysis
        file.write("=" * 70 + "\n")
        file.write("3. RISK INDICATOR ANALYSIS\n")
        file.write("=" * 70 + "\n\n")

        risk_analysis = result.get("risk_analysis", {})

        file.write(
            "Indicator Status: "
            + risk_analysis.get(
                "risk_level",
                "Risk analysis unavailable"
            )
            + "\n\n"
        )

        detected_risks = risk_analysis.get("detected_risks", [])

        if detected_risks:

            for risk in detected_risks:

                file.write(
                    "Category: "
                    + risk.get("category", "Unknown")
                    + "\n"
                )

                file.write(
                    "Matched Keywords: "
                    + ", ".join(risk.get("matched_keywords", []))
                    + "\n\n"
                )

        else:
            file.write("No listed risk indicators detected.\n\n")

        file.write(
            "Note: Keyword matches are preliminary indicators, "
            "not confirmed threat severity assessments.\n\n"
        )

        # Supporting Evidence
        file.write("=" * 70 + "\n")
        file.write("4. SUPPORTING DOCUMENT EVIDENCE\n")
        file.write("=" * 70 + "\n")

        for index, passage in enumerate(
            result.get("evidence", []),
            start=1
        ):

            file.write(f"\nPassage {index}\n")
            file.write("-" * 45 + "\n")

            file.write(
                "Source: "
                + str(passage.get("filename", "Unknown"))
                + "\n"
            )

            file.write(
                "PDF Page: "
                + str(passage.get("page_number", "Unknown"))
                + "\n"
            )

            file.write(
                "Retrieval Similarity: "
                + str(round(passage.get("similarity", 0), 4))
                + "\n\n"
            )

            file.write(passage.get("text", "") + "\n")

        # Claim Verification
        file.write("\n" + "=" * 70 + "\n")
        file.write("5. NLI CLAIM VERIFICATION\n")
        file.write("=" * 70 + "\n")

        verification = result.get("verification", [])

        if verification:

            for item in verification:

                file.write("\nClaim: " + item.get("claim", "") + "\n")

                file.write(
                    "Entailment Score: "
                    + str(item.get("entailment_score", 0))
                    + "\n"
                )

                file.write(
                    "Contradiction Score: "
                    + str(item.get("contradiction_score", 0))
                    + "\n"
                )

                file.write(
                    "Neutral Score: "
                    + str(item.get("neutral_score", 0))
                    + "\n"
                )

                file.write(
                    "Verification Status: "
                    + item.get("status", "Unknown")
                    + "\n"
                )

                file.write(
                    "Evidence Source: "
                    + str(item.get("source", "Unknown"))
                    + "\n"
                )

                file.write(
                    "Evidence Page: "
                    + str(item.get("page_number", "Unknown"))
                    + "\n"
                )

        else:
            file.write("\nNo claims were available for verification.\n")

        file.write(
            "\nIMPORTANT LIMITATIONS:\n"
            "- NLI scores are model estimates, not factual proof.\n"
            "- Verification covers retrieved passages only.\n"
            "- Retrieval similarity is not factual confidence.\n"
            "- Human review is required for critical decisions.\n"
        )

        # Footer
        file.write("\n" + "=" * 70 + "\n")
        file.write("END OF SENTINELAI REPORT\n")
        file.write("=" * 70 + "\n")

    return str(report_path)