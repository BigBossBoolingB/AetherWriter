from fastapi.testclient import TestClient
from .main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "The forge is hot. The Aether awaits. The architecture has evolved."}

def test_genesis_forge():
    response = client.post("/genesis/", json={"seed": "A king's ambition"})
    assert response.status_code == 200
    data = response.json()
    assert data["core_conflict"] == "Order vs. Chaos"
    assert "What if A king's ambition led to a collapse of society?" in data["central_questions"]
    assert "Dystopian" in data["potential_genres"]

import json
from unittest.mock import patch, MagicMock

def test_archetype_anvil_success():
    # Patch the OpenAI class where it is looked up (in the logic module)
    with patch('backend.ai_core.logic.OpenAI') as mock_openai_class:
        # Create a mock instance for the client
        mock_client_instance = MagicMock()
        mock_openai_class.return_value = mock_client_instance

        # Configure the mock to return a successful, structured response
        mock_response_content = {
            "primal_desire": "To break free from all constraints.",
            "foundational_fear": "Being powerless and controlled by a system.",
            "fatal_flaw": "A tendency towards self-destruction in the name of freedom."
        }
        mock_completion = MagicMock()
        mock_completion.choices[0].message.content = json.dumps(mock_response_content)
        mock_client_instance.chat.completions.create.return_value = mock_completion

        # Call the endpoint
        response = client.post("/archetype/", json={"archetype": "The Anarchist"})

        # Assertions
        assert response.status_code == 200
        data = response.json()
        assert list(data.keys()) == ["primal_desire", "foundational_fear", "fatal_flaw"]
        assert isinstance(data["primal_desire"], str)
        assert data["primal_desire"] == "To break free from all constraints."


def test_archetype_anvil_api_error():
    # Patch the OpenAI class to simulate a failure during the API call
    with patch('backend.ai_core.logic.OpenAI') as mock_openai_class:
        # Create a mock instance
        mock_client_instance = MagicMock()
        mock_openai_class.return_value = mock_client_instance

        # Configure the create method on the mock instance to raise an exception
        mock_client_instance.chat.completions.create.side_effect = Exception("OpenAI API is down")

        # Call the endpoint
        response = client.post("/archetype/", json={"archetype": "The Hierophant"})

        # Assert that our error handling in logic.py works correctly
        assert response.status_code == 200
        data = response.json()
        assert data["primal_desire"] == "Error generating desire"
        assert data["foundational_fear"] == "Error generating fear"
        assert data["fatal_flaw"] == "Error generating flaw"


def test_structural_loom():
    response = client.post("/loom/", json={"blueprint": "3-Act Gorilla"})
    assert response.status_code == 200
    data = response.json()
    assert data["blueprint_name"] == "3-Act Gorilla"
    assert len(data["pillars"]) == 3
    assert data["pillars"][0]["name"] == "Act 1: The Setup"

def test_flesh_weaver():
    response = client.post("/weaver/", json={"pillar_name": "The Confrontation", "skeleton_context": {"character": "The Rebel"}})
    assert response.status_code == 200
    data = response.json()
    assert "'The Confrontation'" in data["text"]
    assert "{'character': 'The Rebel'}" in data["text"]
