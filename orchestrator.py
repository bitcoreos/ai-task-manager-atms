import random
import asyncio
from .models import Task

class AIOrchestrator:
    async def analyze_task(self, task: Task) -> float:
        """
        Simulates AI analysis of a task to determine its priority score.
        In a real scenario, this would call an LLM API.
        """
        # Simulate network latency
        await asyncio.sleep(0.5)

        # Simple heuristic: check for keywords in title/description
        score = 0.5
        urgent_keywords = ["asap", "urgent", "critical", "deadline", "important"]

        text = (task.title + " " + (task.description or "")).lower()
        if any(kw in text for kw in urgent_keywords):
            score += 0.3

        # Add some randomness to simulate 'AI' nuance
        score += random.uniform(-0.1, 0.1)

        return min(max(score, 0.0), 1.0)

orchestrator = AIOrchestrator()
