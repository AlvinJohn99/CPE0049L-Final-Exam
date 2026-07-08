from src.services.auth_service import JWTAuthService


def test_jwt_auth_service_creates_and_verifies_token():
    service = JWTAuthService(secret_key="unit-test-secret")
    token = service.create_token("student-001")
    decoded = service.verify_token(token)

    assert decoded["sub"] == "student-001"


def test_auth_execute_uses_payload_subject():
    service = JWTAuthService(secret_key="unit-test-secret")
    token = service.execute({"subject": "alvin", "expires_minutes": 5})
    decoded = service.verify_token(token)

    assert decoded["sub"] == "alvin"
