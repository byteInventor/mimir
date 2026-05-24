from abc import ABC, abstractmethod
from typing import Any, Iterable

class ChatModelProvider(ABC):
    @abstractmethod
    def chat(self, messages, model, temperature, max_tokens, stream=False, extra_params=None): ...
    @abstractmethod
    def stream_chat(self, messages, model, temperature, max_tokens, extra_params=None) -> Iterable[dict]: ...
    def list_models(self): return []
    def validate_model(self, model_name): return True

class EmbeddingProvider(ABC):
    @abstractmethod
    def embed_text(self, text, model=None): ...
    @abstractmethod
    def embed_batch(self, texts, model=None): ...
    def list_models(self): return []
    def validate_model(self, model_name): return True
