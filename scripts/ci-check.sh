#!/bin/bash

# Data Canary AI - Pre-Commit CI Check Script
# Runs all quality checks in a single command to minimize token usage
# See: docs/development-guide.md#pre-commit-checklist

set -e  # Exit on first error

echo "=================================="
echo "Data Canary AI - Pre-Commit Checks"
echo "=================================="
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found"
    echo "   Run: uv venv && source .venv/bin/activate && uv pip install -e .[dev]"
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate
echo "✅ Virtual environment activated"
echo ""

# 1. Run tests
echo "📋 Running pytest..."
pytest tests/ -v --tb=short
if [ $? -eq 0 ]; then
    echo "✅ All tests passed"
else
    echo "❌ Tests failed"
    exit 1
fi
echo ""

# 2. Run ruff check (linting)
echo "🔍 Running ruff check..."
ruff check .
if [ $? -eq 0 ]; then
    echo "✅ Linting passed"
else
    echo "❌ Linting failed"
    exit 1
fi
echo ""

# 3. Run ruff format check
echo "🎨 Running ruff format check..."
ruff format --check .
if [ $? -eq 0 ]; then
    echo "✅ Formatting is clean"
else
    echo "❌ Formatting issues found"
    echo "   Run: ruff format . to fix"
    exit 1
fi
echo ""

# 4. Run mypy type checking
echo "📝 Running mypy type check..."
mypy data_canary/ --config-file pyproject.toml
if [ $? -eq 0 ]; then
    echo "✅ Type checking passed"
else
    echo "❌ Type checking failed"
    exit 1
fi
echo ""

# 5. Run bandit security scan
echo "🔒 Running bandit security scan..."
bandit -r data_canary/
if [ $? -eq 0 ]; then
    echo "✅ Security scan passed"
else
    echo "❌ Security issues found"
    exit 1
fi
echo ""

echo "=================================="
echo "✅ ALL CHECKS PASSED"
echo "=================================="
echo ""
echo "Ready to commit!"
