# Excel Data Chunker - Project Overview

## 📦 What You Have

A complete, production-ready Python solution for chunking large Excel files into token-efficient markdown documents for LLM processing.

## 📂 Project Structure

```
.
├── excel_chunker.py          # Main chunking engine (executable)
├── demo.py                   # Demo script - generate sample outputs
├── requirements.txt          # Python dependencies
├── README.md                 # Complete documentation
├── QUICKSTART.md             # Quick start guide
├── PROJECT_OVERVIEW.md       # This file
├── sample_data.xlsx          # Generated sample data (from demo)
└── demo_*.md                 # Generated example outputs
```

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the demo to see it working
python demo.py

# 3. Use on your own Excel file
python excel_chunker.py your_file.xlsx --summary-only
```

## 🎯 Core Features

| Feature | Benefit |
|---------|---------|
| **Smart Chunking** | Splits large files into manageable pieces |
| **Two Modes** | Full data or summaries (90% token reduction!) |
| **Metadata** | Automatically extracts data types, statistics, missing data |
| **Markdown Output** | Easy to paste into LLM prompts |
| **Production Ready** | Error handling, validation, configurable options |
| **Well Documented** | Comments, docstrings, and usage examples included |

## 📊 Key Metrics

For a typical 1000-row spreadsheet:

- **Full Data + Chunking**: ~30,000 tokens
- **Summary Mode**: ~3,000 tokens (90% reduction)

## 💡 Use Cases

1. **LLM Data Analysis**: Feed structured data to Claude, GPT-4, etc.
2. **Report Generation**: Automated data summarization
3. **Data Exploration**: Quick understanding of large datasets
4. **Token Optimization**: Reduce API costs and processing time
5. **Batch Processing**: Automate chunking for multiple files

## 📖 Documentation

- **README.md**: Complete feature documentation and examples
- **QUICKSTART.md**: Fast guide to get started
- **excel_chunker.py**: Well-commented source code

## 🔧 Command Reference

```bash
# Basic
python excel_chunker.py data.xlsx

# With options
python excel_chunker.py data.xlsx \
  --chunk-size 75 \
  --output output.md \
  --summary-only

# Help
python excel_chunker.py --help
```

## 📈 Performance Comparison

Generated with 250 rows, 8 columns:

| Mode | File Size | Est. Tokens | Use Case |
|------|-----------|-------------|----------|
| Full Data (50 rows/chunk) | 29.4 KB | 7,354 | Detail-focused analysis |
| Summary Only | 3.9 KB | 965 | Budget-conscious, pattern detection |
| Detailed (25 rows/chunk) | 30.8 KB | 7,709 | Granular segment analysis |

## 🛠️ Technologies Used

- **pandas**: Excel reading and data manipulation
- **openpyxl**: Excel file support
- **tabulate**: Markdown table generation
- **Python 3.7+**: Core language

## ✨ Key Implementation Details

### Two Chunking Modes

**Full Data Mode**
- Complete data tables for each chunk
- Best for detailed analysis and verification
- Higher token cost

**Summary Mode**
- Min/max/average for numeric columns
- Unique value counts for categorical columns
- 90% token savings on average
- Best for pattern detection and high-level analysis

### Output Structure

Each markdown file includes:
1. Dataset metadata (rows, columns, data types)
2. Statistical summaries
3. Missing data indicators
4. Table of contents for easy navigation
5. Individual chunks with summaries or full data

## 🎓 Example Workflow

```
1. Prepare Excel file
   └─ your_data.xlsx (1000+ rows)

2. Run chunker
   └─ python excel_chunker.py your_data.xlsx --summary-only

3. Use result with LLM
   └─ Copy your_data_chunks.md
   └─ Paste into Claude/GPT-4 prompt
   └─ Ask analysis questions

4. Get results
   └─ LLM processes 10x fewer tokens
   └─ Lower cost, faster response
   └─ Accurate summaries of large datasets
```

## 🔍 Sample Output Structure

```
# Excel Data Chunks

**Source File**: sales_data.xlsx
**Generated**: 2026-05-07 10:30:45
**Mode**: Summary

## Table of Contents
1. [Dataset Summary](#dataset-summary)
2. [Chunk 1](#chunk-1)
... (more chunks)

## Dataset Summary
- **Total Rows**: 1000
- **Total Columns**: 8
... (statistics, data types)

## Data Chunks

### Chunk 1 Summary
- **Sales**: min=1000, max=9000, avg=5500
... (all chunks)
```

## 🚀 Next Steps

1. **Try the demo**: `python demo.py`
2. **Read QUICKSTART.md**: Get up and running in 5 minutes
3. **Check README.md**: Full documentation and examples
4. **Run on your data**: `python excel_chunker.py your_file.xlsx`

## 📝 Notes

- Handles Excel files with 1000+ rows efficiently
- Automatically detects data types and patterns
- Graceful error handling for corrupted/invalid files
- Highly configurable chunk sizes and output formats
- Ready to integrate into larger data pipelines

---

**Ready to get started?** See QUICKSTART.md for immediate usage!
