
import httpx
from app.core.config import settings

async def search_web(query: str) -> str:
    if not settings.tavily_api_key:
        raise RuntimeError("Web search is not configured. Add TAVILY_API_KEY in backend environment.")
    async with httpx.AsyncClient(timeout=20) as client:
        response = await client.post(
            "https://api.tavily.com/search",
            json={"api_key": settings.tavily_api_key, "query": query, "search_depth": "basic", "max_results": 5}
        )
        response.raise_for_status()
        payload = response.json()
    results = payload.get("results", [])
    if not results:
        return "No web results found."
    return "\n".join(
        f"- {item.get('title', 'Untitled')}\n  URL: {item.get('url', '')}\n  Summary: {item.get('content', '')}"
        for item in results
    )
