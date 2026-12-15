from backend.llm.ollama_client import generate_response

question = "Explain ransomware attacks in simple terms."

print("Connecting to SentinelAI LLM...")

answer = generate_response(question)

print("\nLlama 3.2 Response:")
print(answer)