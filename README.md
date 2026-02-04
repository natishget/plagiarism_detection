# Academic Assignment Helper & Plagiarism Detector

## Overview

FastAPI backend + n8n workflow for assignment uploads, RAG-based source suggestions, and plagiarism analysis stored in PostgreSQL with pgvector.

## Services

- **backend**: FastAPI API with JWT authentication
- **postgres**: PostgreSQL with pgvector
- **n8n**: Workflow automation

## Setup

```bash
cp .env.example .env
docker compose up -d --build
```

Optional services (pgAdmin + Redis):

```bash
docker compose --profile optional up -d
```

## Auth

```bash
curl -X POST "http://localhost:8000/auth/register" \
	-H "Content-Type: application/json" \
	-d '{"email":"student@test.com","password":"password","full_name":"Test User","student_id":"S123"}'

curl -X POST "http://localhost:8000/auth/login" \
	-H "Content-Type: application/json" \
	-d '{"email":"student@test.com","password":"password"}'
```

## Upload

```bash
curl -X POST "http://localhost:8000/upload/" \
	-H "Authorization: Bearer <token>" \
	-F "file=@/path/to/file.pdf"
```

## Analysis

```bash
curl -H "Authorization: Bearer <token>" \
	"http://localhost:8000/analysis/<assignment_id>"
```

## n8n Webhook

- Path: `/webhook/assignment`
- Use **Read file(s) from disk** with:
  - `{{$json["file_path"]}}`

## Useful Commands

```bash
docker logs -f plagirismassignment-backend-1
docker compose up -d --build
docker compose up -d backend
docker compose down -v
docker ps --format 'table {{.Names}}\t{{.Ports}}\t{{.Status}}'
```

## Documentation

- `docs/architecture.md`
- `docs/security.md`
- `docs/ag_explanation.md`
