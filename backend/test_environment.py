import torch
import transformers
import pandas as pd
import sklearn
import fastapi
import streamlit
import openai
import azure.identity
import azure.search.documents
import azure.storage.blob

print("===== SENTINELAI ENVIRONMENT CHECK =====")

print("PyTorch:", torch.__version__)
print("Transformers:", transformers.__version__)
print("Pandas:", pd.__version__)
print("Scikit-learn:", sklearn.__version__)
print("FastAPI:", fastapi.__version__)
print("Streamlit:", streamlit.__version__)
print("OpenAI SDK:", openai.__version__)

print("\nAll core libraries imported successfully!")