# Quick Start Guide - Get Running in 5 Minutes

This guide will get you up and running with Data Canary AI in just 5 minutes.

---

## ✅ Prerequisites

1. **Python 3.13+** installed
   ```bash
   python --version  # Should show 3.13.x
   ```

2. **Git** installed

3. **API Key** from any OpenAI-compatible provider (Moonshot AI, OpenAI, etc.)

---

## 🚀 Installation (2 minutes)

### 1. Clone the repository
```bash
git clone https://github.com/lamheihung/data-canary.git
cd data-canary
```

### 2. Create and activate virtual environment
```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install dependencies
```bash
uv pip install -e .[dev]
```

### 4. Set up API key
```bash
# Create .env file
echo 'OPENAI_API_KEY="your-api-key-here"' > .env

# Or export directly
export OPENAI_API_KEY="your-api-key-here"
```

**Get a free API key:**
- **Moonshot AI** (Recommended): https://platform.moonshot.ai/ - $15 free credit
- **OpenAI**: https://platform.openai.com/ - Pay-per-use

---

## 🎬 First Run (1 minute)

### Start the application
```bash
streamlit run data_canary/app.py
```

### You'll see:
1. **Browser opens** automatically to `http://localhost:8501`
2. **File uploader** appears in the UI
3. **Four tabs**: Data Sample, Profile & Issues, AI Governance, Review & Approve

---

## 📊 Try with Sample Data (2 minutes)

### Option 1: Download sample data
```bash
# Create sample directory
mkdir -p sample_data
cd sample_data

# Download a small CSV (or use your own 10MB CSV)
wget https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv
```

### Option 2: Create minimal test data
Create a file `sample_data.csv`:
```csv
user_id,name,age,signup_date,revenue_usd
1,Alice Smith,28,2024-01-15,45.99
2,Bob Jones,35,2024-01-16,129.50
3,Carol White,22,2024-01-17,0.00
4,David Brown,41,2024-01-18,299.99
5,Eve Davis,29,2024-01-19,75.25
```

---

## 🎯 Run Your First Analysis

1. **Upload your CSV** using the file uploader
2. **Enter a table name** (e.g., `user_revenue`)
3. **Click "Run AI-Powered Analysis"**
4. **Wait ~10 seconds** while Data Canary:
   - Profiles your data (nulls, duplicates, stats)
   - Analyzes column names for conventions
   - Suggests optimal data types
   - Detects column roles (PK, Metric, etc.)

5. **Review the four tabs**:
   - **Data Sample**: Preview first 5 rows
   - **Profile & Issues**: Statistical overview and data quality issues
   - **AI Governance**: AI suggestions for naming and types
   - **Review & Approve**: Edit and accept/reject AI recommendations

6. **Finalize the contract**:
   - Review AI suggestions in the "Review & Approve" tab
   - Override any recommendations you disagree with
   - Click "Approve Schema & Export"

7. **See success message**:
   - ✅ Parquet file created
   - ✅ Metadata contract saved as JSON
   - ✅ Transformation summary displayed

---

## 🎉 What Just Happened?

Data Canary AI:
1. ✅ **Analyzed** your CSV file statistically
2. ✅ **Reviewed** column names for naming convention violations
3. ✅ **Suggested** optimized data types (Int32 vs Int64, etc.)
4. ✅ **Identified** column roles (primary key, metrics, categories)
5. ✅ **Created** a Parquet file with proper schema
6. ✅ **Generated** a metadata contract for future drift detection

For detailed information about Data Canary's AI-powered analysis pipeline, see [Architecture Overview](./architecture.md#data-flow).

---

## 🔍 Understanding the Output

Your output directory will contain:

```
output/
├── user_revenue_2025.parquet          # Your data in optimized format
└── user_revenue_2025_metadata.json    # The "contract" with metadata
```

### metadata.json contains:
- **Identity**: Table name, source, created date
- **Physical Schema**: Column mappings (source → target names)
- **Statistical Profile**: Baseline stats for drift detection

---

## 🚀 Next Steps

### For Data Engineers:
- Process multiple files with the same schema
- Set up automated pipelines with the metadata contracts
- Use the Parquet files in your ETL workflows

### For Developers:
- Read the [Development Guide](./development-guide.md)
- Explore the [Architecture](./architecture.md)
- Check out the [source code](../data_canary/)

### For Everyone:
- Try larger files (up to 1GB works well!)
- Experiment with different data types
- Review the AI suggestions and provide feedback

---

## 🔧 Basic Troubleshooting

### "Module not found" errors:
```bash
# Ensure venv is activated
source .venv/bin/activate

# Reinstall in dev mode
uv pip install -e .[dev]
```

### "API key not found":
```bash
# Check .env exists
cat .env

# Or export manually
export OPENAI_API_KEY="your-key-here"
```

### Streamlit won't start:
```bash
# Check Streamlit is installed
uv pip list | grep streamlit

# Reinstall if needed
uv pip install streamlit
```

---

## 💡 Tips for Success

1. **Start small**: Test with 10-100 rows before processing GBs of data
2. **Review AI suggestions**: The AI is helpful but not perfect - verify recommendations
3. **Use good column names**: AI works best with descriptive names ("user_id" not "col1")
4. **Check data quality**: Review the Profile & Issues tab for data problems
5. **Save your metadata.json**: This enables drift detection in future versions

---

## 📖 Learn More

- [Development Guide](./development-guide.md) - Full development setup
- [Architecture](./architecture.md) - How Data Canary works under the hood
- [Project Overview](./project-overview.md) - Product vision and roadmap

---

**⏱️ Time to first success: ~5 minutes**

**Next step: Process your own data! 🎉**

---

**Document version:** 1.0
**Created:** 2026-01-13
**For:** New Data Canary AI Users
