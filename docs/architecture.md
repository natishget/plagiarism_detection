# Architecture

## Overview

This project provides a FastAPI backend and an n8n workflow to ingest student assignments, run a RAG-based analysis, and store results in PostgreSQL with pgvector.

## Components

- **FastAPI backend**: Handles authentication, file uploads, and exposes analysis/source endpoints.
- **n8n**: Orchestrates extraction, RAG enrichment, AI analysis, and result persistence.
- **PostgreSQL + pgvector**: Stores users, assignments, analysis results, and vector embeddings for academic sources.

## Data Flow

1. Student authenticates via `/auth/login` and receives a JWT.
2. Student uploads a file to `/upload` with the JWT.
3. Backend saves the file, creates an `assignments` row, and triggers the n8n webhook with metadata and a shared file path.
4. n8n reads the file, extracts text, queries the vector DB, runs analysis, and stores results into `analysis_results`.
5. Client fetches results via `/analysis/{assignment_id}`.

## Storage

- **uploads/**: Shared volume between backend and n8n for file access.
- **academic_sources**: Pre-seeded with sample sources and embeddings.

## Security

- JWT-based authentication protects `/upload` and `/analysis` endpoints.
