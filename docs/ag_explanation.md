# AI & RAG Explanation

## RAG Pipeline

1. Academic sources are ingested from `data/academic_sources.json`.
2. Each source is embedded using OpenAI embeddings (fallback to deterministic embeddings if no key).
3. Assignment topics are embedded and compared via pgvector cosine distance.

## AI Prompting Strategy

The workflow is designed to extract:

- Assignment topic and key themes
- Research questions and academic level
- Source suggestions and citation recommendations

## Plagiarism Detection

Similarity is computed against academic sources using vector similarity, yielding a score and flagged sections.

## Error Handling

The backend always records the assignment and triggers n8n; n8n handles retries and persistence.
