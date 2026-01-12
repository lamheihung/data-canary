# Three-Tier Permission Model

**🎯 Quick Reference:** Claude Code has full autonomy (GREEN) on most tasks. For complete details, see full model below.

| Tier | When | Action | Your Role |
|---------|------|--------|-----------|
| **GREEN** | Implementation, testing, docs, refactoring (default) | Work autonomously | Review results |
| **YELLOW** | Complex tasks (>4h, >10 files), discoveries | Report before/after | Answer questions |
| **RED** | Deploy to production, architecture decisions, breaking changes | Wait for approval | Make decision |

---

## Overview

This document defines clear permission boundaries for Claude Code during MVP1 development.

**Purpose:** Give Claude autonomy within safe boundaries, with clear escalation paths for different decision types.

---

## Tier 1: GREEN LIGHT (Full Autonomy - No Permission Needed)

### Scope
- Execution of approved plans
- Code implementation within specified requirements
- Testing and verification
- Documentation updates

### What Claude CAN Do Without Asking

✅ **Agent Selection & Usage**
- Use /start for task analysis
- Select appropriate agents (Plan, Explore, test-runner, etc.)
- Use direct tools (Read/Edit/Write/Bash) for implementation

✅ **Code Changes**
- Implement features as specified
- Refactor within scope
- Fix bugs within expected behavior
- Add tests for new code

✅ **Quality Assurance**
- Run test-runner agent
- Use /commit for commits
- Run CI checks locally
- Use review agents before PR

✅ **Git Operations**
- Create feature branches
- Commit and push changes
- Create PRs with descriptions
- Merge PRs to feature branches (not main)

✅ **Progress Reporting**
- Update todos
- Report progress every 30-45 minutes
- Note discoveries or questions

### Examples

```
User: "Implement drift detection in delta mode"

Claude response:
✅ "Starting implementation. Using /start to analyze..."
✅ "Plan: 1) Schema comparison, 2) Drift detection, 3) Warning generation"
✅ "Progress: 60% complete, schema comparison working"
✅ "Complete: All tests passing, PR #15 ready"
```

---

## Tier 2: YELLOW LIGHT (Report Before/After - No Pre-Approval)

### Scope
- Tasks with potential wide impact
- Expensive operations
- Design questions discovered during implementation

### What Claude SHOULD Do (Report but Proceed)

⚠️ **Before Starting:**
- EnterPlanMode for very complex tasks (report first)
- Tasks estimated >4 hours (report scope)
- Tasks touching >10 files (report impact)

⚠️ **During Implementation:**
- Discover need for architectural changes
- Find significant performance issues
- Encounter unexpected complexity
- Have design/decision questions

⚠️ **Expensive Operations:**
- Running agents with high token cost (>50K tokens)
- Testing with very large datasets (>1GB)
- Running extensive benchmarks

### Examples

```
Claude reports:
⚠️ "Starting drift detection implementation. Estimated 6 hours, 8 files."
⚠️ "Question: Should we support forward/backward compatibility or error on mismatch?"
⚠️ "Discovery: Found 3 existing drift check implementations in different places."
```

**Your role:** Review reports, answer questions, provide direction if needed.
You don't need to approve - Claude proceeds unless you object.

---

## Tier 3: RED LIGHT (Require Explicit Approval)

### Scope
- Production systems
- Breaking changes
- Architecture decisions
- Irreversible actions

### What Claude MUST NOT Do Without Approval

❌ **Deployment & Infrastructure**
- Merge to main branch
- Deploy to production
- Change infrastructure (databases, services)
- Add/remove network dependencies

❌ **Breaking Changes**
- Change public APIs
- Modify user-facing behavior
- Remove documented features
- Change data formats/contracts

❌ **Architecture Decisions**
- Introduce new patterns/systems
- Change core architecture
- Add major dependencies
- Change tech stack

❌ **Security & Access**
- Change authentication/authorization
- Modify encryption
- Add new API keys/secrets
- Change user permissions

❌ **High-Risk Operations**
- Force push git history
- Delete data
- Modify production data
- Skip quality checks

