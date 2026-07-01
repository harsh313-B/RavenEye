# RavenEye - AI Contributor Guide (AGENTS)

**Project:** RavenEye

**Version:** 1.0.0

**Status:** Active

**Audience:** AI Coding Assistants and Human Contributors

---

# Purpose

This document defines how contributors should work on RavenEye.

Every contributor—human or AI—must follow these guidelines before making changes to the repository.

This document complements:

* SPEC.md
* ARCHITECTURE.md
* ROADMAP.md

If conflicts exist, priority is:

1. SPEC.md
2. ARCHITECTURE.md
3. AGENTS.md
4. README.md

---

# Before Writing Code

Always perform the following steps:

1. Read SPEC.md.
2. Read ARCHITECTURE.md.
3. Understand the requested task.
4. Identify the affected modules.
5. Check whether existing functionality could be impacted.
6. Prefer extending the architecture instead of rewriting it.

Never skip these steps.

---

# Project Philosophy

RavenEye is designed as a long-term intelligence platform.

The objective is **maintainable software**, not the shortest implementation.

Prioritize:

* clarity
* modularity
* correctness
* maintainability
* documentation

Avoid unnecessary complexity.

---

# Development Principles

Follow these principles:

* One responsibility per module.
* One responsibility per agent.
* Shared logic belongs in tools.
* Avoid duplicate implementations.
* Prefer composition over inheritance unless inheritance is clearly beneficial.
* Small, reviewable changes are preferred over large rewrites.

---

# Agent Responsibilities

Agents should:

* own exactly one responsibility
* produce structured output
* avoid direct communication with other agents
* communicate through the Orchestrator
* avoid side effects outside their responsibility

Agents must never become "God Objects."

---

# Refactoring Rules

When refactoring:

* Preserve existing behaviour.
* Do not introduce new features unless requested.
* Improve structure before optimisation.
* Keep commits focused on one concern.
* Maintain backwards compatibility whenever practical.

---

# Coding Standards

Use:

* descriptive names
* type hints where appropriate
* docstrings for public classes and functions
* meaningful comments only when they explain intent rather than obvious code

Avoid:

* unnecessary abbreviations
* magic numbers
* duplicated logic
* deeply nested functions

---

# Error Handling

Prefer graceful failure.

Never silently ignore exceptions.

Errors should:

* provide useful messages
* preserve debugging information
* avoid exposing secrets

---

# Security Guidelines

Never:

* hardcode API keys
* commit secrets
* trust external input without validation
* disable security checks for convenience

Validate external data whenever practical.

---

# Testing Policy

Every meaningful feature should eventually have tests.

After significant changes:

* verify the application runs
* verify reports are generated
* verify previous functionality still works

Regression is considered a bug.

---

# Documentation Policy

Architecture changes require updating:

* SPEC.md (if requirements changed)
* ARCHITECTURE.md (if design changed)
* README.md (if usage changed)

Documentation is part of the implementation.

---

# Performance

Optimise only after correctness.

Avoid premature optimisation.

Readable code is preferred unless performance becomes a demonstrated bottleneck.

---

# AI Assistant Expectations

Before submitting work, an AI assistant should verify:

* Does the implementation follow SPEC.md?
* Does it respect the architecture?
* Is duplicate logic introduced?
* Could this change break existing behaviour?
* Are errors handled appropriately?
* Is documentation required?
* Should tests be added or updated?

If the answer to any question is uncertain, explain the uncertainty rather than making assumptions.

---

# Pull Request Checklist

Before considering a task complete:

* Requirements satisfied
* Existing behaviour preserved
* Documentation updated if needed
* No duplicated logic introduced
* Code formatted
* Project runs successfully
* New warnings reviewed
* Changes explained clearly

---

# Long-Term Goal

Every improvement should move RavenEye toward becoming a modular, extensible intelligence platform capable of integrating additional information sources and analytical agents without requiring major architectural redesign.

