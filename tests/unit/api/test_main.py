#!/usr/bin/env python
# tests/unit/api/test_main.py
# Unit tests for API endpoints

import os
import sys
import pytest
from fastapi.testclient import TestClient

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))

# Import the FastAPI app
from api.main import app

# Create test client
client = TestClient(app)

def test_read_root():
    """Test the root endpoint."""
    response = client.get("/")
    
    # Check status code
    assert response.status_code == 200
    
    # Check response content
    data = response.json()
    assert "name" in data
    assert data["name"] == "LinguaSign API"
    assert "version" in data

def test_translate(tmp_path):
    """Test the translation endpoint."""
    # Create a test file
    test_file = tmp_path / "test_video.mp4"
    test_file.write_bytes(b"test video content")

    # Make the request
    with open(test_file, "rb") as f:
        response = client.post(
            "/api/v1/translate",
            files={"file": ("test_video.mp4", f, "video/mp4")}
        )

    # Check status code
    assert response.status_code == 200

    # Check response content
    data = response.json()
    assert "text" in data
    assert "confidence" in data
    assert isinstance(data["confidence"], float)

def test_get_signs():
    """Test the get signs endpoint."""
    response = client.get("/api/v1/signs")
    
    # Check status code
    assert response.status_code == 200
    
    # Check response content
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
    
    # Check the structure of the first item
    first_item = data[0]
    assert "id" in first_item
    assert "name" in first_item
    assert "description" in first_item

def test_missing_file():
    """Test translation endpoint with missing file."""
    # Make the request without a file
    response = client.post("/api/v1/translate")
    
    # Check status code
    assert response.status_code == 422  # Unprocessable Entity