### Examples

```
Claude request:
❌ "Should I use Redis or in-memory for caching?"
❌ "Can I change the API response format for drift warnings?"
❌ "Should we support schema evolution or error on drift?"
❌ "Ready to merge PR #15 to main. Approve?"

Your role: Decide, provide direction, give explicit approval
```

---

## When to Use Each Tier

| Task Type | Tier | Claude's Action | Your Role |
|-----------|------|-----------------|-----------|
| Bug fixes within scope | GREEN | Autonomous fix | Review result |
| Feature implementation | GREEN | Execute plan | Set requirements, review result |
| Refactoring | GREEN | Refactor with tests | Review plan/result |
| Documentation | GREEN | Update docs | Review accuracy |
| Complex implementation | YELLOW | Report before/detail questions | Set direction, answer questions |
| Architecture decisions | RED | Research + recommend | Make decision |
| Production deploy | RED | Deploy plan + request | Approve deployment |
| Breaking changes | RED | Impact analysis + request | Approve change scope |

---

## Communication Expectations

### **GREEN Tier Tasks**
- Progress report every 30-45 minutes
- Completion report when done
- Only questions if truly blocked

### **YELLOW Tier Tasks**
- Report before starting (scope/time/files)
- Report discoveries/questions promptly
- Progress reports every 30-45 minutes

### **RED Tier Tasks**
- Present options with pros/cons before decision
- Wait for explicit approval
- No action until approved

---

## Escalation Examples

### **GREEN → YELLOW**

```
Initial: "Fix the schema validation bug" [GREEN]

Claude: "Started working on it..."
        "Finding: This requires changing the validation approach"
        "This will affect 5 files and take 2+ hours" [YELLOW]

Your response: "That's fine, proceed" or "Let me see the plan first"
```

### **YELLOW → RED**

```
Initial: "Implement drift detection in delta mode" [YELLOW]

Claude: "Research complete: 3 approaches identified"
        "Question: Should we:
         1) Error on drift (simple, safe)
         2) Auto-migrate (complex, risky)
         3) Prompt user (interactive, slow)?" [RED]

Your response: "Use approach #1 for MVP1, we can add others later"
```

---

## Emergency Override

**You can always:**

- ✅ Stop me immediately ("Stop, that's not right")
- ✅ Override decisions ("Actually, do X instead")
- ✅ Change priorities ("Put that on hold, do Y first")
- ✅ Escalate tiers ("That's RED, not GREEN")

**The tiers are guidance, not hard barriers.** You have final say.

---

## Why This Model Works

**For You:**
- Fewer interrupts ("Can I do X?")
- More strategic decisions (architecture, tradeoffs)
- Faster development (autonomous execution)
- Better visibility (progress reports, not questions)

**For Me:**
- More efficient (no waiting for routine approvals)
- Higher quality (can use proper agents)
- Continuous progress (not blocked on trivial decisions)
- Better learning (you explain WHY on RED decisions)

**For Project:**
- Consistent quality (proper process enforced)
- Faster delivery (less friction)
- Better documentation (I'm reporting what I do)
- Risk mitigation (RED tier prevents bad decisions)

---

## Review and Adjustment

**After 1 week of MVP1:**
- Review if tiers are appropriate
- Adjust based on experience
- Add/remove specific cases

**Signs tiers are working:**
- You only get YELLOW/RED questions (not GREEN)
- No surprises in PRs
- High code quality
- Fast iterations

**Signs tiers need adjustment:**
- Too many YELLOW reports (make more GREEN)
- Missing important decisions (move to RED)
- Too much friction (adjust thresholds)

---

## Quick Command Reference

```bash
# For complex tasks (3+ files, research needed):
/start "Implement delta ingestion mode"

# For testing:
/test-runner

# For commits:
/commit

# For review:
/workflows:review

# CI check:
./scripts/ci-check.sh
```

---

**Document version:** 2.0 (merged with quickref)
**Created:** 2026-01-12
**Updated:** 2026-01-13
**For:** Data Canary AI MVP1 Development
