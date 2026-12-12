
import chromadb
from sentence_transformers import SentenceTransformer

# 1. Connect to existing ChromaDB
client = chromadb.PersistentClient(
    path="vectorstore/chroma_db"
)

# 2. Access existing collection
collection = client.get_collection(
    name="government_schemes"
)

# 3. Load embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# 4. Create search function
def search_documents(question, top_k=3):

    # Convert question into embedding
    question_embedding = model.encode(question).tolist()

    # Search similar documents
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k
    )

    return results


# 5. Test the search
if __name__ == "__main__":

    question = "How much money do farmers receive every year?"

    results = search_documents(question)

    print("\nUser Question:", question)
    print("\nRelevant Documents:\n")

    for i, document in enumerate(results["documents"][0]):
        print(f"Result {i+1}:")
        print(document)
        print("-" * 50)
