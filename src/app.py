import os

from src.services.auth_service import JWTAuthService
from src.services.factory import ServiceFactory
from src.services.strategy_service import (
    CompressionStrategy,
    DataProcessingService,
    EncryptionStrategy,
)

DATA_STREAM = [78, 82, 91, 65, 40, 99, 88]


def build_factory() -> ServiceFactory:
    factory = ServiceFactory()
    factory.register(DataProcessingService(EncryptionStrategy(key=0x4F)))
    secret_key = os.environ.get("JWT_SECRET_KEY")
    if secret_key:
        factory.register(JWTAuthService(secret_key=secret_key))
    return factory


def run_strategy_demo() -> dict[str, list[int]]:
    encryption = DataProcessingService(EncryptionStrategy(key=0x4F))
    compression = DataProcessingService(CompressionStrategy(factor=0.85))
    return {
        "encrypted": encryption.execute(DATA_STREAM),
        "compressed": compression.execute(DATA_STREAM),
    }


if __name__ == "__main__":
    print(run_strategy_demo())
