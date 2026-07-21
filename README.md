# TokenSight AI

**Agentic AI SaaS Platform for Autonomous Research, Analysis & Insights — with real-time token burn tracking and cost savings visibility.**

---

## What TokenSight does

TokenSight runs a 7-agent pipeline (Planner → Research → RAG → Analysis → Memory → Report) on any research query and **shows you exactly how many tokens each step burned, what it cost, how much you saved vs. an expensive baseline, and which models to switch to for even more savings**.

---

## Core Feature: Token Analytics

Every LLM call is automatically tracked by the `TokenTracker` engine. After any analysis run, you get:

| Metric | Example |
|--------|---------|
| Tokens burned | 9,570 tokens |
| Actual cost | $0.029 |
| GPT-4 Turbo baseline | $0.138 |
| **You saved** | **$0.108 (78.4%)** |
| Model recommendations | Switch AnalysisAgent to Gemini Flash → save 96% |

---

## Architecture

```
Frontend (Next.js 14)
  └── /app/page.jsx
       ├── TokenDashboard     — hourly burn charts, cost/savings overview, model pie
       ├── AnalysisPanel      — run queries, see per-run token breakdown live
       ├── ModelComparison    — compare all 14 models by cost for any token count
       └── RecommendationsPanel — personalized model swap suggestions

Backend (FastAPI)
  └── main.py
       ├── /api/v1/analyze         — trigger analysis (sync + async)
       ├── /api/v1/token-analytics — all token tracking endpoints
       └── (+ workflow, reports, tasks, documents, notifications, history)

Token Tracking Layer
  ├── token_tracker/tracker.py         — TokenTracker singleton, records every LLM call
  ├── token_tracker/models_registry.py — 14 models with pricing + task recommendations
  ├── token_tracker/llm_client.py      — OpenAI wrapper that auto-instruments all calls
  └── token_tracker/cost_calculator.py — compare, project, budget-check utilities

Agent Pipeline (LangGraphOrchestrator)
  ├── PlannerAgent    — gpt-4o-mini — task decomposition
  ├── ResearchAgent   — gpt-4o-mini — information gathering
  ├── AnalysisAgent   — gpt-4o      — SWOT, trends, risks, sentiment
  ├── MemoryAgent     — gpt-4o-mini — context storage with LLM summarization
  └── ReportAgent     — gpt-4o      — professional report generation

Tracked Models (14 total)
  Budget:    Llama 3.1 8B, GPT-3.5 Turbo
  Efficient: Gemini 1.5 Flash, Gemini 2.0 Flash, GPT-4o Mini, Llama 3.3 70B, Claude 3.5 Haiku
  Flagship:  GPT-4o, Claude 3.5 Sonnet, Gemini 1.5 Pro
  Premium:   GPT-4 Turbo, Claude 3 Opus
  Reasoning: o1, o3-mini
```

---

## Token Analytics API

```
GET  /api/v1/token-analytics/overview              — global burn stats
GET  /api/v1/token-analytics/session/{session_id}  — per-run breakdown
GET  /api/v1/token-analytics/recommendations       — model swap suggestions + projected savings
GET  /api/v1/token-analytics/models                — all models with pricing
POST /api/v1/token-analytics/compare-models        — cost comparison for given token counts
POST /api/v1/token-analytics/project-cost          — monthly/yearly projection
POST /api/v1/token-analytics/budget-check          — max calls within a dollar budget
GET  /api/v1/token-analytics/savings-summary       — dashboard headline numbers
```

---

## Quick Start

### 1. Backend

```bash
cd backend
pip install -r requirements.txt

# Copy and configure .env
cp ../.env.example ../.env
# Add your OPENAI_API_KEY to .env (works in mock mode without it)

python main.py
# → http://localhost:8000
# → http://localhost:8000/docs   (Swagger UI)
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
# → http://localhost:3000
```

### 3. Verify token tracking works (no API key needed)

```bash
cd backend
python verify.py
```

---

## Mock Mode

If `OPENAI_API_KEY` is not set, TokenSight runs in **mock mode** — all agents return realistic simulated responses with token counts estimated from prompt length. The TokenTracker still records everything, computes real costs, and shows real savings. You can explore the full token analytics UI without spending any money.

---

## Model Strategy (default)

| Agent | Model | Why |
|-------|-------|-----|
| PlannerAgent | gpt-4o-mini | Simple structured output — no need for expensive model |
| ResearchAgent | gpt-4o-mini | Synthesis from docs — fast and cheap |
| AnalysisAgent | gpt-4o | Quality matters here — SWOT/risks need reasoning |
| MemoryAgent | gpt-4o-mini | Summarization only |
| ReportAgent | gpt-4o | Quality report writing |

This default setup saves ~78% vs running everything on GPT-4 Turbo.

---

## Project Structure

```
.
├── backend/
│   ├── main.py
│   ├── config.py
│   ├── requirements.txt
│   ├── verify.py                     ← smoke test
│   ├── token_tracker/
│   │   ├── tracker.py                ← core tracking engine
│   │   ├── models_registry.py        ← 14 models, pricing, task recommendations
│   │   ├── llm_client.py             ← instrumented OpenAI wrapper
│   │   └── cost_calculator.py        ← comparison & projection utilities
│   ├── agents/
│   │   ├── base.py                   ← BaseAgent with self.llm() helper
│   │   ├── planner/agent.py
│   │   ├── research/agent.py
│   │   ├── analysis/agent.py
│   │   ├── memory/agent.py
│   │   └── report/agent.py
│   ├── api/routes/
│   │   ├── analyze.py
│   │   ├── token_analytics.py        ← all token tracking endpoints
│   │   └── (workflow, documents, reports, tasks, notifications, history)
│   ├── workflows/orchestrator.py
│   ├── rag/ (ingestion, retrieval, reranking)
│   └── models/ (database.py, schemas.py)
│
└── frontend/
    ├── app/
    │   ├── layout.jsx
    │   └── page.jsx                  ← main app with tab navigation
    ├── components/
    │   ├── layout/Sidebar.jsx
    │   ├── token/
    │   │   ├── TokenDashboard.jsx    ← main analytics dashboard
    │   │   ├── TokenResultCard.jsx   ← per-run token summary
    │   │   ├── ModelComparison.jsx   ← model cost comparison table
    │   │   └── RecommendationsPanel.jsx ← savings recommendations
    │   └── analysis/
    │       └── AnalysisPanel.jsx     ← query input + results
    └── lib/
        ├── api.js                    ← all API calls
        └── store.js                  ← Zustand state
```
