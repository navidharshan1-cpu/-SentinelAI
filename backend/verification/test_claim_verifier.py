from backend.verification.claim_verifier import check_claim


evidence = """
Organizations should establish a vulnerability management plan.
They should prioritize patching known exploited vulnerabilities.
"""

test_claims = [
    "Organizations should establish a vulnerability management plan.",
    "Organizations should ignore known exploited vulnerabilities.",
    "Organizations should build a new football stadium."
]

print("\n===== SENTINELAI NLI VERIFICATION TEST =====")

for claim in test_claims:

    print("\nClaim:", claim)

    result = check_claim(claim, evidence)

    print("Status:", result["status"])
    print("Entailment:", result["entailment_score"])
    print("Contradiction:", result["contradiction_score"])
    print("Neutral:", result["neutral_score"])

print("\n===== TEST COMPLETED =====")