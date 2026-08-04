# RAG AI Assistant

This project is a Retrieval-Augmented Generation (RAG) AI assistant that answers questions based on a student handbook. It parses a PDF, chunks the text, creates embeddings, stores them in ChromaDB, and uses Langchain with an LLM to generate precise answers to questions.

It exposes a REST API via FastAPI, designed for integration with automation tools like n8n.

## Features
- **Part 1 (Processing):** Loads a PDF (`handbook.pdf`), splits into chunks, generates embeddings (`all-MiniLM-L6-v2`), and saves to Chroma DB.
- **Part 2 (Retrieval):** Embeds a question, searches for relevant chunks, and queries an LLM to generate an answer.
- **Part 3 (API):** Provides a POST `/ask` endpoint returning structured JSON.
- **Part 4 (Testing):** Extensive unit testing (`pytest`) covering 10 diverse questions and edge cases.
- **Part 5 (n8n Readiness):** Cleanly documented, well-typed REST API with graceful error handling.

## Requirements
- Python 3.10+
- (Optional but recommended) OpenAI API Key for high-quality LLM answers. (The system uses a mock response if not provided).

## Setup
1. Clone this repository or copy the folder.
2. Ensure you have `handbook.pdf` in the root folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file (copy `.env.example`) and add your API keys:
   ```env
   OPENAI_API_KEY=your_openai_key_here
   ```

## Running the API
Start the FastAPI server:
```bash
uvicorn main:app --reload
```
The API will be available at `http://localhost:8000/ask`.

Example Request:
```bash
curl -X POST "http://localhost:8000/ask" \
     -H "Content-Type: application/json" \
     -d '{"question": "What is the attendance requirement?"}'
```

## Running the Tests
To evaluate the system as per Part 4, run the included `pytest` suite. It tests 10 meaningful questions and validates JSON error handling.
```bash
pytest -s test_assistant.py
```
*(Note: `-s` ensures the console output is visible so you can see the Question, Source, and Answer clearly!)*
