from mimir_core.providers.base import ChatModelProvider, EmbeddingProvider


def test_provider_interfaces_have_methods():
    assert hasattr(ChatModelProvider, 'chat')
    assert hasattr(ChatModelProvider, 'stream_chat')
    assert hasattr(EmbeddingProvider, 'embed_text')
    assert hasattr(EmbeddingProvider, 'embed_batch')
