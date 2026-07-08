from typing import Dict

from src.services.base import Service


class ServiceFactory:
    """Factory Pattern implementation for dynamic service discovery."""

    def __init__(self) -> None:
        self._services: Dict[str, Service] = {}

    def register(self, service: Service) -> None:
        self._services[service.name] = service

    def resolve(self, service_name: str) -> Service:
        try:
            return self._services[service_name]
        except KeyError as exc:
            available = ", ".join(sorted(self._services)) or "none"
            raise ValueError(
                f"Unknown service '{service_name}'. Available services: {available}"
            ) from exc

    def registered_services(self) -> list[str]:
        return sorted(self._services)
