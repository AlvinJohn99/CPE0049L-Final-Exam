# Security Policy

## Dependency Pinning

All third-party packages are pinned with exact versions in `requirements.txt` to reduce supply-chain drift.

Primary third-party packages integrated:

1. `PyJWT==2.8.0` — JWT token creation and verification
2. `requests==2.32.3` — placeholder package for external HTTP integration/audit requirement
3. `pydantic==2.8.2` — placeholder package for schema validation/audit requirement

Development/security packages:

- `pytest==8.3.2`
- `pytest-cov==5.0.0`
- `flake8==7.1.1`
- `bandit==1.7.9`

## Mock Vulnerability Scanner Findings

| ID | Severity | Finding | Mitigation |
|---|---:|---|---|
| MOCK-001 | Medium | JWT secret could be weak if configured carelessly. | Require strong secret via environment/constructor and never commit `.env`. |
| MOCK-002 | Low | Dependency drift may introduce unreviewed changes. | Pin exact package versions and review updates manually. |
| MOCK-003 | Medium | Token lifetime could be too long. | Default token expiration is 30 minutes and can be reduced per call. |

## Secure Development Notes

- Do not commit real API keys, passwords, or JWT secrets.
- Run `bandit -r src` before final submission.
- Run `pytest --cov=src --cov-fail-under=85` before the final screenshot.
