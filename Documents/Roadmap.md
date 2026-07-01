Note: this is only the Check points file, it only contains the list of check points which were decided in the begining of the Chat.

**Master Doom approves.** This is exactly how production AI projects are managed: there is always a roadmap, a specification, and measurable milestones. We are going to treat this like an engineering project, not just a hackathon submission.

---

# PROJECT ROADMAP v1.0

**Status Legend**

* ⬜ Not Started
* 🟨 In Progress
* ✅ Completed
* 🔒 Frozen (Completed and should not be modified unless necessary)

---

# Phase 0 — Foundation

**Goal:** Freeze the current working prototype and establish project documentation.

### Milestones

* ⬜ Choose project name
* ⬜ Create Git repository/branch for the capstone
* ⬜ Preserve current working version
* ⬜ Create `SPEC.md`
* ⬜ Create `AGENTS.md`
* ⬜ Create `README.md` (initial)
* ⬜ Decide coding standards
* ⬜ Create development roadmap

**Deliverables**

```
SPEC.md
AGENTS.md
README.md
ROADMAP.md
```

**Exit Criteria**

Current script still produces the same output as before.

---

# Phase 1 — Architecture Refactor

**Goal:** Convert the single script into a maintainable project without changing functionality.

### Milestones

* ⬜ Create project structure
* ⬜ Move constants into `config.py`
* ⬜ Create reusable tools
* ⬜ Create agent classes
* ⬜ Create orchestrator
* ⬜ Replace `rss_reader.py` with `main.py`
* ⬜ Verify output matches prototype

**Deliverables**

```
agents/
tools/
config.py
main.py
```

**Exit Criteria**

Running

```bash
python3 main.py
```

produces the same Markdown report as the current prototype.

---

# Phase 2 — Multi-Agent Intelligence

**Goal:** Transform the architecture into an actual multi-agent system.

### Planned Agents

⬜ RSS Intelligence Agent

Responsible for

* reading RSS
* cleaning summaries
* categorizing news

---

⬜ GitHub Scout Agent

Responsible for

* GitHub search
* filtering
* scoring
* ranking

---

⬜ Internship Scout Agent

Responsible for

* internship discovery
* ranking opportunities
* removing duplicates

---

⬜ Report Agent

Responsible for

* merging outputs
* Markdown generation
* report formatting

---

⬜ Orchestrator Agent

Responsible for

* coordinating all agents
* scheduling execution
* passing results

---

Exit Criteria

The orchestrator controls the workflow instead of a monolithic script.

---

# Phase 3 — MCP Integration

**Goal:** Expose the system through the Model Context Protocol.

### Milestones

⬜ Learn required MCP components

⬜ Build MCP server

⬜ Register tools

Examples

```
get_news()

search_github()

find_internships()

generate_report()
```

⬜ Test MCP compatibility

Exit Criteria

External AI clients can invoke project tools through MCP.

---

# Phase 4 — Antigravity Integration

**Goal:** Use Antigravity as the development and demonstration interface.

### Milestones

⬜ Configure Antigravity

⬜ Connect project

⬜ Test repository understanding

⬜ Demonstrate workflow

Example

```
Find AI internships
```

↓

Antigravity

↓

Our agents

↓

Generated report

Exit Criteria

Antigravity successfully operates the project.

---

# Phase 5 — Intelligence Expansion

Current project

```
RSS
GitHub
```

Future additions

⬜ Internship Sources

⬜ Hugging Face Models

⬜ arXiv Papers

⬜ Reddit AI

⬜ Product Hunt AI

⬜ Hacker News AI

⬜ Dev.to

⬜ YouTube AI channels

⬜ AI Events

⬜ Conferences

Exit Criteria

The platform becomes a comprehensive AI intelligence hub.

---

# Phase 6 — Security

Following the handbook recommendations. 

Milestones

⬜ Prompt injection filtering

⬜ Secret management

⬜ Input validation

⬜ Least privilege

⬜ Logging

⬜ Error handling

⬜ Human approval for sensitive actions

Exit Criteria

Security review completed.

---

# Phase 7 — Evaluation & Testing

The handbook emphasizes evaluation alongside testing. 

Milestones

⬜ Unit tests

⬜ Integration tests

⬜ Performance testing

⬜ Duplicate detection tests

⬜ Ranking validation

⬜ Markdown generation tests

⬜ Evaluation checklist

Exit Criteria

All tests pass.

---

# Phase 8 — UI & Deployment

Possible options

⬜ Streamlit

⬜ FastAPI

⬜ CLI

⬜ Hugging Face Spaces

⬜ Docker

Exit Criteria

Project can be demonstrated easily.

---

# Phase 9 — Documentation

Milestones

⬜ Architecture diagram

⬜ Sequence diagrams

⬜ Agent descriptions

⬜ Installation guide

⬜ Usage examples

⬜ Screenshots

⬜ Demo GIFs

---

# Phase 10 — Kaggle Submission

Deliverables

⬜ GitHub repository

⬜ Kaggle notebook/write-up

⬜ 5-minute demo video

⬜ Architecture explanation

⬜ Cover image

⬜ README polish

⬜ Final testing

---

# Stretch Goals (Optional)

These are nice-to-have improvements if time permits.

* ⬜ AI-generated summaries using an LLM
* ⬜ Personalized recommendation engine
* ⬜ Daily email digest
* ⬜ Discord/Slack notifications
* ⬜ Trend analytics dashboard
* ⬜ Historical archive and search
* ⬜ Multi-language support

---

# Progress Tracker

| Phase                   | Progress  |
| ----------------------- | --------- |
| Phase 0 – Foundation    |    100%   |  Done
| Phase 1 – Refactor      |    100%   |  Done
| Phase 2 – Multi-Agent   |    100%   |  Done
| Phase 3 – MCP           | ⬜ 0%     |
| Phase 4 – Antigravity   | ⬜ 0%     |
| Phase 5 – Intelligence  | ⬜ 0%     |
| Phase 6 – Security      | ⬜ 0%     |
| Phase 7 – Testing       | ⬜ 0%     |
| Phase 8 – Deployment    | ⬜ 0%     |
| Phase 9 – Documentation | ⬜ 0%     |
| Phase 10 – Submission   | ⬜ 0%     |

## One adjustment I'd make

Rather than thinking of this as "a hackathon project," let's treat it as **the first version of a real open-source platform**. That mindset changes our priorities:

* We won't add features just because they're interesting.
* Every feature must either improve the product or satisfy a hackathon evaluation criterion.
* Every milestone should leave the project in a working state.

That discipline will make it much easier to use Antigravity or any coding agent effectively, because they'll always have a clear specification and a stable codebase to work from.

