"""Agent 1: searches the web and returns source metadata."""
from duckduckgo_search import DDGS

class ResearchAgent:
    def run(self, topic: str, max_results: int = 5):
        results = []
        with DDGS() as ddgs:
            for item in ddgs.text(topic, max_results=max_results):
                results.append({
                    "title": item.get("title") or "Untitled source",
                    "url": item.get("href") or item.get("url") or "",
                    "snippet": item.get("body") or "",
                })
        return results
