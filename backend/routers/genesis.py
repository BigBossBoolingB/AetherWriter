from fastapi import APIRouter
from backend.schemas import PrimalSeed, NarrativePotential
from backend.ai_core.logic import run_genesis_forge

router = APIRouter(
    prefix="/genesis",
    tags=["Genesis Forge"],
)

@router.post("/", response_model=NarrativePotential)
async def genesis_forge_endpoint(seed: PrimalSeed):
    """
    Explodes a Primal Seed into a cloud of narrative potential.
    """
    return run_genesis_forge(seed.seed)
