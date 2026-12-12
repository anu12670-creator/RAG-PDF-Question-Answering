
import chromadb
import json
import numpy as np

# Step 1: Connect to ChromaDB
client = chromadb.PersistentClient(
    path="vectorstore/chroma_db"
)

# Step 2: Create collection
collection = client.get_or_create_collection(
    name="government_schemes"
)

# Step 3: Load text chunks
with open("vectorstore/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

# Step 4: Load embeddings
embeddings = np.load("vectorstore/embeddings.npy")

# Step 5: Check data
print("Number of chunks:", len(chunks))
print("Number of embeddings:", len(embeddings))

if len(chunks) != len(embeddings):
    raise ValueError("Chunks and embeddings count do not match!")

# Step 6: Store data in ChromaDB
collection.upsert(
    ids=[str(i) for i in range(len(chunks))],
    documents=chunks,
    embeddings=embeddings.tolist()
)

# Step 7: Verify storage
print("\nEmbeddings stored successfully!")
print("Total records in database:", collection.count())
