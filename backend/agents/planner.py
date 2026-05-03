from backend.tools.gemini_client import generate_structured_response
from backend.models.schemas import PlannerOutput

PLANNER_PROMPT = """
You are the Planner Agent for VeriStack AI.
Your job is to classify the user's query and define the execution steps.

Classification Type:
- "qa": If the query is a specific factual question.
- "research": If the query requires deep summarization or analysis of a broad topic.

Execution Steps:
Always return the following exact list of steps: ["retrieve", "extract", "verify", "generate"]

Query: {query}
"""

def plan_query(query: str) -> PlannerOutput:
    """
    Takes a user query, classifies it, and determines the execution steps.
    """
    prompt = PLANNER_PROMPT.format(query=query)
    result = generate_structured_response(prompt=prompt, schema=PlannerOutput)
    return result
