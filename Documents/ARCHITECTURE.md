# RavenEye - System Architecture

**Project:** RavenEye

**Version:** 1.0.0

**Status:** Implemented

**Architecture:** Modular Multi-Agent System

---

# 1. Overview

RavenEye follows a modular, agent-based architecture where every component has a single responsibility.

The Orchestrator coordinates all agents while reusable functionality is implemented as shared services inside the `tools/` package.

This design improves maintainability, extensibility, and testing.

---

# 2. High-Level Architecture

```
                    User / CLI
                         │
                         ▼
                   main.py
                         │
                         ▼
                 Orchestrator
                         │
         ┌───────────────┼───────────────┐
         │               │               │
         ▼               ▼               ▼
     RSS Agent      GitHub Agent    Report Agent
         │               │               │
         └───────────────┼───────────────┘
                         ▼
            Markdown Intelligence Report
                         │
                         ▼
                 MCP Integration Layer
                         │
                         ▼
                 External MCP Clients
```

---

# 3. Implemented Components

## Main Entry

Responsibilities

- Starts RavenEye
- Creates the Orchestrator
- Launches the intelligence pipeline

---

## Orchestrator

Responsibilities

- Coordinate all agents
- Execute the workflow
- Collect outputs
- Produce final report

---

## RSS Agent

Responsibilities

- Read RSS feeds
- Parse entries
- Remove HTML
- Categorize AI news

Input

- RSS Feeds

Output

- Structured news entries

---

## GitHub Agent

Responsibilities

- Query GitHub API
- Score repositories
- Rank opportunities
- Remove duplicates

Input

- GitHub REST API

Output

- Ranked repositories

---

## Report Agent

Responsibilities

- Merge collected intelligence
- Generate Markdown reports
- Save reports to disk

Input

- RSS entries
- GitHub repositories

Output

- Markdown Intelligence Report

---

# 4. Shared Services

Reusable logic is located inside `tools/`.

Current services include:

- rss_service.py
- github_service.py
- report_service.py
- utils.py

Services never communicate directly with each other.

Agents consume services.

---

# 5. Folder Structure

```text
RavenEye/

├── agents/
│   ├── base_agent.py
│   ├── rss_agent.py
│   ├── github_agent.py
│   └── report_agent.py
│
├── tools/
│   ├── rss_service.py
│   ├── github_service.py
│   ├── report_service.py
│   └── utils.py
│
├── Integrations/
│   └── server.py
│
├── Documents/
├── briefs/
│
├── orchestrator.py
├── config.py
└── main.py
```

---

# 6. Data Flow

```
User
  │
  ▼
main.py
  │
  ▼
Orchestrator
  │
  ├── RSS Agent
  │       │
  │       ▼
  │   RSS Service
  │
  ├── GitHub Agent
  │       │
  │       ▼
  │ GitHub Service
  │
  └── Report Agent
          │
          ▼
 Report Service
          │
          ▼
 Markdown Report
```

---

# 7. MCP Integration

RavenEye exposes its capabilities using the Model Context Protocol.

Available MCP tools

- scan_rss
- scan_github
- generate_report
- run_pipeline

The MCP server acts as an interface between RavenEye and external MCP clients such as the MCP Inspector.

---

# 8. Design Principles

The implementation follows these principles:

- Single Responsibility Principle
- Modular architecture
- Reusable services
- Loose coupling
- High cohesion
- Configuration-driven behavior
- Extensible design

---

# 9. Future Expansion

The architecture is intentionally designed to support new agents without major redesign.

Planned agents include:

- Skills Intelligence Agent
- Internship Agent
- arXiv Agent
- Hugging Face Agent
- Reddit Agent
- Conference Agent
- Trend Analysis Agent

These additions will integrate through the Orchestrator while preserving the existing architecture.

---

# 10. Architecture Rules

- Agents do not call each other directly.
- All coordination occurs through the Orchestrator.
- Shared logic belongs in `tools/`.
- Configuration belongs in `config.py`.
- Reports are generated only by the Report Agent.
- New functionality should be added by extending the architecture rather than modifying unrelated modules.
