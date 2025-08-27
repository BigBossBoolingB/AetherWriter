from fastapi import FastAPI
from backend.routers import genesis, archetype, loom, weaver

app = FastAPI(
    title="Aether Writer",
    description="A weapon against the chaos of the blank page. Now with a modular architecture.",
    version="0.2.0",
)

# A single root endpoint for basic health checks
@app.get("/")
def read_root():
    return {"message": "The forge is hot. The Aether awaits. The architecture has evolved."}

# Include the routers for each of the core modules
app.include_router(genesis.router)
app.include_router(archetype.router)
app.include_router(loom.router)
app.include_router(weaver.router)
