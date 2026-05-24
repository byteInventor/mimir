# Mimir
Mimir is a self-hostable Retrieval-Augmented Generation (RAG) platform with a web UI and REST APIs.

## Quickstart
1. Copy env: `cp .env.example .env`
2. Start stack: `docker compose up --build`
3. Open web: `http://localhost:3000`
4. API docs: `http://localhost:8000/docs`

## Model configuration examples
### Ollama
- Provider: `ollama`
- Base URL: `http://localhost:11434`
- Chat model: `llama3.1`
- Embedding model: `nomic-embed-text`

### OpenAI-compatible (vLLM/LM Studio/LiteLLM/etc)
- Provider: `openai_compatible`
- Base URL: `http://localhost:8000/v1`
- API key: optional/any value if required
- Chat model: `meta-llama/Llama-3.1-8B-Instruct`
- Embedding model: model supported by endpoint

### OpenAI
- Provider: `openai`
- Base URL: `https://api.openai.com/v1`
- Chat model: user-supplied
- Embedding model: user-supplied

## Provider architecture
- `ChatModelProvider` and `EmbeddingProvider` interfaces are in `packages/mimir-core`.
- Implemented providers: `openai`, `openai_compatible`, `ollama`.
- No hardcoded model usage except `.env.example` defaults.

## API examples
### Upload PDF
`POST /knowledge-bases/{id}/documents/upload` multipart form file.

### Chat
`POST /knowledge-bases/{id}/chat`
```json
{
  "message":"What is our refund policy?",
  "model":"override-model-optional",
  "top_k":8,
  "temperature":0.2
}
```
