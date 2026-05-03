import time
from duckduckgo_search import DDGS

def web_search(query: str, max_results: int = 3, retries: int = 3) -> list[dict]:
    """
    Perform a web search using DuckDuckGo.
    Uses exponential backoff and alternative backends to bypass rate limits.
    """
    for attempt in range(retries):
        try:
            with DDGS() as ddgs:
                # The 'lite' and 'html' backends are much more resistant to rate limits than the default api
                results = list(ddgs.text(query, backend="lite", max_results=max_results))
                if not results:
                    results = list(ddgs.text(query, backend="html", max_results=max_results))
                    
                if results:
                    return [
                        {
                            "title": r.get("title", ""),
                            "url": r.get("href", ""),
                            "content": r.get("body", "")
                        } for r in results
                    ]
        except Exception as e:
            print(f"DuckDuckGo attempt {attempt+1} failed: {e}")
            
        # Exponential backoff before retrying
        time.sleep(2 ** attempt)
        
    print("All search attempts failed due to rate limits.")
    return []
