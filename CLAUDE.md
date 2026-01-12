# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## ⚠️ CRITICAL: READ THIS BEFORE ANY WORK

**Before starting ANY development task, you MUST:**

1. **Read [docs/development-guide.md#planning-and-impact-analysis](./docs/development-guide.md#planning-and-impact-analysis)** - Create impact map for all affected components
2. **Read [docs/development-guide.md#content-caching](./docs/development-guide.md#content-caching)** - How to avoid re-reading files unnecessarily
3. **Use `/start` command** for any task expected to take > 30 minutes
4. **Select appropriate agents** (see [docs/agent-guide.md](./docs/agent-guide.md#activation-checklist-mandatory))
5. **Document execution plan** before writing code
6. **Verify you're on a feature branch** (NOT main)
7. **Activate virtual environment**: `source .venv/bin/activate`

**When verifying code, use the CI check script (see docs/development-guide.md):**
```bash
./scripts/ci-check.sh
```

**Key Commands:**
```bash
# For complex tasks (MANDATORY for >30 min tasks):
/start "Your feature description here"

# For commits (use instead of git commit):
/commit

# For testing:
/test-runner

# For comprehensive review:
/workflows:review
```

**Failure to follow this process wastes tokens and creates inefficiencies.**

---

## Three-Tier Permission Model

**For development tasks, we use the Three-Tier Permission Model:**

- **GREEN:** I work autonomously on implementation/reporting
- **YELLOW:** I report before/after on complex tasks (report but proceed)
- **RED:** I wait for explicit approval (deploy, architecture, breaking changes)

**See: [docs/permission-model.md](./docs/permission-model.md) for full details**

**Default assumption:** Everything is GREEN unless I mark it YELLOW or ask RED.

---

## Human-AI Collaboration Protocol

**During multi-step development tasks, follow these guidelines:**

### **I will:**
- [ ] Provide a plan with estimated steps/commands before starting work
- [ ] Give progress updates every 3-5 minutes during execution
- [ ] Explain unusual command sequences if they might seem concerning
- [ ] Ask for confirmation before destructive operations (deletes, overwrites, branch deletions)
- [ ] Create check-in points after completing logical units of work

### **You should:**
- [ ] Let me complete logical units of work (don't interrupt mid-step)
- [ ] Ask questions if you're concerned about direction rather than immediately stopping me
- [ ] Only interrupt for clear emergencies (infinite loops, wrong files, taking >10x expected time)
- [ ] Review results after completion rather than micro-managing the process

### **Emergency stop criteria:**
- ✅ Clear infinite loops (same command repeating)
- ✅ Modifying production systems or production data
- ✅ Wrong files being modified (completely different area than planned)
- ✅ Commands taking >10x expected time
- ✅ About to commit secrets, credentials, or sensitive data

### **Better alternatives to stopping immediately:**

**Instead of:** "Stop! What are you doing?"
**Say:** "What's the current step? I'm seeing many commands and want to understand the plan"

**Instead of:** Interrupting mid-command
**Say:** "Before you run that command, can you explain what it does?"

**Instead of:** Stopping without context
**Say:** "I think this might be the wrong approach. Let me explain why..."

**Key principle:** Let me complete logical units, then review the results together.

---

## Repository Structure

```
data_canary/
├── app.py                            # Streamlit UI entry point
├── config.py                         # Environment configuration (OPENAI_API_KEY, etc.)
├── core/
│   ├── basic_profiler.py            # Polars-based data profiling
│   ├── contract_builder.py          # Contract creation and schema transformation logic
│   └── export.py                    # Parquet file and metadata contract export
├── llm/
│   ├── base.py                      # Generic OpenAI API wrapper with Pydantic validation
│   ├── prompts.py                   # LLM persona and instruction templates
│   ├── naming_checking.py           # Column naming convention analysis
│   └── type_checking.py             # Schema optimization recommendations
└── schemas/
    └── data_models.py               # Pydantic models for structured LLM outputs (contracts, reports)

docs/
├── QUICKSTART.md                  # Get running in 5 minutes with sample data
├── project-overview.md            # Product overview and roadmap
├── architecture.md                # System design and technical decisions
├── development-guide.md           # Development workflows and workflows
├── permission-model.md            # Three-tier permission model
├── troubleshooting.md             # Common issues and solutions
├── changelog.md                   # Version history and release notes
└── refer/                         # Detailed reference documents
    ├── decision-records.md        # Architectural decisions (ADRs)
    └── project-status.md          # Current phase, blockers, next steps

tests/
├── test_contract_builder.py         # Tests for contract builder logic
├── test_data_models.py              # Tests for Pydantic data models
└── test_export.py                   # Tests for export functionality
```

**Key directories:**
- `data_canary/` - Main source code
- `docs/` - Human-readable documentation
- `tests/` - Test suite (pytest)

---

## Environment Variables

```bash
export OPENAI_API_KEY="your_api_key"
export OPENAI_MODEL_NAME="kimi-k2-thinking"  # Optional, defaults to kimi-k2-thinking
export OPENAI_BASE_URL="https://api.moonshot.ai/v1"  # Optional, for OpenAI-compatible providers
```

**Security best practices:**
- Use `.env` file for local development (already in .gitignore)
- Never commit API keys to version control
- Set keys via environment variables in production

---

## Development Principles

### **Trust but Verify Concept**
The AI suggests; the user decides. **Always provide an "Override" path** in the UI.

**Implementation:**
1. AI generates suggestions (naming, types, roles)
2. UI displays suggestions with editable defaults
3. User can override any recommendation
4. Final schema uses: `User > AI > Original` precedence

### **Traceability**
Never lose mapping back to original source column names. All PhysicalColumn objects include:
- `source_name`: Original CSV header
- `target_name`: Approved standardized name
- `ai_suggested_name`: What AI recommended

### **Lazy First (MVP0)**
All data profiling must use Polars Lazy API to handle large-scale data efficiently:
```python
# ✅ Correct - Lazy evaluation
lf = pl.scan_csv("large_file.csv")
result = lf.filter(pl.col("age") > 18).collect(streaming=True)

# ❌ Wrong - Loads entire file into memory
df = pl.read_csv("large_file.csv")
```

---

## Documentation Links

For human-facing documentation:
- [Project Overview](./docs/project-overview.md) - Product vision and business context
- [Architecture](./docs/architecture.md) - Technical system design and patterns
- [Development Guide](./docs/development-guide.md) - Workflows, standards, contributing
- [Quickstart Guide](./docs/QUICKSTART.md) - Get started in 5 minutes

For development reference:
- [Project Status](./docs/refer/project-status.md) - Current phase, blockers, next steps
- [Decision Records](./docs/refer/decision-records.md) - Architectural decisions (ADRs)
- [Troubleshooting](./docs/troubleshooting.md) - Common issues and solutions
- [Agent Selection](./docs/refer/agent-guide.md) - When to use specialized agents

---

## Cross-File Linking Guidelines

When referencing other documentation, use these patterns:

**For CLAUDE.md to human docs:**
- Use absolute paths: `[Project Overview](./docs/project-overview.md)`
- Link to specific sections: `[Architecture](./docs/architecture.md#data-flow)`

**For human docs cross-linking:**
- README → other docs: `[Quickstart Guide](./docs/QUICKSTART.md)`
- Doc → doc: `[Architecture](./architecture.md)` (relative path)
- Doc → external: Use full URLs

**Avoid duplicate content:**
- CLAUDE.md should NOT repeat project overview, architecture details, or MVPs
- Link to human docs for context instead of copying
- Keep CLAUDE.md focused on agent instructions and project structure

---

**Document version:** 3.0
**Purpose:** Claude Code agent instructions
**Maintained by:** Development team
