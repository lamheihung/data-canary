# Data Canary AI - Project Overview

**🎯 The AI-Powered Schema Designer & Drift Detection Companion**

---

## Executive Summary

Data Canary AI is a tool designed for data engineers to bridge the gap between raw data discovery and production-ready ingestion. It automates the tedious work of table design, naming convention enforcement, and data quality monitoring using an "AI-First" approach. By leveraging Python Polars and Active Metadata, it acts as a senior architect sitting next to the engineer, suggesting optimized schemas and alerting them to data drift.

---

## Problem Statement

### Three Core Problems Solved

**1. Manual Discovery**
Engineers waste time running df.describe() and manually mapping CSV headers to database types.

**2. Silent Data Drift**
Ingestion pipelines often fail or store low-quality data because schema changes or statistical shifts (like null spikes) go unnoticed.

**3. Inconsistent Naming**
Lack of enforcement leads to a "data swamp" with messy, unstandardized column names.

---

## Core Tech Stack

- **Engine**: Python Polars (utilizing Lazy API & Streaming for memory-efficient profiling)
- **Storage**: Apache Parquet (for the data) and JSON (for the Metadata "Contract")
- **UI**: Streamlit (for MVP0/1 review cycles)
- **AI Integration**: LLM-assisted profiling for semantic role identification and naming suggestions

---

## Product Roadmap

### MVP0: The Foundation (✅ COMPLETE)
**Focus:** From Raw CSV to Approved Parquet

**Features:**
- ✅ File ingestion (CSV, Parquet) with Polars
- ✅ AI-powered column role detection (PK, Metric, Event Marker, Category)
- ✅ Type optimization suggestions (Int32 vs Int64 based on min/max)
- ✅ Interactive Streamlit UI for human-in-the-loop approval
- ✅ Naming convention enforcement and suggestions
- ✅ Parquet output generation with schema transformations
- ✅ Metadata contract creation (JSON with Identity + Physical Schema + Statistical Profile)
- ✅ Source → Target name mapping with full traceability
- ✅ Comprehensive test suite (59 tests, 100% passing)

**Status:** Production-ready for files > 1GB

---

### MVP1: Monitoring & Delta Ingestion (In Development)
**Focus:** Guardrails for recurring data with automatic mode detection

**Key Innovation:** System automatically detects which mode to use:

**Initialization Mode** (when metadata.json doesn't exist):
- All MVP0 features for new data sources
- Human-in-the-loop approval workflow
- Contract creation and Parquet materialization

**Delta Ingestion Mode** (when metadata.json exists):
- Batch processing for multiple CSVs or daily delta files
- Automated audit against metadata.json baseline
- Drift detection:
  - **Schema Drift**: New or dropped columns
  - **Type Drift**: Data type changes (String in Int column)
  - **Null/Value Drift**: Significant shifts in null percentages or value ranges
- Health Report generation with warnings/errors
- User approval workflow for changes
- Conditional append with version control

---

### MVP2: Governance & Modernization (Future)
**Focus:** Scaling standards across the organization

**Planned Features:**
- **Semantic Renaming**: AI suggests modern naming conventions while maintaining original source names as aliases
- **Pattern Learning**: AI scans centralized metadata directory to suggest names based on previously approved tables
- **Organization-wide standards enforcement**
- **Data catalog integration**

---

## Metadata Schema Structure (The "Contract")

The metadata.json serves as the "single source of truth" with three logical blocks:

### 1. Identity
- Table Name
- Version
- Source/Storage Paths
- Created/Updated Timestamps
- Created By

### 2. Physical Schema
- **source_name**: Original CSV header
- **target_name**: Approved standardized name
- **data_type**: Polars-specific type
- **is_nullable**: Boolean constraint
- **role**: Column role (primary_key, metric, event_marker, category)
- **description**: Human-readable column description

### 3. Statistical Profile (The Fingerprint)
- **null_count_pct**: Baseline for null drift detection
- **cardinality**: For identifying categorical changes
- **quantiles**: 25th, 50th, 75th percentiles to detect distribution shifts
- **min/max/mean**: For numeric range validation
- **unique_values**: Top values for categorical columns

---

## Workflow Design

### Initialization Mode
```
Raw CSV/Parquet
       ↓
Polars LazyFrame (memory-efficient profiling)
       ↓
Statistical Analysis + AI Suggestions
       ↓
Human Review & Override (Streamlit UI)
       ↓
Approve → Write Parquet + JSON Metadata Contract
```

### Delta Ingestion Mode (MVP1)
```
New Data Arrives
       ↓
Load Existing metadata.json Contract
       ↓
Profile New Data + Compare to Baseline
       ↓
Drift Detection (Schema/Type/Value)
       ↓
Generate Health Report
       ↓
User Review → Accept/Reject Changes
       ↓
Conditional Append + Update metadata.json
```

---

## Development Principles

### AI-First Design
AI capabilities are core, not add-on features. The system leverages LLMs for semantic understanding, not just statistical analysis.

### Lazy Evaluation
Handle arbitrarily large datasets using Polars Lazy API with streaming capabilities.

### Human-Centered
**"AI suggests, humans decide"** - Always provide override paths and maintain human-in-the-loop workflows.

### Traceability
Preserve source-to-target mappings for auditability and debugging. Never lose the connection back to original column names.

### Trust but Verify
The AI provides suggestions, but users maintain control. All AI recommendations can be reviewed and overridden.

---

## Key Benefits

### For Data Engineers
- **10x faster** schema design and data profiling
- **Proactive drift detection** prevents pipeline failures
- **Standardized naming** improves data discoverability
- **Full audit trail** for compliance and debugging

### For Data Teams
- **Consistent schemas** across the organization
- **Automated quality checks** reduce manual review
- **Metadata contracts** enable reliable data sharing
- **Pattern learning** improves over time

### For the Business
- **Faster time-to-insight** with automated data preparation
- **Higher data quality** through proactive monitoring
- **Reduced data swamp** with enforced naming conventions
- **Lower maintenance costs** with self-documenting schemas

---

## Getting Started

Ready to try Data Canary AI?

👉 **[Quick Start Guide](./QUICKSTART.md)** - Get running in 5 minutes

For technical implementation details, see [Architecture Overview](./architecture.md).

---

**Document version:** 2.0
**Last updated:** 2026-01-13
**For:** Product managers, stakeholders, and new team members
