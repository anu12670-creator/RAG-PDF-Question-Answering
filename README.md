# RAG-Based PDF Question Answering System

## Project Overview
This project is a Retrieval-Augmented Generation (RAG) application that allows users to ask questions about PDF documents and receive context-aware answers using Google's Gemini API.

Instead of generating answers only from general knowledge, the system retrieves relevant information from uploaded or provided documents and uses it to generate responses.

## Key Features
- PDF text extraction
- Text cleaning and preprocessing
- Text chunking
- Embedding generation
- Vector-based document retrieval
- Context-aware question answering
- Gemini API integration
- Interactive Streamlit interface

## Technologies Used
- Python
- Streamlit
- Google Gemini API
- NumPy
- Embeddings
- Vector Search
- PDF Processing

## Project Architecture

1. **PDF Reading:** Extract text from PDF documents.
2. **Text Cleaning:** Remove unnecessary text and prepare the content.
3. **Chunking:** Divide documents into smaller text segments.
4. **Embeddings:** Convert text chunks into numerical representations.
5. **Vector Storage:** Store embeddings for similarity-based retrieval.
6. **Retrieval:** Find relevant document chunks based on user questions.
7. **Generation:** Use Gemini API to generate answers using retrieved context.

## Project Structure

```text
RAG-PDF-Question-Answering/
│
├── documents/
├── src/
├── vectorstore/
├── app.py
├── vector_db.py
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/anu12670-creator/RAG-PDF-Question-Answering.git
```

2. Navigate to the project directory:

```bash
cd RAG-PDF-Question-Answering
```

3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Configure your Gemini API key in a `.env` file. Never upload API keys to GitHub.

5. Run the Streamlit application:

```bash
streamlit run app.py
```

## Sample Dataset
PM-KISAN Revised Operational Guidelines PDF.

## Expected Outcome
The application retrieves relevant information from the document and generates answers based on the retrieved content.

## Future Improvements
- Support for multiple PDF documents.
- Improved retrieval accuracy.
- Enhanced document management.
- Better answer evaluation and source references.

## Author
**Sita Anurag**

GitHub: https://github.com/anu12670-creator
