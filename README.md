# RAG AI Assistant

## Project Outline
This project implements a Retrieval-Augmented Generation (RAG) AI assistant specifically designed to answer questions based on a provided student handbook. 

**What it is about:**
1. **Document Processing**: It ingests a PDF document (`handbook.pdf`), extracts the text, and splits it into manageable chunks.
2. **Vector Database**: It generates semantic embeddings using HuggingFace models and stores them efficiently in a ChromaDB vector database.
3. **Intelligent Retrieval**: When a question is asked, it searches the database for the most relevant context.
4. **LLM Generation**: It uses Langchain to pass the retrieved context to an LLM (like OpenAI's GPT-3.5) to synthesize a precise, accurate answer.
5. **REST API**: It wraps this entire pipeline into a clean FastAPI REST application, making it easy to integrate with frontend applications or workflow automation tools like n8n.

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
