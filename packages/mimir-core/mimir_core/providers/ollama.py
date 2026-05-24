from .openai_compatible import OpenAICompatibleProvider

class OllamaProvider(OpenAICompatibleProvider):
    def __init__(self, base_url: str = "http://ollama:11434", api_key: str | None = None):
        super().__init__(base_url=f"{base_url.rstrip('/')}/v1", api_key=api_key, provider_label="ollama")
