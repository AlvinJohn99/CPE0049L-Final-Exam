from dataclasses import dataclass
from typing import Iterable, Protocol

from src.services.base import Service


class ProcessingStrategy(Protocol):
    """Strategy interface for dataset transformation."""

    def process(self, data_stream: Iterable[int]) -> list[int]:
        """Transform the dataset."""


@dataclass(frozen=True)
class EncryptionStrategy:
    """Strategy A: XOR encryption using the provided key."""

    key: int = 0x4F

    def process(self, data_stream: Iterable[int]) -> list[int]:
        return [value ^ self.key for value in data_stream]


@dataclass(frozen=True)
class CompressionStrategy:
    """Strategy B: lossy integer compression using the provided factor."""

    factor: float = 0.85

    def process(self, data_stream: Iterable[int]) -> list[int]:
        return [round(value * self.factor) for value in data_stream]


class DataProcessingService(Service):
    """Microservice wrapper that executes the selected processing strategy."""

    def __init__(self, strategy: ProcessingStrategy) -> None:
        self.strategy = strategy

    @property
    def name(self) -> str:
        return "data-processing"

    def execute(self, payload: Iterable[int]) -> list[int]:
        return self.strategy.process(payload)
