# Troubleshooting Guide

This guide covers common issues during Data Canary AI development and deployment, organized by problem type.

---

## 📋 Setup Issues

### "OPENAI_API_KEY not found"

**Symptoms:**
```
Error: OPENAI_API_KEY environment variable not set
```

**Root Cause:** LLM integration requires API credentials to function.

**Solutions:**
```bash
# Option 1: Export environment variable (temporary)
export OPENAI_API_KEY="sk-..."

# Option 2: Create .env file (persistent, not committed)
echo "OPENAI_API_KEY=sk-..." > .env

# Option 3: Set in IDE run configuration
# PyCharm/VSCode: Add to environment variables in run config
```

**Best Practice:** Use .env file for local development, environment variables for production.

---

### Virtual Environment Issues

**Symptoms:**
```
ModuleNotFoundError: No module named 'data_canary'
ImportError: cannot import name 'XYZ'
```

**Root Cause:** Virtual environment not activated or package not installed.

**Solutions:**
```bash
# 1. Activate virtual environment
source .venv/bin/activate  # macOS/Linux
# OR
.venv\Scripts\activate  # Windows

# 2. Install package in development mode
uv pip install -e .[dev]

# 3. Verify installation
python -c "import data_canary; print('✅ Successfully imported')"
```

---

## ⚙️ Runtime Issues

### "File too large" error

**Symptoms:** Streamlit shows upload limit errors or processing is very slow.

**Root Cause:** Application not optimized for large files.

**Solutions:**
```python
# Option 1: Use Polars Lazy API (recommended)
lf = pl.scan_csv("huge_file.csv")  # Lazy evaluation
df = lf.collect(streaming=True)    # Process in chunks

# Option 2: Process only needed columns
lf = pl.scan_csv("large.csv").select(["col1", "col2"])

# Option 3: Use approximations for speed
df.select([
    pl.col("*").null_count(),
    pl.col("*").approx_unique(),  # Faster than exact count
    pl.col("*").mean()
]).collect()
```

**Performance Targets:**
- Files < 100MB: < 5 seconds
- Files < 1GB: < 30 seconds
- Files < 10GB: < 5 minutes (with Lazy API)

---

### "LLM returned invalid JSON"

**Symptoms:**
```
pydantic.error_wrappers.ValidationError: 1 validation error
```

**Root Cause:** AI model didn't follow the schema instructions.

**Solutions:**
```python
# 1. Verify schema in system prompt (check llm/prompts.py)
system_prompt = f"""You are a data quality analyst. Respond in JSON that matches this schema: {schema_definition}"""

# 2. Try a more capable model
# In .env
OPENAI_MODEL_NAME="kimi-k2-thinking"

# 3. Add retry logic with exponential backoff
import time
for attempt in range(3):
    try:
        return call_llm_with_schema()
    except ValidationError as e:
        if attempt == 2:  # Last attempt
            raise
        time.sleep(2 ** attempt)  # Wait 2s, 4s, 8s

# 4. Log failed responses for analysis
logger.error(f"LLM returned invalid JSON: {response}")
```

**Best Practice:** Always wrap LLM calls in try/except and log failures for analysis.

---

### "null_count_pct > 100%" in results

**Symptoms:** Statistical impossibilities in profiling results.

**Root Causes:**
- Race condition in data processing
- Schema mismatch between operations
- Column name duplication

**Solutions:**
```python
# 1. Verify DataFrame schema expectations
assert df.schema == expected_schema, f"Schema mismatch: {df.schema}"

# 2. Check for column name duplicates
duplicates = [col for col in df.columns if df.columns.count(col) > 1]
assert len(duplicates) == 0, f"Duplicate columns found: {duplicates}"

# 3. Validate before and after transformations
original_cols = df.columns
df_processed = apply_transformations(df)
assert len(original_cols) == len(df_processed.columns)
```

**Best Practices:**
- Validate schema at function boundaries
- Use Polars Lazy API for consistency
- Add assertions in development to catch issues early

---

## 🐛 CI/Development Issues

### CI Pipeline Fails After Merge to Main

**Cause:**
- Merged PR with failing CI checks
- Main branch now has failing status

**Prevention:**
- ALWAYS wait for all checks to pass before merging
- Use: `gh pr checks --watch` to monitor
- If documentation-only change, still wait (CI validates structure)

---

### CI Pipeline Fails on GitHub but Passes Locally

**Symptoms:** GitHub Actions shows ❌ while local tests show ✅.

**Root Causes:**
- Different Python version in CI (we use 3.13)
- Missing dependencies in CI environment
- Code duplication not caught locally
- Virtual environment not activated locally

