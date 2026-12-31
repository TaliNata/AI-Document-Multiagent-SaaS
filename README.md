
# AI Document Multiagent SaaS

A multi-tenant SaaS platform for document processing, analysis, and AI-powered interactions.

The project is being rebuilt incrementally, starting with its backend foundation, authentication, database architecture, and tenant data isolation.

## Current Implementation

### Backend

- FastAPI application
- Asynchronous SQLAlchemy
- PostgreSQL database
- Pydantic Settings for configuration
- Alembic database migrations

### Authentication & Security

- User registration and login
- JWT-based authentication
- Password hashing with Argon2
- Protected API endpoints
- Active user validation

### Multi-Tenancy

- Organization-based data ownership
- Organization and user relationships
- PostgreSQL Row-Level Security (RLS)
- Tenant context established from authenticated JWT claims
- Database policies for tenant data isolation

### Database Models

The current database schema includes:

- Organizations
- Users
- Documents
- Conversations
- Messages
- Document chunks
- Document entities

## Technology Stack

- Python 3.12
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- PyJWT
- pwdlib (Argon2)
- Pydantic Settings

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
│   └── versions/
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

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/TaliNata/AI-Document-Multiagent-SaaS.git
cd AI-Document-Multiagent-SaaS
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Configure the following variables:

```env
APP_NAME=AI Document Multiagent SaaS
DEBUG=True
DATABASE_URL=postgresql+asyncpg://...
APP_DATABASE_URL=postgresql+asyncpg://...
SECRET_KEY=your-secret-key
```

Use your own PostgreSQL credentials and a securely generated secret key.

### 5. Run database migrations

```bash
alembic upgrade head
```

### 6. Start the application

```bash
python -m uvicorn app.main:app --reload
```

API documentation:

<http://127.0.0.1:8000/docs>

Health check:

<http://127.0.0.1:8000/health>

## Development Roadmap

The platform is being rebuilt in stages:

- [x] Initial FastAPI application
- [x] PostgreSQL database setup
- [x] SQLAlchemy data models
- [x] Initial Alembic migration
- [x] User registration and authentication
- [x] JWT-based access control
- [x] Multi-tenant database architecture
- [x] PostgreSQL Row-Level Security
- [ ] Document upload and storage
- [ ] Document parsing pipeline
- [ ] Vector database integration
- [ ] RAG-based document search
- [ ] Multi-agent orchestration
- [ ] AI-powered document analysis
- [ ] Frontend integration
- [ ] Automated testing

## Project Status

The backend foundation, authentication, and initial multi-tenant database architecture have been implemented.

Document processing and AI agent functionality are planned for subsequent development stages.
