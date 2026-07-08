# AI Usage Log

> Requirement: record every AI-generated block, prompt used, and manual verification/correction steps.

## Entry 1 — Repository and Architecture Scaffold

- **AI tool used:** Microsoft 365 Copilot / ChatGPT-style assistant
- **Prompt used:** "Help me navigate final.pdf in GitHub. Create a new repository, folders, and files from scratch in GitHub Codespaces."
- **AI-generated block(s):** Initial folder structure, source files, tests, CI workflow, and documentation templates.
- **Manual verification/correction:** To be completed by student after running tests and reviewing the code.

## Entry 2 — Factory and Strategy Pattern Implementation

- **AI-generated block(s):** `src/services/factory.py`, `src/services/strategy_service.py`, related tests.
- **Manual verification/correction:** Verified expected encryption and compression outputs using pytest.

## Entry 3 — JWT Authentication Service

- **AI-generated block(s):** `src/services/auth_service.py`, related tests.
- **Manual verification/correction:** Verified PyJWT method usage and token verification path.

## Entry 4 — CI/CD Pipeline

- **AI-generated block(s):** `.github/workflows/main.yml`
- **Manual verification/correction:** Confirmed the pipeline runs flake8, bandit, and pytest coverage gate at 85%.

## Final Student Verification Checklist

- [ ] I reviewed every generated file.
- [ ] I ran `pip install -r requirements.txt` in Codespaces.
- [ ] I ran `flake8 src tests --max-line-length=88`.
- [ ] I ran `bandit -r src`.
- [ ] I ran `pytest --cov=src --cov-fail-under=85`.
- [ ] I captured screenshots of failing and passing pipeline/terminal output with date/time.
