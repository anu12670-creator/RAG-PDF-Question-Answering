
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Step 1: Read cleaned text
with open("documents/cleaned_text.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Step 2: Divide text into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_text(text)

print("Total chunks:", len(chunks))

# Step 3: Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Step 4: Convert chunks into embeddings
embeddings = model.encode(chunks)

# Step 5: Display results
print("Embeddings created successfully!")
print("Number of embeddings:", len(embeddings))
print("Vector dimensions:", len(embeddings[0]))

# Step 6: Save chunks and embeddings
import os
import json
import numpy as np

os.makedirs("vectorstore", exist_ok=True)

with open("vectorstore/chunks.json", "w", encoding="utf-8") as file:
    json.dump(chunks, file, ensure_ascii=False, indent=2)

np.save("vectorstore/embeddings.npy", embeddings)

print("Chunks and embeddings saved successfully!")
