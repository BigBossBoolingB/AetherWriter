from fastapi import APIRouter
from backend.schemas import ArchetypeSelection, CharacterCoreDNA
from backend.ai_core.logic import forge_archetype

router = APIRouter(
    prefix="/archetype",
    tags=["Archetype Anvil"],
)

@router.post("/", response_model=CharacterCoreDNA)
async def archetype_anvil_endpoint(selection: ArchetypeSelection):
    """
    Forges the immutable psychological core for a chosen archetype.
    """
    return forge_archetype(selection.archetype)
