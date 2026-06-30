# RavenEye - System Architecture

**Project Name:** RavenEye

**Version:** 0.1.0

**Status:** Draft

**Document Type:** System Architecture

---

# 1. Overview

RavenEye follows a modular, multi-agent architecture.

Each agent is responsible for a single task.

Agents do not perform work outside their responsibility.

The Orchestrator coordinates the execution of all agents.

---

# 2. High-Level Architecture

```
                 User / CLI
                      │
                      ▼
                Orchestrator Agent
                      │
      ┌───────────────┼────────────────┐
      │               │                │
      ▼               ▼                ▼
 RSS Agent      GitHub Agent   Internship Agent
      │               │                │
      └───────────────┼────────────────┘
                      ▼
          Skills Intelligence Agent
                      ▼
              Report Generator Agent
                      ▼
              Markdown Intelligence Report
```

Future agents can be added without modifying existing agents.

---

# 3. Core Components

## Orchestrator

Responsibilities

* Starts the workflow
* Invokes agents
* Collects results
* Handles failures
* Produces final output

---

## RSS Agent

Responsibilities

* Read RSS feeds
* Parse entries
* Clean HTML
* Categorize articles

Input

RSS feeds

Output

Structured news items

---

## GitHub Agent

Responsibilities

* Query GitHub
* Remove duplicates
* Score repositories
* Rank opportunities

Input

GitHub API

Output

Structured repository data

---

## Internship Agent

Responsibilities

* Search internship sources
* Extract opportunities
* Rank openings
* Remove duplicates

Input

Career sources

Output

Structured internship data

---

## Skills Intelligence Agent

Responsibilities

* Extract technologies
* Detect required skills
* Track trends
* Generate learning recommendations

Input

News
Repositories
Internships

Output

Skill insights

---

## Report Generator

Responsibilities

* Merge agent outputs
* Generate Markdown reports
* Produce human-readable summaries

---

# 4. Shared Tools

Agents should never duplicate utility logic.

Reusable functionality belongs in the tools directory.

Examples

* RSS parser
* GitHub API client
* Markdown generator
* Scoring engine
* Filters
* Validators

---

# 5. Folder Structure

```
RavenEye/

├── agents/
│
├── tools/
│
├── reports/
│
├── tests/
│
├── docs/
│
├── config.py
│
├── main.py
│
├── SPEC.md
│
├── ARCHITECTURE.md
│
├── AGENTS.md
│
├── ROADMAP.md
│
└── README.md
```

---

# 6. Design Principles

* One responsibility per agent.
* One responsibility per tool.
* Prefer composition over duplication.
* Preserve backward compatibility.
* Keep agents independent.
* Keep modules testable.

---

# 7. Data Flow

1. Orchestrator starts execution.
2. RSS Agent collects news.
3. GitHub Agent discovers repositories.
4. Internship Agent gathers opportunities.
5. Skills Intelligence Agent analyzes collected data.
6. Report Generator creates the final report.
7. Report is written to the reports directory.

---

# 8. Future Expansion

The architecture is designed to support additional agents without redesign.

Potential future agents include:

* arXiv Research Agent
* Hugging Face Agent
* Reddit Intelligence Agent
* YouTube Intelligence Agent
* Conference Agent
* Trend Analysis Agent
* Notification Agent

---

# 9. External Integrations

Planned integrations include:

* Model Context Protocol (MCP)
* Antigravity CLI
* GitHub API
* RSS feeds
* Additional public APIs as required

---

# 10. Architecture Rules

* Agents communicate through the Orchestrator.
* Agents do not call each other directly.
* Shared logic belongs in tools.
* Configuration belongs in config.py.
* Reports are generated only by the Report Generator.
* New functionality should be added by extending the architecture, not by modifying unrelated components whenever possible.

