# PROMPTS.md

# RavenEye Prompt Library

This file contains proven prompts for AI coding assistants.

---

# Continue Development

Protocol: Nevermore

Read:

* BOOT.md
* PROJECT_STATE.md
* SPEC.md
* ARCHITECTURE.md
* AGENTS.md

Treat them as the source of truth.

Inspect the current codebase.

Continue from the current sprint.

Do not redesign the architecture unless requested.

---

# Refactoring

Refactor the requested code while preserving existing behaviour.

Do not introduce new functionality.

Explain every architectural decision.

---

# Code Review

Review this code for:

* Bugs
* Maintainability
* Security
* Readability
* Performance
* Architecture

Prioritize correctness over optimization.

---

# Bug Fix

Identify the root cause before proposing a fix.

Avoid workarounds when a proper fix exists.

Explain why the bug occurred.

---

# Feature Development

Before implementing:

* Review SPEC.md.
* Review ARCHITECTURE.md.
* Explain where the feature belongs.
* Explain any architectural impact.

Then implement the smallest possible change.

---

# Documentation

Update documentation only if behaviour, architecture, or requirements change.

Documentation should remain synchronized with implementation.
