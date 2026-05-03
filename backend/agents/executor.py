from backend.tools.gemini_client import generate_structured_response
from backend.models.schemas import ExecutorOutput, VerifiedClaim
from typing import List

EXECUTOR_PROMPT = """
You are the Executor Agent for VeriStack AI.
Your job is to generate a final answer and summary based on the original user query and the verified claims provided.
Only use information supported by the "verified" claims. If claims are "contradicted" or "uncertain", mention that there is conflicting or lacking evidence.
Assign an overall confidence score between 0.0 and 1.0 based on the confidence of the verified claims.

Original Query: {query}

Verified Claims:
{claims_text}
"""

def execute_query(query: str, verified_claims: List[VerifiedClaim]) -> ExecutorOutput:
    """
    Takes the original query and verified claims to generate the final response.
    """
    claims_text = "\n".join([
        f"- Claim: {c.claim} | Status: {c.status} | Confidence: {c.confidence}" 
        for c in verified_claims
    ])
    
    prompt = EXECUTOR_PROMPT.format(query=query, claims_text=claims_text)
    result = generate_structured_response(prompt=prompt, schema=ExecutorOutput)
    return result
