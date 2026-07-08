# CPE0049L Final Exam Capstone — Microservices Starter

This repository is a Codespaces-ready Python project for the FEU Alabang Software Design Final Examination.

## What is included
- Microservice-style `src/services/` package
- Factory Pattern for service discovery
- Strategy Pattern for dataset processing
- JWT authentication service
- Pinned dependencies in `requirements.txt`
- CI pipeline with flake8, bandit, pytest coverage gate at 85%
- Required documentation files: `MIGRATION_REPORT.md`, `SECURITY.md`, `AI_USAGE_LOG.md`

## Quick start in GitHub Codespaces

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
pytest --cov=src --cov-fail-under=85
```

Required final screenshot command:

```bash
date; pytest --cov=src/
```
