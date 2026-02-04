# Copilot & AI Agent Coding Instructions for Spec Kit

This project uses **Spec-Driven Development (SDD)**, powered by the Specify CLI and supports multiple AI coding agents. Follow these guidelines to maximize productivity and maintain project conventions.

## 🏗️ Project Architecture & Key Concepts
- **Specify CLI** bootstraps projects, manages agent integration, and enforces SDD workflows.
- **AI agent support** is modular: each agent (e.g., Copilot, Claude, Gemini, Cursor) has its own directory and command file format.
- **Directory conventions:**
  - CLI agents: `.<agent>/commands/` (e.g., `.claude/commands/`)
  - IDE agents: `.github/agents/` (Copilot), `.cursor/commands/`, `.windsurf/workflows/`, etc.
- **Command file formats:**
  - Markdown: Most agents (see AGENTS.md)
  - TOML: Gemini, Qwen
  - Placeholders: `$ARGUMENTS`, `{{args}}`, `{SCRIPT}`
- **Memory/constitution:** Project principles live in `memory/constitution.md` and are referenced by all agents.

## 🚦 Critical Developer Workflows
- **Project initialization:**
  - `specify init <project_name> --ai <agent>` (see README for agent list)
  - Use `--here` or `--force` for current/non-empty directories
  - Use `--ignore-agent-tools` to skip agent CLI checks
- **Establish principles:** `/speckit.constitution` → updates `memory/constitution.md`
- **Specification:** `/speckit.specify` → generates feature specs
- **Planning:** `/speckit.plan` → creates implementation plans, updates agent context
- **Task breakdown:** `/speckit.tasks` → generates actionable tasks
- **Implementation:** `/speckit.implement` → code generation and integration
- **Agent context update:** Run `scripts/bash/update-agent-context.sh` or PowerShell equivalent to sync agent files after plan changes

## 🧩 Project-Specific Conventions
- **Agent config:** All agent metadata is in `src/specify_cli/__init__.py` (`AGENT_CONFIG` dict). Keys must match actual CLI tool names.
- **Adding new agents:** Follow the step-by-step guide in `AGENTS.md` (update config, help text, README, release/package scripts, context scripts).
- **Command file patterns:**
  - Markdown: YAML frontmatter with `description`, optional `mode`
  - TOML: `description` and `prompt` fields
  - Use `{SCRIPT}` for script path, `$ARGUMENTS` or `{{args}}` for arguments
- **Preserve manual additions:** When updating agent context files, only replace content between designated markers.
- **Testing agent integration:** See AGENTS.md for build, CLI, and context update tests.

## 🛠️ Examples
- **Initialize with Copilot:**
  ```bash
  specify init my-project --ai copilot
  ```
- **Update agent context after planning:**
  ```bash
  ./scripts/bash/update-agent-context.sh
  # or on Windows:
  ./scripts/powershell/update-agent-context.ps1
  ```
- **Slash commands (in IDE):** `/speckit.constitution`, `/speckit.specify`, `/speckit.plan`, `/speckit.tasks`, `/speckit.implement`

## 📚 Reference Files
- [AGENTS.md](../../spec-kit/AGENTS.md): Agent integration, directory, and format conventions
- [README.md](../../spec-kit/README.md): Workflow, supported agents, CLI usage
- [memory/constitution.md](../../spec-kit/memory/constitution.md): Project principles
- [scripts/bash/update-agent-context.sh](../../spec-kit/scripts/bash/update-agent-context.sh): Agent context sync
- [src/specify_cli/__init__.py](../../spec-kit/src/specify_cli/__init__.py): Agent config

---
For unclear or missing conventions, consult AGENTS.md and README.md, or ask for clarification.
