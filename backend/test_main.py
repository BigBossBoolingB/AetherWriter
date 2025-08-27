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

def test_archetype_anvil_known():
    response = client.post("/archetype/", json={"archetype": "The Rebel"})
    assert response.status_code == 200
    data = response.json()
    assert data["primal_desire"] == "To dismantle an unjust system."
    assert data["foundational_fear"] == "Becoming the oppressor they fought against."
    assert data["fatal_flaw"] == "Self-destruction and alienating allies."

def test_archetype_anvil_unknown():
    response = client.post("/archetype/", json={"archetype": "The Baker"})
    assert response.status_code == 200
    data = response.json()
    assert data["fatal_flaw"] == "Unknown Archetype"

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
