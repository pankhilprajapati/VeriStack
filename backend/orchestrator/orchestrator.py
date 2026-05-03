from backend.models.schemas import QueryRequest, VerifiedClaim
from backend.agents.planner import plan_query
from backend.agents.executor import execute_query
from backend.agents.researcher import research_query
from backend.agents.extractor import extract_claims
from backend.agents.verifier import verify_claims

def run_pipeline(request: QueryRequest) -> dict:
    """
    Main orchestration loop for VeriStack AI.
    """
    # 1. Plan
    plan = plan_query(request.query)
    
    # 2. Research
    research_results = research_query(request.query, plan.type)
    
    # 3. Extract Claims
    # Combine the content from all sources to extract all claims at once.
    combined_content = "\n\n".join([f"Source: {s.title}\n{s.content}" for s in research_results.sources])
    
    atomic_claims = []
    if combined_content.strip():
        extracted_claims_output = extract_claims(combined_content)
        atomic_claims = extracted_claims_output.claims
        
    # 4. Verify Claims
    # The Verifier Agent evaluates the extracted atomic claims against the raw source content.
    if atomic_claims:
        verified_claims = verify_claims(atomic_claims, research_results.sources)
    else:
        verified_claims = [
            VerifiedClaim(
                claim="No sources or claims were found for this query.",
                status="verified",
                confidence=1.0,
                sources=[]
            )
        ]
    
    # 5. Execute
    final_output = execute_query(request.query, verified_claims)
    
    # 6. Return formatted response
    return {
        "plan": plan.model_dump(),
        "answer": final_output.answer,
        "summary": final_output.summary,
        "confidence": final_output.confidence,
        "extracted_claims": atomic_claims,
        "verified_claims": [c.model_dump() for c in verified_claims],
        "sources_retrieved": [s.model_dump() for s in research_results.sources]
    }
