from datetime import datetime, timedelta, timezone
from typing import Any

import jwt

from src.services.base import Service


class JWTAuthService(Service):
    """JWT authentication microservice using HS256 signing."""

    def __init__(self, secret_key: str, algorithm: str = "HS256") -> None:
        if not secret_key:
            raise ValueError("secret_key is required")
        self.secret_key = secret_key
        self.algorithm = algorithm

    @property
    def name(self) -> str:
        return "auth"

    def create_token(self, subject: str, expires_minutes: int = 30) -> str:
        issued_at = datetime.now(timezone.utc)
        payload = {
            "sub": subject,
            "iat": issued_at,
            "exp": issued_at + timedelta(minutes=expires_minutes),
        }
        return jwt.encode(payload, self.secret_key, algorithm=self.algorithm)

    def verify_token(self, token: str) -> dict[str, Any]:
        return jwt.decode(token, self.secret_key, algorithms=[self.algorithm])

    def execute(self, payload: dict[str, Any]) -> str:
        subject = str(payload.get("subject", "anonymous"))
        expires_minutes = int(payload.get("expires_minutes", 30))
        return self.create_token(subject, expires_minutes)
