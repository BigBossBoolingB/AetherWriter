from fastapi import APIRouter
from backend.schemas import BlueprintSelection, NarrativeStructure
from backend.ai_core.logic import generate_loom_structure

router = APIRouter(
    prefix="/loom",
    tags=["Structural Loom"],
)

@router.post("/", response_model=NarrativeStructure)
async def structural_loom_endpoint(selection: BlueprintSelection):
    """
    Presents the unbreakable pillars of a chosen narrative structure.
    """
    return generate_loom_structure(selection.blueprint)
