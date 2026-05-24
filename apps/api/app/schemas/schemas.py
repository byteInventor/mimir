from pydantic import BaseModel
from typing import Optional

class LLMConfigCreate(BaseModel):
    name: str
    provider_type: str
    base_url: Optional[str] = None
    api_key: Optional[str] = None
    default_chat_model: Optional[str] = None
    default_embedding_model: Optional[str] = None
    temperature: float = 0.2
    max_tokens: int = 1024
    context_window: int = 8192

class KnowledgeBaseCreate(BaseModel):
    name: str
    description: Optional[str] = None

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    llm_config_id: Optional[str] = None
    model: Optional[str] = None
    top_k: int = 8
    temperature: float = 0.2
    stream: bool = False
