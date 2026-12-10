from langchain_huggingface import HuggingFaceEmbeddings
print("Starting embeddings initialization...")
try:
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    print("Embeddings initialized successfully.")
except Exception as e:
    print(f"Error: {e}")
