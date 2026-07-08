import pytest

from src.services.factory import ServiceFactory
from src.services.strategy_service import DataProcessingService, EncryptionStrategy


def test_factory_register_and_resolve_service():
    factory = ServiceFactory()
    service = DataProcessingService(EncryptionStrategy())
    factory.register(service)

    assert factory.resolve("data-processing") is service
    assert factory.registered_services() == ["data-processing"]


def test_factory_unknown_service_raises_clear_error():
    factory = ServiceFactory()

    with pytest.raises(ValueError, match="Unknown service"):
        factory.resolve("missing")
