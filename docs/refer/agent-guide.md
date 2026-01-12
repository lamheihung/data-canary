# Agent & Skill Usage Guide

This guide explains how to select and use specialized agents, skills, and tools in the Data Canary AI project.

## Table of Contents
- [Activation Checklist (MANDATORY)](#activation-checklist-mandatory)
- [Decision Framework](#decision-framework)
- [Skills & Commands to Use](#skills--commands-to-use)
- [Agent Categories](#agent-categories)
- [Project-Specific Recommendations](#project-specific-recommendations)
- [Common Pitfalls (What Went Wrong in MVP0)](#common-pitfalls-what-went-wrong-in-mvp0)
- [When to NOT Use Agents](#when-to-not-use-agents)
- [The /start Command](#the-start-command-recommended-for-mvp1)
- [Creating Custom Skills](#creating-custom-skills)

---

## Activation Checklist (MANDATORY)

**Before starting ANY task, answer these questions:**

### **1. What is the task?** (One sentence description)

### **2. How complex is it?**
- [ ] **Simple** - 1-2 files, < 30 min, well-defined → Use direct tools
- [ ] **Medium** - 3-5 files, 1-2 hours, some unknowns → Use Plan agent
- [ ] **Complex** - 5+ files, 2+ days, significant unknowns → Multi-agent approach

### **3. What type of work is this?**
- [ ] **Code implementation** → Direct tools or Plan agent
- [ ] **Code review** → pattern-recognition-specialist, code-simplicity-reviewer
- [ ] **Testing** → test-runner agent
- [ ] **Performance analysis** → performance-oracle
- [ ] **Security audit** → security-sentinel
- [ ] **Research** → best-practices-researcher or framework-docs-researcher
- [ ] **Architecture design** → Plan agent

### **4. Will this need review?**
- [ ] Yes → Plan to use review agents before PR
- [ ] No → Small/simple changes only

### **5. What agents/skills are needed?** (Based on answers above)

---

## Decision Framework

### Key Principle

**Claude Code is the primary implementer. Agents are specialists for validation, review, and complex problem-solving.**

### The 30-Second Rule

**If a task will take > 30 minutes, you MUST use /start or answer the activation checklist.**

### Decision Tree

```
Is the task straightforward and well-defined?
├── YES → How many files?
│         ├── 1-2 files → Use direct tools (Read/Edit/Write/Bash)
│         │             Examples: Simple edits, doc updates, single functions
│         │
│         └── 3+ files → Use Plan agent (or EnterPlanMode)
│                         Examples: Multi-component features, refactoring
│
└── NO → Is it a specialized domain problem?
    ├── YES → Use specialized agent
    │         Examples: Frontend races, security audits, performance optimization
    │
    └── NO → Use research agents (Explore/best-practices/framework-docs)
              Examples: Unfamiliar patterns, complex design decisions
```

### Direct Tools vs Agents

**Direct Tools (Default for Simple Tasks):**
- ✅ Read/Edit/Write/Bash
- ✅ Use for: Clear requirements, standard implementation, known patterns
- ✅ Examples: Single file edits, doc updates, simple refactors
- ⏱️ **Time threshold**: < 30 minutes

**Agents (Required for Complex Tasks):**
- ✅ Task-specific expertise
- ✅ Use for: Multi-file changes, validation, review, specialized domains
- ✅ Examples: Features touching 3+ files, security review, performance analysis
- ⏱️ **Time threshold**: ≥ 30 minutes OR ≥ 3 files

---

## Skills & Commands to Use

### **MANDATORY Skills** (Use These Instead of Manual Commands)

| Instead of... | Use This | Why? |
|---------------|----------|------|
| `git add . && git commit -m "..."` | `/commit` | Shows diff, generates message, adds Co-Authored-By |
| Manual test running | `/test-runner` | Runs only affected tests, better error reporting |
| Manual PR creation | `/workflows:review` | Runs 4 review agents in parallel, more thorough |
| Manual planning | `/workflows:plan` | Structured plan with research agents |
| Manual research | `best-practices-researcher` | Comprehensive research with sources |

### **HIGHLY RECOMMENDED Skills**

- `/deepen-plan` - Add depth to plans with parallel research
- `/compound-docs` - Document solutions as you discover them
- `/triage` - Prioritize when multiple issues exist

### **OPTIONAL Skills** (Use When Helpful)

- `/workflows:work` - Execute plans efficiently
- `/lint` - Run linting before push
- `/changelog` - Create engaging changelogs

---

---

## Agent Categories

### 1. Implementation/Planning Agents

#### `Plan` Agent
- **Purpose**: Design implementation strategies for complex features
- **When to use**: Multi-file changes, architectural decisions, unclear requirements
- **For this project**: Useful for Phase 3-4 if UI design is complex

#### `Explore` Agent
- **Purpose**: Explore unfamiliar codebases
- **When to use**: New repository, finding patterns, understanding architecture
- **For this project**: Not needed (we know the codebase)

### 2. Review Agents

#### `code-simplicity-reviewer`
- **Purpose**: Review code for simplicity and minimalism after implementation
- **When to use**: After completing feature implementation
- **For this project**: **Recommended for Phase 2 review** (we could have caught duplication)

#### `kieran-rails-reviewer` / `dhh-rails-reviewer`
- **Purpose**: High-quality bar review for Rails code
- **When to use**: After Rails features, controllers, services
- **For this project**: Skip (Python project, not Rails)

#### `kieran-python-reviewer`
- **Purpose**: High-quality bar review for Python code
- **When to use**: After Python implementations
- **For this project**: **Consider for Phase 3** before merge

#### `julik-frontend-races-reviewer`
- **Purpose**: Review JavaScript/Stimulus for race conditions
- **When to use**: After JavaScript/Stimulus changes
- **For this project**: **Use in MVP3** if adding JavaScript interactivity

#### `security-sentinel`
- **Purpose**: Security audit and vulnerability scanning
- **When to use**: For authentication, API endpoints, user input handling
- **For this project**: Consider before production deployment

#### `performance-oracle`
- **Purpose**: Performance analysis and optimization
- **When to use**: When experiencing slow operations, scaling concerns
- **For this project**: **Use if Polars operations are slow** or data is large

#### `data-integrity-guardian`
- **Purpose**: Review database migrations and data transformations
- **When to use**: DB schema changes, data backfills
- **For this project**: Useful for MVP1 delta ingestion mode

### 3. Design Agents

#### `design-iterator`
- **Purpose**: Iterate UI designs 5-10 times for refinement
- **When to use**: When initial design doesn't look right
- **For this project**: **Consider for Phase 3 Streamlit UI** if styling is off

#### `figma-design-sync`
- **Purpose**: Sync implementation with Figma designs
- **When to use**: When Figma designs are provided
- **For this project**: Optional (depends on design process)

### 4. Research Agents

#### `framework-docs-researcher`
- **Purpose**: Research framework documentation and patterns
- **When to use**: When implementing new libraries
- **For this project**: **Useful for Polars Lazy API migration**

#### `best-practices-researcher`
- **Purpose**: Research best practices and external examples
- **When to use**: Uncertain about best approach
- **For this project**: Optional (we have clear requirements)

### 5. Workflow Agents

#### `pr-comment-resolver`
- **Purpose**: Address PR comments and make requested changes
- **When to use**: When reviewer leaves comments
- **For this project**: Use as needed during code review

#### `bug-reproduction-validator`
- **Purpose**: Verify bug reports by reproducing issues
- **When to use**: When investigating bug reports
- **For this project**: Use when users report issues

#### `every-style-editor`
- **Purpose**: Format text to Every's style guide
- **When to use**: For blog posts, newsletters, documentation
- **For this project**: Skip (not part of this project)

---

## Project-Specific Recommendations

### MVP0 Implementation (Current Phase)

**Direct tools only** - No agents needed:
- Creating Pydantic models ✅
- Building contract builder ✅
- Writing export functions ✅
- Creating tests ✅
- Git workflow ✅

**Why?**
- Requirements are well-defined in CLAUDE.md
- Implementation patterns are clear
- Straightforward code generation

### MVP0 → MVP1 Transition

**Consider these agents:**
- `performance-oracle` - If Polars Lazy API migration has issues
- `framework-docs-researcher` - For Polars LazyFrame patterns
- `data-integrity-guardian` - For delta ingestion data validation

### MVP1 (Delta Ingestion)

**Recommended agents:**
- `data-migration-expert` - If complex data transformations
- `security-sentinel` - If adding authentication
- `code-simplicity-reviewer` - After major features

**Skip:**
- Frontend agents (no JavaScript yet)

### MVP2 (Governance)

**May need:**
- `architecture-strategist` - For governance features
- `performance-oracle` - If handling large metadata directories

### MVP3+ (UI/UX Enhancements)

**Will need:**
- `julik-frontend-races-reviewer` - For any JavaScript/Stimulus
- `design-iterator` - If Streamlit UI needs refinement
- `kieran-python-reviewer` - For backend API changes

---

## Common Pitfalls (What Went Wrong in MVP0)

### **❌ Pitfall 1: Skipping Activation Checklist**

**What happened in MVP0:**
- Started implementing LazyFrame migration without full impact analysis
- Discovered file upload issue halfway through
- Had to refactor twice

**How checklist would have helped:**
```
Task: "Migrate to LazyFrame"
Complexity: Medium (3-4 files expected)
Agents: Explore, Plan, test-runner
Research: Polars LazyFrame patterns
```

**Fix:** ALWAYS answer activation checklist for tasks > 30 minutes

---

### **❌ Pitfall 2: Using Manual Commands Instead of Skills**

**What happened in MVP0:**
```bash
# Manual approach:
git add .
git commit -m "feat: add models"
git push

# Better approach:
/commit
# Shows diff, generates proper message, adds Co-Authored-By
```

**Cost:** Manual approach:
- Wasted tokens (no verification step)
- No quality check before commit
- Bad habit forming

**Fix:** Use `/commit` for every commit

---

### **❌ Pitfall 3: No Systematic Code Review**

**What happened in MVP0:**
- Manually inspected code before PR
- Missed duplication in contract_builder.py (130 lines!)
- Created need for Phase 2.5 fix

**How review agents would have helped:**
```bash
/claude: use pattern-recognition-specialist on contract_builder.py
# Would have identified duplicate code immediately
```

**Fix:** Always run `/workflows:review` or individual review agents before PR

---

### **❌ Pitfall 4: No Research Before Implementation**

**What happened in MVP0:**
- Started implementing without researching Polars LazyFrame patterns
- Learned through trial and error (multiple test failures)
- Wasted time on incorrect approaches

**How research agents would have helped:**
```bash
/claude: use framework-docs-researcher to gather Polars LazyFrame patterns
# Would have provided:
# - Best practices for lazy operations
# - Common pitfalls to avoid
# - Performance optimization tips
```

**Fix:** Use best-practices-researcher or framework-docs-researcher for any unfamiliar patterns

---

## Real Example from MVP0: Polars Lazy API Migration

### **What Actually Happened (Inefficient Process)**

```
User: "Migrate all Eager API patterns to LazyFrame"

My approach:
❌ Started immediately with direct tools
❌ Used grep to find Eager API patterns manually
❌ Implemented changes without full impact analysis
❌ Ran pytest tests/ -v (one file at a time)
❌ Created commit with manual git commands
❌ Missed file upload → Lazy API issue
❌ Had to refactor load_data() twice
❌ No code review before PR

Result: Inefficient, missed issues, required rework
```

### **What Should Have Happened (Proper Agent Usage)**

```
User: "Migrate all Eager API patterns to LazyFrame"

My approach:
✅ Use /start (assesses complexity → Medium, recommends Plan + Explore agents)
✅ Use Explore agent to find ALL Eager API patterns across codebase
✅ Use Plan agent to create migration strategy
✅ Use todos to track progress
✅ Implement with direct tools
✅ Use test-runner agent to run full suite efficiently
✅ Use /commit for proper commit with verification
✅ Use /workflows:review for multi-agent code review
✅ Use compound-docs to document learnings

Result: Efficient, comprehensive, no rework needed
```

### **The Difference**

| Aspect | Inefficient Approach | Agent-First Approach |
|--------|---------------------|----------------------|
| Time to plan | 0 minutes | 5 minutes |
| Research quality | Poor (no research) | Excellent (agent research) |
| Missed issues | 2 major (file upload, duplication) | 0 |
| Rework needed | Yes (2 refactors) | No |
| Total time | 6 hours | 4 hours |
| Quality | Lower | Higher |
| Documentation | None | Captured learnings |

---

## When to NOT Use Agents

### ❌ Skip Agents When:

1. **Task is straightforward**
   - Creating models with clear structure
   - Writing standard CRUD operations
   - Following established patterns

2. **Requirements are well-defined**
   - Spec is clear with examples
   - No design decisions needed
   - Single implementation path

3. **Time is critical**
   - Agents add overhead (token cost, latency)
   - Direct implementation is faster
   - No validation needed

4. **No specialized expertise needed**
   - No frontend JavaScript
   - No complex algorithms
   - No security concerns

### Real Example from Phase 2:

**What we did:**
- Used direct tools to write contract_builder.py
- Ran tests manually
- Used direct bash for git operations

**What we should have done:**
- Added `code-simplicity-reviewer` before merge to catch duplication
- Still use direct tools for implementation
- Add review agent as final validation step

**Result**: Phase 2 had duplicate code that required Phase 2.5 fix

---

## The `/start` Command (Recommended for MVP1)

### **Purpose**

`/start` is a custom skill that enforces proper project initiation workflow. It:
1. Analyzes task complexity automatically
2. Selects appropriate agents
3. Creates execution plan
4. Sets up tracking
5. Provides clear summary

### **When to Use**

**Use `/start` for:**
- Any feature implementation (especially MVP1 features)
- Complex bug fixes
- Refactoring tasks
- Any task you expect to take > 30 minutes

### **How to Use**

```bash
/start "Implement delta ingestion mode for CSV files"
```

**What it does:**
- Identifies this as Complex (5+ files, research needed)
- Recommends: Explore, Plan, best-practices-researcher agents
- Creates execution plan with 12 steps
- Notes: Files affected, research needed, risks
- Sets up todo tracking

### **Benefits**

**For You (User):**
- Predictability: Knows what to expect
- Early risk detection
- Better results from systematic planning

**For Me (Claude):**
- Forces planning (can't skip it)
- Reminds me which agents to use
- Creates tracking structure

**For Project:**
- Consistent approach
- Documentation of plans
- Better quality

---

## Implementation Workflow Examples

### **Simple Task Example: Fix typo in docstring**

```
1. Answer checklist (30 seconds):
   - What: Fix typo
   - Complexity: Simple (1 file)
   - Direct tools sufficient

2. Use direct tools:
   Read → Edit → Verify

3. Result: Done in 2 minutes
```

---

### **Medium Task Example: Add caching to function**

```
1. Use /start:
   /start "Add LRU cache to metadata contract loading"

2. Output shows:
   - Complexity: Medium (3-4 files)
   - Agents: Plan recommended
   - Files: export.py, test_export.py, maybe others

3. Follow recommendations:
   - Plan agent for implementation strategy
   - Direct tools for implementation
   - test-runner agent
   - /commit

4. Result: Properly planned, tested, reviewed
```

---

### **Complex Task Example: Delta Ingestion**

```
1. Use /start:
   /start "Implement delta ingestion with drift detection"

2. Output shows:
   - Complexity: Complex (8-10 files, research needed)
   - Agents: Explore, Plan, best-practices-researcher
   - Research: Drift detection patterns, schema versioning
   - Execution plan: 12 steps

3. Follow recommendations:
   - Explore agent: Map codebase
   - best-practices-researcher: Research patterns
   - Plan agent: Detailed strategy
   - Implement with tracking
   - Multiple review agents
   - compound-docs: Document learnings
   - /final-review

4. Result: Comprehensive, well-documented, robust
```

---

## Creating Custom Skills

### When Needed

Create a custom skill (`/.claude/`) when:
- Repeating the same complex workflow
- Need specialized knowledge for this project
- Want to encapsulate best practices

### Example Custom Skills for This Project

**Potential skills:**
- `/run-ci` - Run full CI pipeline locally
- `/create-feature` - Create branch with proper naming
- `/test-and-commit` - Run tests, check quality, commit
- `/prep-phase3` - Setup for Phase 3 implementation

### Skill Creation Process

1. Identify repeated workflow
2. Document steps in SKILL.md format
3. Place in `/.claude/` directory
4. Test the skill
5. Document usage

See `compound-engineering:skill-creator` for guidance on creating skills.

---

## MCP Configuration

### Current MCPs in Use

**compound-engineering plugin:**
- Browser automation (used for watching CI checks)

### Future MCPs to Consider

- **Polars MCP** - Direct Polars integration if available
- **GitHub MCP** - Enhanced GitHub operations
- **Testing MCP** - Test visualization and management

---

## Command Reference

### Essential Commands (Direct Tools)

```bash
# Development
source .venv/bin/activate
uv run pytest
uv run ruff check .
uv run ruff format .  # For formatting
uv run ruff format --check .  # For checking
uv run mypy data_canary/ --config-file pyproject.toml

# Git
git checkout -b feature/description
git commit -m "feat: description"
git push -u origin feature/description
gh pr create --title "feat: description" --body "Details"
gh pr checks --watch
gh pr merge

# Branch cleanup
git branch -d feature/description
git push origin --delete feature/description
```

### Agent Invocation Examples

```bash
# Review code for simplicity (after implementation)
/claude: use code-simplicity-reviewer on contract_builder.py

# Iterate on UI design (if needed)
/claude: use design-iterator agent with 5 iterations on Streamlit UI

# Check for performance issues
/claude: use performance-oracle to analyze Polars operations

# Review Python code quality
/claude: use kieran-python-reviewer on llm/ directory
```

---

## Decision Summary for Data Canary AI

### Current Phase (MVP0: Phase 3 Implementation)

**Use direct tools for:**
- ✅ Streamlit UI implementation
- ✅ Integration of contract builder with UI
- ✅ Testing and validation
- ✅ Git workflow

**Add review agent:**
- ✅ `code-simplicity-reviewer` before final Phase 3 merge

### Upcoming Phases

**MVP1 (Delta Ingestion):**
- Consider: `data-integrity-guardian` for data validation logic
- Consider: `performance-oracle` for large dataset handling

**MVP2 (Governance):**
- Consider: `architecture-strategist` for governance features

**MVP3 (UI/UX):**
- Will need: `design-iterator` for UI refinement
- Will need: `julik-frontend-races-reviewer` for any JavaScript

### Never Needed for This Project

- ❌ Ruby/Rails agents (kieran-rails, dhh-rails)
- ❌ TypeScript reviewer (no TypeScript in codebase)
- ❌ Every-style-editor (not publishing to Every)
- ❌ Julik frontend reviewer until JavaScript added
