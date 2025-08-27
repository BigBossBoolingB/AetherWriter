from fastapi import APIRouter
from backend.schemas import PillarContent, WovenScene
from backend.ai_core.logic import weave_flesh

router = APIRouter(
    prefix="/weaver",
    tags=["Flesh Weaver"],
)

@router.post("/", response_model=WovenScene)
async def flesh_weaver_endpoint(content: PillarContent):
    """
    Weaves the flesh of prose onto a single, specified pillar of the skeleton.
    """
    return weave_flesh(content.pillar_name, content.skeleton_context)
