# BOOT.md

# RavenEye Engineering Bootstrap

Welcome to the RavenEye project.

This repository follows a specification-first development workflow.

Before making any code changes, complete the following steps.

---

## Step 1 — Read Documentation

Read these files in order:

1. PROJECT_STATE.md
2. SPEC.md
3. ARCHITECTURE.md
4. AGENTS.md
5. ROADMAP.md
6. README.md (optional)

Do not skip this step.

---

## Step 2 — Understand Current Progress

Determine:

* Current sprint
* Current task
* Completed work
* Outstanding work
* Known issues

PROJECT_STATE.md is the source of truth for the current implementation status.

---

## Step 3 — Inspect the Repository

Review the codebase before suggesting changes.

Understand:

* Current folder structure
* Existing modules
* Current architecture
* Entry point
* Configuration

Never assume the implementation matches the documentation.

If documentation and implementation conflict, explain the conflict before making recommendations.

---

## Step 4 — Follow Engineering Rules

Always:

* Preserve working functionality.
* Prefer refactoring over rewriting.
* Make small, reviewable changes.
* Keep modules independent.
* Avoid duplicate logic.
* Update documentation when architecture changes.

Never redesign the project unless explicitly requested.

---

## Step 5 — Before Finishing

Verify:

* Project still runs.
* Existing behaviour has not regressed.
* Documentation remains accurate.
* Current sprint progress is updated.

If uncertainty exists, explain it rather than making assumptions.

---

The documentation is considered authoritative.

When conflicts occur:

SPEC.md
↓

ARCHITECTURE.md
↓

AGENTS.md
↓

Implementation

Do not silently contradict higher-priority documents.
