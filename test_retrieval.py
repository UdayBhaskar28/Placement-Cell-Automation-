import os
import json
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

BASE_DIR = r"e:\Placement Cell\backend"
VECTOR_STORE_DIR = os.path.join(BASE_DIR, "faiss_index")

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vector_store = FAISS.load_local(VECTOR_STORE_DIR, embeddings, allow_dangerous_deserialization=True)

query = "What is the average package for SDE roles?"
docs = vector_store.similarity_search(query, k=25)

print(f"Query: {query}")
print(f"Retrieved {len(docs)} documents.\n")
for i, doc in enumerate(docs):
    print(f"--- Doc {i+1} (Source: {doc.metadata.get('source')}) ---")
    print(doc.page_content)
    print()