**Solutions & Prevention:**
```bash
# 1. Verify Python version matches CI (3.13.9)
python --version

# 2. Clean install test (catches dependency issues)
rm -rf .venv
uv venv
source .venv/bin/activate
uv pip install -e .[dev]
uv run pytest  # Should match CI results

# 3. Check for code duplication
git diff --staged | grep -E "^\+.*def "  # Look for duplicate functions

# 4. Run exact CI commands locally
cat .github/workflows/ci.yml | grep -A 5 "run:"
# Execute those commands in your terminal
```

**Pre-commit Checklist (MANDATORY):**
```bash
# Before every push:
source .venv/bin/activate
uv run pytest && uv run ruff check . && uv run ruff format --check . && uv run mypy data_canary/
```

---

### Merge Conflicts in Schema Files

**Symptoms:**
```
Conflicts in schemas/data_models.py
```

**Root Cause:** Multiple PRs modifying Pydantic models simultaneously.

**Solution:**
```bash
# 1. Merge main into feature branch
git checkout feature/DATA-123
git merge main

# 2. Resolve conflicts manually
# Look for <<<<<<<, =======, >>>>>>> markers
# Keep both changes when appropriate

# 3. Test schema validation
uv run pytest tests/test_data_models.py
uv run mypy data_canary/schemas/

# 4. Verify runtime behavior
uv run pytest tests/test_contract_builder.py  # Integration tests

# 5. Complete merge
git add schemas/data_models.py
git commit -m "fix: resolve schema merge conflicts"
```

**Prevention:**
- Keep PRs small and focused
- Avoid parallel changes to the same schema files
- Communicate schema changes in team channels

---

### Python 3.13 Deprecation Warnings

**Current warnings (acceptable for MVP0):**
```
DeprecationWarning: datetime.datetime.utcnow() is deprecated
```

**Guidance:**
- Acceptable temporarily with MVP0 scope
- DO NOT use `datetime.utcfromtimestamp()` (also deprecated)
- Future fix: Use `datetime.now(timezone.utc)`

---

## 🛠️ Performance Issues

### MyPy Type Errors with Polars

**Problem:**
```
error: "Sequence[str]" has no attribute "append"
```

**Cause:**
Polars schema inference creates immutable sequences.

**Solution:**
Add explicit type annotation:
```python
transformation_log: List[Dict[str, Any]] = []
transform_record: Dict[str, Any] = {
    "column": col_name,
    "actions": [],  # type: ignore
}
```

---

### Ruff Formatting Fails

**Problem:**
```
Would reformat: data_canary/core/contract_builder.py
```

**Solution:**
```bash
# Apply formatting
uv run ruff format .

# Verify it worked
uv run ruff format --check .
```

---

## 📈 Data Quality Issues

### Performance Degradation with Large Files

**Solutions:**
```python
# Use streaming for very large files (10GB+)
df = pl.scan_csv("huge.csv")
for chunk in df.collect(streaming=True).iter_chunks():
    process(chunk)

# Or process in batches
batch_size = 1_000_000
for i in range(0, total_rows, batch_size):
    batch = df.slice(i, batch_size)
    profile = process_batch(batch)
```

---

## 🐛 Debugging Checklist

When encountering an issue, run through this checklist:

### Pre-flight Checks
- [ ] Virtual environment activated (`source .venv/bin/activate`)
- [ ] Python version is 3.13.x (`python --version`)
- [ ] All dependencies installed (`uv pip install -e .[dev]`)
- [ ] Environment variables set (OPENAI_API_KEY, etc.)

### Quick Fixes
- [ ] Reinstall package in dev mode
- [ ] Clear __pycache__ directories: `find . -type d -name __pycache__ -exec rm -rf {} +`
- [ ] Restart Python kernel / Streamlit
- [ ] Check file paths are absolute, not relative

### Verification Steps
- [ ] Run minimal test case to isolate issue
- [ ] Check logs for error stack traces
- [ ] Verify data file format and encoding
- [ ] Test with small sample data first

---

## 📊 Common Error Patterns

| Error Pattern | Likely Cause | Quick Fix |
|---------------|--------------|-----------|
| `ModuleNotFoundError` | Venv not activated or package not installed | Activate venv + `uv pip install -e .[dev]` |
| `KeyError: 'OPENAI_API_KEY'` | Missing environment variable | Set OPENAI_API_KEY in .env or export |
| `ValidationError` from Pydantic | LLM returned invalid JSON | Check prompts.py schema, add retry logic |
| Memory errors on large files | Using Eager API instead of Lazy | Switch to `pl.scan_csv()` + `collect(streaming=True)` |
| `TypeError: unsupported operand` | Polars/pandas type mismatch | Verify column types with `df.schema` |
| `FileNotFoundError` | Wrong working directory | Use absolute paths, check `pwd` |

---

## 🔗 Related Documentation

- [Development Guide](./development-guide.md) - Complete development workflows
- [Architecture](./architecture.md) - System design and patterns
- [Project Status](./refer/project-status.md) - Current phase and blockers

---

**Document version:** 1.0
**Created:** 2026-01-13
**For:** Data Canary AI Development
