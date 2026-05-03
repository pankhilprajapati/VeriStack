from backend.tools.gemini_client import generate_structured_response
from backend.models.schemas import ExtractorOutput

EXTRACTOR_PROMPT = """
You are the Claim Extractor Agent for VeriStack AI.
Your job is to read the provided source text and break it down into a list of atomic, individual claims.

An atomic claim is a single, distinct fact or assertion that can be independently verified.
Rules:
- Do not include conversational filler or compound sentences. 
- Break complex sentences into multiple simple claims.
- Ensure each claim makes sense on its own out of context (e.g. replace "It" with the actual noun).

Source Text:
{content}
"""

def extract_claims(content: str) -> ExtractorOutput:
    """
    Takes a block of text and extracts atomic, verifiable claims from it.
    """
    prompt = EXTRACTOR_PROMPT.format(content=content)
    result = generate_structured_response(prompt=prompt, schema=ExtractorOutput)
    return result
