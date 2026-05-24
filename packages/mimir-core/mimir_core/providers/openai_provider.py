from .openai_compatible import OpenAICompatibleProvider

class OpenAIProvider(OpenAICompatibleProvider):
    def __init__(self, api_key: str, base_url: str = "https://api.openai.com/v1"):
        super().__init__(base_url=base_url, api_key=api_key, provider_label="openai")
