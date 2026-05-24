import httpx
from .base import ChatModelProvider, EmbeddingProvider

class OpenAICompatibleProvider(ChatModelProvider, EmbeddingProvider):
    def __init__(self, base_url: str, api_key: str | None = None, provider_label: str = "openai_compatible"):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.provider_label = provider_label

    def _headers(self):
        h = {"Content-Type": "application/json"}
        if self.api_key:
            h["Authorization"] = f"Bearer {self.api_key}"
        return h

    def chat(self, messages, model, temperature, max_tokens, stream=False, extra_params=None):
        payload = {"messages": messages, "model": model, "temperature": temperature, "max_tokens": max_tokens, "stream": stream}
        if extra_params:
            payload.update(extra_params)
        r = httpx.post(f"{self.base_url}/chat/completions", json=payload, headers=self._headers(), timeout=60)
        r.raise_for_status()
        return r.json()

    def stream_chat(self, messages, model, temperature, max_tokens, extra_params=None):
        payload = {"messages": messages, "model": model, "temperature": temperature, "max_tokens": max_tokens, "stream": True}
        if extra_params:
            payload.update(extra_params)
        with httpx.stream("POST", f"{self.base_url}/chat/completions", json=payload, headers=self._headers(), timeout=60) as r:
            r.raise_for_status()
            for line in r.iter_lines():
                if line:
                    yield {"delta": line}

    def embed_text(self, text, model=None):
        return self.embed_batch([text], model=model)[0]

    def embed_batch(self, texts, model=None):
        r = httpx.post(f"{self.base_url}/embeddings", json={"input": texts, "model": model}, headers=self._headers(), timeout=60)
        r.raise_for_status()
        data = r.json()["data"]
        return [d["embedding"] for d in data]
