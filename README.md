# 🐤 Data Canary AI: The Schema Designer & Drift Detection Companion

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.13+](https://img.shields.io/badge/Python-3.13%2B-blue)](https://www.python.org/)
[![Framework: Polars](https://img.shields.io/badge/Polars-v0.20%2B-purple)](https://www.pola.rs/)
[![CI Status](https://github.com/lamheihung/data-canary/actions/workflows/ci.yml/badge.svg)](https://github.com/lamheihung/data-canary/actions/workflows/ci.yml)

**Data Canary AI** is an AI-powered tool designed for data engineers to bridge the gap between raw data discovery and production-ready ingestion. It automates table design, naming convention enforcement, and data quality monitoring using an "AI-First" approach.

By leveraging Python Polars for high-performance profiling and LLMs for semantic analysis, Data Canary acts as a senior architect sitting next to the engineer, suggesting optimized schemas and alerting them to data drift.

---

## 🚀 Key Features

* **High-Performance Profiling**: Built on **Polars** Lazy API & Streaming for memory-efficient analysis of large datasets (CSV, Parquet)
* **AI-Powered Schema Design**: Automatically detects column roles and suggests optimal data types
* **Human-in-the-Loop**: AI suggests; you decide. Interactive Streamlit UI for reviewing AI recommendations
* **Metadata Contracts**: Saves `metadata.json` containing physical schema and statistical baselines for drift detection
* **Drift Detection**: Continuously monitors incoming data for schema, type, and value drift (MVP1)
* **Production Ready**: Exports validated data as Parquet files with complete metadata contracts

---

## ⚙️ Quick Start

Get up and running in 5 minutes:

```bash
# Clone and install
git clone https://github.com/lamheihung/data-canary.git
cd data-canary
uv venv
source .venv/bin/activate
uv pip install -e .[dev]

# Set API key
export OPENAI_API_KEY="your_api_key_here"

# Run the application
streamlit run data_canary/app.py
```

For detailed setup instructions, see the [Quickstart Guide](./docs/QUICKSTART.md).

---

## 📋 Product Roadmap

### MVP0: Single Source Initialization ✅ COMPLETE
Focus: From raw CSV to approved Parquet with metadata contract

**Completed Features:**
- ✅ File ingestion (CSV, Parquet) with Polars
- ✅ AI-powered column role detection
- ✅ Type optimization suggestions
- ✅ Interactive Streamlit UI for human-in-the-loop approval
- ✅ Parquet output generation with schema transformations
- ✅ Metadata contract creation (JSON with Identity + Physical Schema + Statistical Profile)
- ✅ Comprehensive test suite (59 tests, all passing)

### MVP1: Monitoring & Delta Ingestion (In Development)
Focus: Guardrails for recurring data with automatic mode detection

**Planned Features:**
- **Delta Ingestion**: Process multiple files or daily updates
- **Automated Auditing**: Compare incoming data against metadata baseline
- **Drift Detection**: Schema, type, and value drift alerts
- **Health Reports**: Warnings/errors before data ingestion
- **Approval Workflow**: Accept/reject detected changes

See [Project Overview](./docs/project-overview.md) for detailed roadmap.

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| [Quickstart Guide](./docs/QUICKSTART.md) | Get running in 5 minutes with sample data |
| [Architecture Overview](./docs/architecture.md) | System design and technical decisions |
| [Development Guide](./docs/development-guide.md) | Setup, workflows, and contribution guidelines |
| [Project Overview](./docs/project-overview.md) | Product vision, requirements, and roadmap |

For troubleshooting common issues, see the [Troubleshooting Guide](./docs/troubleshooting.md).

---

## 🤝 Contributing

Contributions are welcome! Please see our [Development Guide](./docs/development-guide.md) for:
- Development setup and workflows
- Coding standards and best practices
- Testing requirements and guidelines
- Pull request process

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
