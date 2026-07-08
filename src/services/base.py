from abc import ABC, abstractmethod
from typing import Any


class Service(ABC):
    """Common interface for all services used by the service factory."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Return the registered service name."""

    @abstractmethod
    def execute(self, payload: Any) -> Any:
        """Execute service logic for a provided payload."""
