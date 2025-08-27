from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict

# --- Pydantic Models ---

# 1. Genesis Forge
class PrimalSeed(BaseModel):
    seed: str

class NarrativePotential(BaseModel):
    core_conflict: str
    central_questions: List[str]
    potential_genres: List[str]

# 2. Archetype Anvil
class ArchetypeSelection(BaseModel):
    archetype: str

class CharacterCoreDNA(BaseModel):
    primal_desire: str
    foundational_fear: str
    fatal_flaw: str

# 3. Structural Loom
class BlueprintSelection(BaseModel):
    blueprint: str

class Pillar(BaseModel):
    name: str
    description: str

class NarrativeStructure(BaseModel):
    blueprint_name: str
    pillars: List[Pillar]

# 4. Flesh Weaver
class PillarContent(BaseModel):
    pillar_name: str
    skeleton_context: Dict = {}

class WovenScene(BaseModel):
    text: str


app = FastAPI(
    title="Aether Writer",
    description="A weapon against the chaos of the blank page.",
    version="0.0.1",
)

@app.get("/")
def read_root():
    return {"message": "The forge is hot. The Aether awaits."}

# --- API Endpoints ---

@app.post("/genesis", response_model=NarrativePotential, tags=["Core Modules"])
async def genesis_forge(seed: PrimalSeed):
    """
    Explodes a Primal Seed into a cloud of narrative potential.
    """
    # Placeholder logic
    return NarrativePotential(
        core_conflict="Order vs. Chaos",
        central_questions=[
            f"What if {seed.seed} led to a collapse of society?",
            "How does a hero rise from the ashes of this conflict?"
        ],
        potential_genres=["Dystopian", "Sci-Fi", "Thriller"]
    )

@app.post("/archetype", response_model=CharacterCoreDNA, tags=["Core Modules"])
async def archetype_anvil(selection: ArchetypeSelection):
    """
    Forges the immutable psychological core for a chosen archetype.
    """
    archetypes = {
        "The Sovereign": CharacterCoreDNA(
            primal_desire="To maintain absolute control.",
            foundational_fear="Losing power and becoming irrelevant.",
            fatal_flaw="Hubris and inability to trust others."
        ),
        "The Rebel": CharacterCoreDNA(
            primal_desire="To dismantle an unjust system.",
            foundational_fear="Becoming the oppressor they fought against.",
            fatal_flaw="Self-destruction and alienating allies."
        ),
        "The Trickster": CharacterCoreDNA(
            primal_desire="To disrupt the status quo through chaos.",
            foundational_fear="Being ignored or figured out.",
            fatal_flaw="Inability to form genuine connections."
        )
    }
    return archetypes.get(
        selection.archetype,
        CharacterCoreDNA(
            primal_desire="Unknown",
            foundational_fear="Unknown",
            fatal_flaw="Unknown Archetype"
        )
    )

@app.post("/loom", response_model=NarrativeStructure, tags=["Core Modules"])
async def structural_loom(selection: BlueprintSelection):
    """
    Presents the unbreakable pillars of a chosen narrative structure.
    """
    structures = {
        "3-Act Gorilla": NarrativeStructure(
            blueprint_name="3-Act Gorilla",
            pillars=[
                Pillar(name="Act 1: The Setup", description="Introduce the world and characters. The Inciting Incident disrupts the hero's ordinary world."),
                Pillar(name="Act 2: The Confrontation", description="The hero faces rising stakes and obstacles, culminating in a Midpoint Reversal."),
                Pillar(name="Act 3: The Resolution", description="The hero confronts the final antagonist, leading to the Climax and Final Apotheosis.")
            ]
        ),
        "6-Act Dragon": NarrativeStructure(
            blueprint_name="6-Act Dragon",
            pillars=[
                Pillar(name="Pillar 1: Setup", description="..."),
                Pillar(name="Pillar 2: Inciting Incident", description="..."),
                Pillar(name="Pillar 3: Rising Action", description="..."),
                Pillar(name="Pillar 4: Midpoint", description="..."),
                Pillar(name="Pillar 5: Falling Action", description="..."),
                Pillar(name="Pillar 6: Climax & Resolution", description="...")
            ]
        )
    }
    return structures.get(
        selection.blueprint,
        NarrativeStructure(blueprint_name="Unknown", pillars=[])
    )

@app.post("/weaver", response_model=WovenScene, tags=["Core Modules"])
async def flesh_weaver(content: PillarContent):
    """
    Weaves the flesh of prose onto a single, specified pillar of the skeleton.
    """
    # Placeholder logic
    return WovenScene(
        text=f"This is the generated scene for the pillar: '{content.pillar_name}'. It is woven from the context provided: {content.skeleton_context}."
    )
