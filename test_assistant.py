import pytest
from fastapi.testclient import TestClient
from main import app
import json

client = TestClient(app)

# 10 Meaningful Questions
QUESTIONS = [
    "What is the attendance requirement?",
    "What happens if I plagiarize?",
    "What are the library hours on weekends?",
    "Do I need to pay for gym membership?",
    "Where is the health center located?",
    "What percentage is required for an A grade?",
    "Can I park my car on campus?", # Not in handbook, should return answer not available
    "What time does the cafeteria open?", # Not in handbook
    "Is the health center open at night?",
    "What happens if my attendance is below 80%?"
]

def test_ask_endpoint_valid_requests():
    print("\n--- Running 10 Meaningful Tests ---\n")
    for q in QUESTIONS:
        response = client.post("/ask", json={"question": q})
        assert response.status_code == 200
        data = response.json()
        
        assert "answer" in data
        assert "source" in data
        
        print(f"Question: {q}")
        print(f"Source/Page: {data['source']}")
        print(f"Answer: {data['answer']}")
        print("-" * 30)

def test_ask_endpoint_empty_request():
    response = client.post("/ask", json={"question": ""})
    assert response.status_code == 400
    assert response.json()["detail"] == "Question cannot be empty."

def test_ask_endpoint_invalid_json():
    # Sending missing fields
    response = client.post("/ask", json={"wrong_field": "test"})
    assert response.status_code == 422 # FastAPI standard for unprocessable entity validation error
