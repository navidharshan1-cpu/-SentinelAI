from backend.reporting.report_generator import generate_report

sample_result = {
    "question": "What cybersecurity risks are discussed?",
    "answer": "The report discusses vulnerabilities, threat actor activities and incident response recommendations.",
    "evidence": [
        {
            "text": "CISA recommends vulnerability management and prioritisation of emergency patches.",
            "similarity": 0.85
        },
        {
            "text": "Organisations should maintain incident response plans.",
            "similarity": 0.78
        }
    ],
    "verification": [
        {
            "claim": "CISA recommends vulnerability management.",
            "support_ratio": 0.75,
            "status": "Potentially supported"
        }
    ]
}

report_path = generate_report(sample_result)

print("SentinelAI report generated successfully!")
print("Report location:", report_path)