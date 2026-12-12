
from retrieval import search_documents
from gemini_llm import generate_answer


def rag_pipeline(question):

    # Step 1: Retrieve relevant document chunks
    results = search_documents(question, top_k=3)

    # Step 2: Combine retrieved chunks into context
    documents = results["documents"][0]
    context = "\n\n".join(documents)

    # Step 3: Send context and question to Gemini
    answer = generate_answer(question, context)

    return answer


# Test the complete RAG pipeline
if __name__ == "__main__":

    question = "How much money do eligible farmers receive every year?"

    print("\nUser Question:")
    print(question)

    answer = rag_pipeline(question)

    print("\nRAG Answer:")
    print(answer)
