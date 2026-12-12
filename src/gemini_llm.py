
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file!")

# Connect to Gemini
client = genai.Client(api_key=API_KEY)

# Generate answer
def generate_answer(question, context):

    prompt = f"""
You are a helpful assistant for the PM-KISAN government scheme.

Answer the user's question using ONLY the information
provided in the context below.

If the answer is not available in the context, say:
"The provided document does not contain this information."

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


# Test Gemini connection
if __name__ == "__main__":

    question = "How much money do farmers receive every year?"

    context = """
    Under the PM-KISAN scheme, eligible farmers receive
    Rs. 6000 per year in three equal instalments of Rs. 2000.
    """

    answer = generate_answer(question, context)

    print("\nGemini Answer:\n")
    print(answer)
