# Migration Report

## 1. Legacy Architectural Analysis

The original assignment describes a legacy monolith that must be migrated into a microservice structure. Because the base legacy repository was not provided in this starter, the analysis below documents a reasonable monolith-to-microservice migration plan that should be updated if your instructor provides a specific base repository.

### C4 Level 2 Container Diagram

```mermaid
C4Container
title C4 Level 2 Container Diagram - Migrated Capstone System

Person(student, "Student/User", "Uses system features")
System_Boundary(system, "Capstone Microservice System") {
  Container(app, "Application Entry Point", "Python", "Coordinates service calls")
  Container(factory, "Service Factory", "Python", "Resolves services dynamically")
  Container(dataService, "Data Processing Service", "Python", "Applies Strategy Pattern")
  Container(authService, "JWT Authentication Service", "Python/PyJWT", "Issues and verifies signed tokens")
  Container(ci, "CI Quality Gates", "GitHub Actions", "Runs lint, security scan, and tests")
}

Rel(student, app, "Runs commands/tests")
Rel(app, factory, "Requests service")
Rel(factory, dataService, "Returns registered service")
Rel(factory, authService, "Returns registered service")
Rel(ci, app, "Validates")
```

If Mermaid C4 is not enabled in GitHub preview, replace this with a screenshot or use a standard Mermaid flowchart.

## 2. Identified Code Smells

1. **God Object risk** — a monolith often concentrates authentication, processing, and orchestration in one file or class.
2. **Hardcoded coupling** — direct object construction makes it difficult to replace services during testing or future migration.
3. **Mixed security and business logic** — JWT handling should be separated from dataset processing to keep responsibilities clear.

## 3. Refactoring Summary

- `ServiceFactory` implements the **Factory Pattern** by registering and resolving service implementations by name.
- `EncryptionStrategy` and `CompressionStrategy` implement the **Strategy Pattern** for interchangeable dataset processing.
- `JWTAuthService` isolates authentication concerns and signs tokens using HS256 through PyJWT.

Dataset used:

```python
data_stream = [78, 82, 91, 65, 40, 99, 88]
```

Expected processing results:

- Encryption with XOR key `0x4F`: `[1, 29, 20, 14, 103, 44, 23]`
- Compression with factor `0.85`: `[66, 70, 77, 55, 34, 84, 75]`

## 4. JWT Cryptographic Handshake Explanation

1. The client submits identity information, represented here by a `subject` claim.
2. The authentication service creates a JWT payload with `sub`, `iat`, and `exp` claims.
3. The service signs the token using a shared secret and the HS256 algorithm.
4. The client sends the token with later requests.
5. The service verifies the signature and expiration before trusting the claims.

## 5. Manual Corrections Made to AI Output

Document your actual corrections here before submission. Example entries:

- Verified that PyJWT uses `jwt.encode()` and `jwt.decode()` with `algorithms=[...]` during verification.
- Replaced hardcoded application secrets with constructor/environment configuration.
- Added tests for factory resolution, JWT verification, and both dataset strategies.
- Added CI coverage threshold using `pytest --cov=src --cov-fail-under=85`.
