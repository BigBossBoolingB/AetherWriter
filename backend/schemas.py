from pydantic import BaseModel
from typing import List, Dict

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
