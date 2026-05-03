from backend.models.schemas import ResearcherOutput, Source
from backend.tools.retrieval import web_search
from backend.tools.gemini_client import generate_structured_response
from pydantic import BaseModel

class OptimizedQuery(BaseModel):
    search_query: str

OPTIMIZATION_PROMPT = """
You are a Search Optimization Agent.
Convert the user's conversational query into a concise search engine query.
Remove conversational filler like "Explain", "What is", "How does", etc.

User Query: {query}
"""

def research_query(query: str, query_type: str) -> ResearcherOutput:
    """
    Takes the user query, optimizes it, and retrieves relevant web sources.
    """
    # 1. Optimize the query using the LLM to get better search engine results
    prompt = OPTIMIZATION_PROMPT.format(query=query)
    optimized = generate_structured_response(prompt=prompt, schema=OptimizedQuery)
    clean_query = optimized.search_query
    
    # 2. Fetch results
    max_results = 3 if query_type == "qa" else 5
    raw_results = web_search(clean_query, max_results=max_results)
    
    sources = []
    for r in raw_results:
        sources.append(Source(
            title=r["title"],
            url=r["url"],
            content=r["content"]
        ))
        
    return ResearcherOutput(sources=sources)
