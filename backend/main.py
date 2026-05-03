from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.models.schemas import QueryRequest

app = FastAPI(title="VeriStack AI API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from backend.orchestrator.orchestrator import run_pipeline

@app.post("/query")
def process_query(request: QueryRequest):
    result = run_pipeline(request)
    return {"status": "success", "data": result}

@app.get("/health")
async def health_check():
    return {"status": "ok"}
