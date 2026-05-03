from typing import List
from backend.models.schemas import VerifiedClaim, Source
from backend.tools.gemini_client import generate_structured_response
from pydantic import BaseModel

class VerifierOutput(BaseModel):
    verified_claims: List[VerifiedClaim]

VERIFIER_PROMPT = """
You are the Verifier Agent for VeriStack AI.
You will be given a list of atomic claims and a set of source documents.
For each claim, evaluate whether the provided sources support it, contradict it, or if there is not enough information to tell.

Source Documents:
{sources_text}

Claims to Verify:
{claims_list}

For each claim, you must return:
- claim: The exact text of the claim.
- status: "verified" (if supported), "contradicted" (if opposed), or "uncertain" (if not enough info).
- confidence: A float between 0.0 and 1.0 representing your confidence in this status.
- sources: A list of URLs from the provided sources that were used to make this determination. If uncertain, leave empty.
"""

def verify_claims(claims: List[str], sources: List[Source]) -> List[VerifiedClaim]:
    """
    Takes a list of atomic claims and cross-references them against retrieved sources to assign a verification status.
    """
    if not claims:
        return []
        
    if not sources:
        # If no sources, all claims are uncertain
        return [VerifiedClaim(claim=c, status="uncertain", confidence=1.0, sources=[]) for c in claims]
        
    sources_text = ""
    for s in sources:
        sources_text += f"URL: {s.url}\nContent: {s.content}\n\n"
        
    claims_list = "\n".join([f"- {c}" for c in claims])
    
    prompt = VERIFIER_PROMPT.format(sources_text=sources_text, claims_list=claims_list)
    
    result = generate_structured_response(prompt=prompt, schema=VerifierOutput)
    return result.verified_claims
