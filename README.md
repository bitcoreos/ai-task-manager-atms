# AI-Driven Task Management System (ATMS)

> **Automating the cognitive load of task organization through intelligent prioritization and scheduling.**

---

## 1. Overview

The AI-Driven Task Management System (ATMS) is a sophisticated, scalable Python-based application designed to move beyond static to-do lists. By leveraging Large Language Models (LLMs) and heuristic algorithms, ATMS dynamically prioritizes tasks, suggests optimal scheduling windows based on user energy and deadlines, and provides an extensible hook system for seamless third-party integrations.

## 2. Key Features

- **Dynamic AI Scoring:** Automatically calculates an `ai_priority_score` (0.0 - 1.0) by analyzing semantic urgency, dependency mapping, and historical user behavior.
- **Signal/Hook System:** Event-driven architecture using a `Signal` pattern to trigger external actions (e.g., Slack notifications, Jira logging) on task creation or completion.
- **Contextual Scheduling:** Identifies "Deep Work" windows and batches similar tasks to minimize context-switching costs.
- **FastAPI Backend:** High-performance, asynchronous API layer ensuring responsive interactions even during heavy AI processing.
- **Extensible Architecture:** Plugin-ready design for webhooks and external API connectors.

## 3. Architecture

ATMS follows a modular architecture separating the core engine from the intelligence and integration layers.

```mermaid
graph TD
    User[User/Client] --> API[FastAPI Backend]
    API --> DB[(SQLite/PostgreSQL)]
    API --> Signals[Signal/Hook System]
    API --> Background[Background Tasks]
    Background --> Orchestrator[AI Orchestrator]
    Orchestrator --> LLM[LLM API / Local Llama]
    Signals --> External[Slack/GitHub/Jira]
```

## 4. Installation

### Prerequisites
- Python 3.10+
- Virtual environment (recommended)

### Setup
1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-repo/atms.git
   cd atms
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install fastapi uvicorn sqlalchemy pydantic
   ```

4. **Initialize the database:**
   The system automatically creates the SQLite database (`atms.db`) on the first run.

5. **Run the application:**
   ```bash
   uvicorn atms.main:app --reload
   ```

## 5. API Usage

### Create a New Task

**Request:**
```bash
curl -X 'POST' \
  'http://127.0.0.1:8000/tasks/' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "title": "Finalize Q1 Strategy",
  "description": "Review market trends and finalize the strategic roadmap for Q1.",
  "deadline": "2026-03-31T17:00:00",
  "estimated_minutes": 120,
  "priority": "high",
  "tags": ["strategy", "planning"]
}'
```

**Response:**
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "title": "Finalize Q1 Strategy",
  "ai_priority_score": 0.85,
  "status": "backlog"
}
```

### List All Tasks
```python
import requests

response = requests.get("http://127.0.0.1:8000/tasks/")
tasks = response.json()
for task in tasks:
    print(f"[{task['priority']}] {task['title']} - AI Score: {task['ai_priority_score']}")
```

## 6. Future Roadmap

- [ ] **Phase 2 (Intelligence):** Full integration with OpenAI/Ollama for advanced semantic parsing.
- [ ] **Phase 3 (Scheduling):** Implementation of the 'Deep Work' scheduling algorithm and calendar sync.
- [ ] **Phase 4 (Ecosystem):** Official plugins for Slack, GitHub, and Microsoft Teams.
- [ ] **Vector Memory:** Integration of ChromaDB for long-term task context retrieval.

## 7. License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.
