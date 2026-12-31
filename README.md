# AI Document Multiagent SaaS

A multi-tenant SaaS platform for intelligent document processing, analysis, and AI-powered interactions.

The platform is designed to help organizations upload documents, extract information, analyze content, and interact with their documents through specialized AI agents.

## Core Features

### Backend

- FastAPI application
- Asynchronous SQLAlchemy
- PostgreSQL database
- Alembic database migrations
- Pydantic settings and validation

### Authentication & Security

- JWT-based authentication
- Secure password hashing with Argon2
- User registration and login
- Protected API endpoints
- Tenant-aware authentication
- PostgreSQL Row-Level Security (RLS)
- Separate application and database administrator credentials

### Multi-Tenant Architecture

- Organization-based data model
- Organization and user relationships
- Tenant context management
- Database-level row access policies
- Data separation between organizations

### Document Processing Architecture

The platform is designed around specialized agents:

- **Chat Agent** — interacts with users and answers questions.
- **Analyst Agent** — analyzes document content and extracts insights.
- **Generator Agent** — generates structured content and documents.
- **Search Agent** — retrieves relevant information using RAG.

## Technology Stack

| Area | Technologies |
| --- | --- |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Authentication | JWT, Argon2 |
| AI Orchestration | LangGraph, LangChain |
| Vector Search | Qdrant |
| Task Processing | Celery, Redis |
| Frontend | React, TypeScript |
| Infrastructure | Docker |

*Technologies listed for the planned architecture are not necessarily integrated into the current application.*

## Project Structure

```text
AI Document Multiagent SaaS/
├── app/
│   ├── api/
│   ├── agents/
│   ├── services/
│   ├── models/
│   ├── schemas/
│   └── core/
├── migrations/
├── showcase/
├── tests/
├── frontend/
├── infra/
├── scripts/
├── .env
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | `/auth/register` | Register a new organization and user |
| POST | `/auth/login` | Authenticate and obtain an access token |
| GET | `/auth/me` | Retrieve the current authenticated user |
| GET | `/` | Application information |
| GET | `/health` | Health check |

Interactive API documentation is available through Swagger UI at `/docs`.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/TaliNata/AI-Document-Multiagent-SaaS.git
cd AI-Document-Multiagent-SaaS
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
APP_NAME=AI Document Multiagent SaaS
DEBUG=True
DATABASE_URL=postgresql+asyncpg://postgres:YOUR_PASSWORD@localhost:5432/ai_document_saas
APP_DATABASE_URL=postgresql+asyncpg://ai_app_user:YOUR_PASSWORD@localhost:5432/ai_document_saas
SECRET_KEY=YOUR_SECRET_KEY
```

### 5. Prepare the database

Create the PostgreSQL database and application database role before running migrations. Configure the required database privileges.

Apply migrations:

```bash
alembic upgrade head
```

### 6. Start the application

```bash
python -m uvicorn app.main:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## Development Roadmap

- [x] Backend foundation
- [x] PostgreSQL integration
- [x] Database models and migrations
- [x] JWT authentication
- [x] Password hashing
- [x] Multi-tenant data model
- [x] PostgreSQL Row-Level Security policies
- [ ] Document upload and storage
- [ ] Document parsing and processing pipeline
- [ ] Vector search and RAG
- [ ] Multi-agent orchestration
- [ ] Frontend application
- [ ] Automated testing and deployment

## Project Goal

Build a secure, scalable, multi-tenant AI SaaS platform that combines document processing, intelligent search, and specialized AI agents into a unified application.
