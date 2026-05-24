from mimir_core.providers.ollama import OllamaProvider

def test_ollama_provider_url():
    p = OllamaProvider()
    assert p.base_url.endswith('/v1')
