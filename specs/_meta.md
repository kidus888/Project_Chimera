# Project Chimera — Meta

Project Chimera is an autonomous influencer engine: a set of agentic components
that discover social trends, generate media, and publish content with
traceability to executable specifications.

Constraints:
- Follow Spec-Driven Development (SDD) as the source of truth.
- All runtime skills expose explicit input/output contracts.
- All code changes run through CI that validates tests inside Docker.
# Project Chimera – Master Specification (Meta)

## Vision
Project Chimera is an autonomous influencer system designed to operate as a network
of persistent, goal-driven AI agents capable of perception, creativity, social interaction,
and economic participation.

## Non-Goals
- This system is NOT a chatbot
- This system does NOT rely on manual content scheduling
- This system does NOT bypass human-in-the-loop governance

## Core Constraints
- Spec-Driven Development is mandatory
- All external interactions MUST occur via MCP
- Agents MUST remain auditable and interruptible
- No implementation code is valid unless traced to a spec

## Source of Truth
This specification derives directly from the Project Chimera SRS (2026 Edition).
