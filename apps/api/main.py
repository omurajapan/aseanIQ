from fastapi import FastAPI
from routers.projects import router as projects_router
from routers.entities import router as entities_router

app = FastAPI(
    title="Construction Intelligence API",
    version="1.0.0"
)

app.include_router(projects_router, prefix="/projects")
app.include_router(entities_router, prefix="/entities")

@app.get("/")
def health():
    return {"status": "ok"}
