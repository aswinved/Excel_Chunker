# Quick Start Guide

## Installation

```bash
pip install -r requirements.txt
```

## Basic Usage

### 1. Convert Your Excel File to Markdown Chunks

```bash
python excel_chunker.py your_file.xlsx
```

This creates `your_file_chunks.md` with 50 rows per chunk.

### 2. Use Different Modes Based on Your Needs

#### Full Data Mode (Best for detailed analysis)
```bash
python excel_chunker.py large_dataset.xlsx --chunk-size 50
```
Output: Complete data tables with all row values visible

#### Summary Mode (Best for token efficiency - 90% reduction!)
```bash
python excel_chunker.py large_dataset.xlsx --summary-only
```
Output: Statistical summaries and key metrics only

#### Mix & Match
```bash
python excel_chunker.py data.xlsx --chunk-size 100 --output my_output.md
```

## Real-World Example: Using with Claude

### Step 1: Generate the chunks
```bash
python excel_chunker.py sales_data.xlsx --summary-only --output sales_chunks.md
```

### Step 2: Copy the markdown content and use with Claude

**Prompt:**
```
Analyze this sales data and identify:
1. Top performing regions
2. Best selling products
3. Trends over time
4. Manager performance

[Paste content from sales_chunks.md here]
```

## Token Usage Guide

| Scenario | Command | Token Size | Use Case |
|----------|---------|------------|----------|
| Quick analysis | `--summary-only` | ~750 tokens | Budget-conscious, focus on patterns |
| Detailed analysis | `--chunk-size 50` | ~7,000 tokens | Full data exploration, detailed review |
| Very large files | `--chunk-size 100 --summary-only` | ~3,000 tokens | High-volume data with limited budget |
| Granular chunks | `--chunk-size 25` | ~14,000 tokens | Deep analysis of specific segments |

## Output Structure

Each generated markdown file includes:

```
📋 Header
├─ Source file name
├─ Generation timestamp
└─ Mode indication

📑 Table of Contents
└─ Quick navigation to all sections

📊 Dataset Summary
├─ Row/column counts
├─ Column data types
├─ Numeric statistics
└─ Missing data info

📦 Data Chunks
└─ 5-50 individual chunks with either:
   ├─ Full data tables (Full Data Mode)
   └─ Statistical summaries (Summary Mode)
```

## Common Use Cases

### Use Case 1: Train Your LLM on Structured Data
```bash
python excel_chunker.py customer_data.xlsx --summary-only
```
→ Get aggregate patterns with minimal tokens

### Use Case 2: Deep Data Analysis
```bash
python excel_chunker.py quarterly_report.xlsx --chunk-size 25
```
→ 25-row chunks for granular insights

### Use Case 3: Processing Multiple Files
```bash
for file in *.xlsx; do
  python excel_chunker.py "$file" --chunk-size 75
done
```

### Use Case 4: Combine with other tools
```bash
# Generate chunks
python excel_chunker.py data.xlsx --output data.md

# Process with other tools or store for later
cat data.md | your_processing_script.py
```

## Tips & Tricks

1. **Test your chunk size**: Start with 50 rows, adjust based on your needs
2. **Use summary mode first**: Get the overview with 90% fewer tokens
3. **Combine modes**: Use summary to understand structure, then full data for deep dives
4. **Archive chunks**: Save generated markdown files for reference
5. **Chain with LLM API**: Automate the analysis pipeline

## Troubleshooting

**Error: "File not found"**
→ Check the file path and ensure the file exists

**Error: "No such sheet"**
→ The script loads Sheet1 by default. Excel file must have a Sheet1

**Output is too large**
→ Use `--summary-only` or increase `--chunk-size` to reduce output

**Chunks seem incomplete**
→ Check if your Excel has formatting/merged cells - the script reads raw data

## Demo

Want to see it in action?
```bash
python demo.py
```

This generates 3 sample output files showing different chunking strategies.

## Advanced: Custom Processing

You can modify `excel_chunker.py` to:
- Add custom column filters
- Change chunk size dynamically
- Add custom summarization logic
- Generate different output formats
- Integrate with data pipelines

See the source code for customization options!

---

**Questions?** Check the README.md for detailed documentation.
