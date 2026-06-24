# TokenSight AI - An Agentic AI SaaS Platform

An end-to-end AI-native SaaS platform that autonomously researches, analyzes, remembers, and generates actionable insights for users.

## Project Overview

TokenSight AI demonstrates modern AI engineering concepts including:
- **Agentic AI** - Multiple specialized agents working together
- **Advanced RAG** - Hybrid search, multi-query retrieval, reranking
- **Autonomous Agents** - Task decomposition, workflow automation
- **LangGraph Orchestration** - Graph-based agent coordination
- **Model Context Protocol** - Standardized AI-tool integration
- **AI-native Product Development** - Building AI-first applications

## Architecture

### Technology Stack
- **Frontend**: Next.js + Tailwind CSS + ShadCN UI
- **Backend**: FastAPI + LangGraph + LangChain
- **Database**: PostgreSQL + pgvector
- **Cache**: Redis
- **Storage**: MinIO (S3-compatible)
- **Task Queue**: Celery
- **Containerization**: Docker + Docker Compose

### System Components

```
Frontend (Next.js)
       ↓
FastAPI Backend
       ↓
LangGraph Orchestrator
       ↓
┌─────────────────────────────────┐
│  Planner → Research → RAG       │
│  Analysis → Memory → Report     │
│  Automation → Notifications     │
└─────────────────────────────────┘
       ↓
MCP Layer (Gmail, GitHub, Slack, Google Drive)
       ↓
┌─────────────────────────────────┐
│  PostgreSQL | Redis | MinIO    │
└─────────────────────────────────┘
```

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+
- Python 3.11+

### Local Development

1. **Clone and setup**:
```bash
cd TokenSight
cp .env.example .env
```

2. **Start with Docker Compose**:
```bash
docker-compose up -d
```

3. **Access the application**:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- MinIO Console: http://localhost:9001 (user: minioadmin, password: minioadmin)

### Local Development (Without Docker)

**Backend**:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

**Frontend**:
```bash
cd frontend
npm install
npm run dev
```

## Project Structure

```
tokensight/
├── frontend/                 # Next.js frontend application
│   ├── components/          # React components
│   ├── lib/                 # Utilities (API client, store)
│   ├── styles/              # CSS files
│   └── package.json
├── backend/                 # FastAPI backend
│   ├── agents/              # AI agents
│   │   ├── planner/         # Task decomposition
│   │   ├── research/        # Information gathering
│   │   ├── analysis/        # Insight generation
│   │   ├── memory/          # Context storage
│   │   └── report/          # Report generation
│   ├── rag/                 # Advanced RAG system
│   │   ├── ingestion/       # Data pipeline
│   │   ├── retrieval/       # Hybrid search
│   │   └── reranking/       # Relevance ranking
│   ├── mcp/                 # Model Context Protocol servers
│   │   ├── servers/         # Gmail, GitHub, Slack, Google Drive
│   │   └── router.py        # MCP request router
│   ├── api/                 # REST API routes
│   │   └── routes/          # Individual route modules
│   ├── models/              # Database models & schemas
│   ├── workflows/           # LangGraph orchestration
│   └── config.py            # Configuration management
├── docker/                  # Docker related files
│   ├── Dockerfile.backend
│   └── Dockerfile.frontend
├── docker-compose.yml       # Docker Compose configuration
├── .env                     # Environment variables
└── README.md               # This file
```

## API Endpoints

### Analysis
- `POST /api/v1/analyze` - Start analysis task
- `GET /api/v1/tasks` - List tasks
- `GET /api/v1/tasks/{task_id}` - Get task details

### Workflows
- `POST /api/v1/workflow/create` - Create workflow
- `GET /api/v1/workflows` - List workflows

### Documents
- `POST /api/v1/documents/upload` - Upload document
- `GET /api/v1/documents` - List documents

### Reports
- `GET /api/v1/reports` - List reports
- `GET /api/v1/reports/{report_id}` - Get report

### Notifications
- `GET /api/v1/notifications` - List notifications
- `POST /api/v1/notifications` - Send notification

### History
- `GET /api/v1/history` - Get user history

## Agent System

### Planner Agent
Decomposes complex queries into executable tasks.

### Research Agent
Gathers information from multiple sources through MCP.

### Analysis Agent
Performs SWOT, trend, risk, and sentiment analysis.

### Memory Agent
Stores and retrieves user context and preferences.

### Report Agent
Generates professional reports in multiple formats.

## Advanced RAG System

- **Hybrid Search**: Combines semantic vector search with keyword search
- **Multi-Query Retrieval**: Generates multiple search queries automatically
- **Context Reranking**: Ranks documents by relevance
- **Context Compression**: Removes unnecessary information

## Workflow Automation

Users can create recurring tasks:
- Scheduled searches and analysis
- Event-triggered workflows
- Automated monitoring
- Notification delivery

## Development Roadmap

- [ ] Connect to real LLMs (OpenAI, Claude)
- [ ] Implement full MCP server integrations
- [ ] Add vector database functionality
- [ ] Create comprehensive test suite
- [ ] Build frontend dashboard
- [ ] Implement authentication & authorization
- [ ] Add file upload & processing
- [ ] Create workflow builder UI
- [ ] Implement memory persistence
- [ ] Add analytics & monitoring

## Environment Variables

See `.env.example` for all configuration options.

**Key variables**:
- `OPENAI_API_KEY` - OpenAI API key
- `DATABASE_URL` - PostgreSQL connection string
- `REDIS_URL` - Redis connection string
- `STORAGE_TYPE` - File storage backend (minio or s3)

## Testing

```bash
cd backend
pytest
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

For questions or issues, please open a GitHub issue or contact the maintainers.

---

**Built with modern AI engineering principles for autonomous intelligence.**
