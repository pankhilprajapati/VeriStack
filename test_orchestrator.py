from backend.models.schemas import QueryRequest
from backend.orchestrator.orchestrator import run_pipeline

request = QueryRequest(query="Explain Raft consensus algorithm")
try:
    result = run_pipeline(request)
    print("SUCCESS")
    print(result)
except Exception as e:
    import traceback
    traceback.print_exc()
