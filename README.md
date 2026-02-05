
# Project Chimera

> Autonomous Influencer Network — Spec-driven AI agent toolkit and skills

Project Chimera is a research / prototype repository implementing an autonomous influencer network using modular AI agents and skill components. The repo follows a spec-driven development workflow and includes example agents, skills, tests, and project specifications.

**Highlights**
- Modular agent and skill directories for experimentation.
- Spec-driven workflows and agent integration helpers.
- Tests and simple skill examples to get started quickly.

**Repository layout**
- `agents/` — agent implementations and helpers.
- `skills/` — discrete skill modules (publish, transcribe, download, etc.).
- `specs/` — project specifications and design notes.
- `tests/` — pytest tests covering skills and agent utilities.

Getting started
1. Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies. This project uses `pyproject.toml`. If you use Poetry:

```bash
poetry install
```



3. Run tests:

```bash
pytest -q
```

Key workflows
- Spec-driven development: the repo contains specification files in `specs/` and agent command conventions in agent folders. Follow local project docs ( `.github/` files) for SDD workflows.
- Agents and skills: add or modify skill modules in `skills/`, and create agents in `agents/` that compose skills.

Contributing
- Please follow existing code style and add tests for new skills or agents.
- Update `specs/` when behavior or interfaces change.

Contact & license
- This repository is a research prototype. Add a LICENSE file or contact the maintainers to clarify licensing.

More information
- See agent conventions and CLI integrations in `.github/` and `agents/`.

----
