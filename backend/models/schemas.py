from pydantic import BaseModel
from typing import List

class QueryRequest(BaseModel):
    query: str

class PlannerOutput(BaseModel):
    type: str  # "qa" or "research"
    steps: List[str]

class Source(BaseModel):
    title: str
    url: str
    content: str

class ResearcherOutput(BaseModel):
    sources: List[Source]

class ExtractorOutput(BaseModel):
    claims: List[str]

class VerifiedClaim(BaseModel):
    claim: str
    status: str  # "verified" | "uncertain" | "contradicted"
    confidence: float
    sources: List[str]

class ExecutorOutput(BaseModel):
    answer: str
    summary: str
    confidence: float
