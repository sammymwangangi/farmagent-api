# FarmAgent 🌾

Agricultural specialist booking platform connecting farmers with verified experts.

## Features

- 🤖 AI-powered specialist matching
- 💰 Escrow-based secure payments
- ⏰ Deferred service validation
- 📱 Real-time updates via WebSockets
- 🔒 Role-based access control
- 📊 Trust scoring system

## Tech Stack

- **Backend**: FastAPI + Python 3.11
- **Database**: PostgreSQL + PostGIS
- **Cache**: Redis
- **Payments**: Pesapal + M-PESA
- **Background Jobs**: Celery

## Quick Start

### Prerequisites

- Python 3.11+
- Docker & Docker Compose
- Poetry

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd farmagent
```

2. Copy environment file:
```bash
cp .env.example .env
```

3. Install dependencies:
```bash
poetry install
```

4. Start services:
```bash
docker-compose up -d postgres redis
```

5. Run migrations:
```bash
poetry run alembic upgrade head
```

6. Start the application:
```bash
poetry run uvicorn app.main:app --reload
```

7. Visit http://localhost:8000/api/docs for API documentation

## Project Structure

```
app/
├── domain/          # Business logic & entities
├── application/     # Use cases & services
├── infrastructure/  # External integrations
├── presentation/    # API routes & WebSockets
└── shared/          # Utilities

workers/             # Background tasks
tests/               # Test suite
```

## Development

### Run tests:
```bash
poetry run pytest
```

### Format code:
```bash
poetry run black app/
poetry run ruff check app/ --fix
```

### Type checking:
```bash
poetry run mypy app/
```

## Deployment

Build Docker image:
```bash
docker build -t farmagent:latest .
```

Run with docker-compose:
```bash
docker-compose up -d
```

## Environment Variables

See `.env.example` for all configuration options.

## License

MIT
