"""Agent 2: turns search snippets into concise findings.

If OPENAI_API_KEY is configured, uses an OpenAI chat model.
Otherwise, uses a lightweight extractive fallback so the project can run
without a paid API key.
"""
import os
from collections import OrderedDict

class SummarizerAgent:
    def run(self, topic, sources):
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            try:
                from openai import OpenAI
                client = OpenAI(api_key=api_key)
                source_text = "\n".join(
                    f"Title: {s['title']}\nSnippet: {s['snippet']}" for s in sources
                )
                response = client.chat.completions.create(
                    model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
                    temperature=0.2,
                    messages=[
                        {"role": "system", "content": "You are a careful research analyst. Summarize only what the supplied sources support. Note uncertainty and avoid inventing facts."},
                        {"role": "user", "content": f"Topic: {topic}\nCreate 5-8 concise, non-repetitive key findings from these search results:\n{source_text}"}
                    ],
                )
                text = response.choices[0].message.content or ""
                return [line.strip(" •-*0123456789.") for line in text.splitlines() if line.strip()]
            except Exception:
                pass
        # Offline/API-free fallback: deduplicate useful search snippets.
        findings = []
        seen = set()
        for source in sources:
            snippet = " ".join((source.get("snippet") or "").split())
            if not snippet:
                continue
            key = snippet.lower()
            if key not in seen:
                seen.add(key)
                findings.append(f"{snippet} (Source: {source['title']})")
        return findings[:8] or ["Search results did not include enough descriptive text to summarize."]
