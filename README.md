# Excel Data Chunker for LLM Ingestion

A Python script that intelligently chunks large Excel files into concise, token-efficient markdown chunks optimized for Large Language Model (LLM) ingestion.

## Features

- **Smart Chunking**: Splits large Excel files into manageable chunks (configurable row sizes)
- **Data Summarization**: Provides statistical summaries for each chunk to reduce token usage
- **Metadata Extraction**: Captures column types, data ranges, and missing data patterns
- **Markdown Output**: Generates well-formatted markdown files with table of contents
- **Token Optimization**: Two modes - full data or summaries only
- **Statistics**: Automatic calculation of min/max/avg for numeric columns and unique count for categorical data

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python excel_chunker.py data.xlsx
```

This will create `data_chunks.md` with 50 rows per chunk (default).

### Specify Chunk Size

```bash
python excel_chunker.py data.xlsx --chunk-size 100
```

### Summary-Only Mode (Lowest Token Usage)

```bash
python excel_chunker.py data.xlsx --summary-only
```

This creates summaries instead of full data tables, significantly reducing token usage.

### Custom Output File

```bash
python excel_chunker.py data.xlsx --output my_chunks.md
```

### All Options

```bash
python excel_chunker.py data.xlsx \
  --chunk-size 75 \
  --output output.md \
  --summary-only
```

## Command-Line Options

```
positional arguments:
  excel_file            Path to the Excel file to chunk

optional arguments:
  -h, --help            Show help message
  -c, --chunk-size      Number of rows per chunk (default: 50)
  -o, --output          Output markdown file path (default: <input_name>_chunks.md)
  -s, --summary-only    Create summaries instead of full data (reduces token usage)
```

## Output Format

The generated markdown file includes:

1. **Header**: Source file name, generation timestamp, and mode
2. **Table of Contents**: Quick navigation to all chunks
3. **Dataset Summary**:
   - Total rows and columns
   - Data types for each column
   - Statistical summaries for numeric columns
   - Missing data overview

4. **Data Chunks**: Either full data tables or summaries organized by row ranges

### Example Output Structure

```markdown
# Excel Data Chunks

**Source File**: sales_data.xlsx
**Generated**: 2026-05-07 10:30:45
**Mode**: Full Data

## Table of Contents

1. [Dataset Summary](#dataset-summary)
2. [Chunk 1](#chunk-1)
3. [Chunk 2](#chunk-2)
...

## Dataset Summary

- **Total Rows**: 1500
- **Total Columns**: 8
- **Column Names**: Date, Product, Region, Sales, Quantity, Cost, Profit, Manager

### Data Types
- Date: datetime64[ns]
- Product: object
- ...

### Numeric Columns Statistics
|       | Sales | Quantity | Cost  | Profit |
|-------|-------|----------|-------|--------|
| count | 1500  | 1500     | 1500  | 1500   |
| mean  | 5234  | 42.3     | 3120  | 2114   |
...

## Data Chunks

### Chunk 1

**Rows**: 50 (Index 0 - 49)

| Date | Product | Region | Sales | ... |
|------|---------|--------|-------|-----|
| ...  | ...     | ...    | ...   | ... |
```

## Use Cases

- **LLM Analysis**: Feed chunks to Claude, GPT-4, or other LLMs without token overload
- **Data Exploration**: Quickly summarize large datasets
- **Report Generation**: Create structured data reports from spreadsheets
- **Data Processing**: Analyze data patterns before detailed processing

## Token Usage Comparison

For a 1000-row spreadsheet with 10 columns:

| Mode | Approach | Est. Tokens |
|------|----------|-------------|
| Full Data | Single CSV | ~50,000+ |
| Full Data | Chunked (100/chunk) | ~30,000 (spread across 10 prompts) |
| Summary | Summary chunks | ~5,000 |

## Performance Tips

1. **For very large files (5000+ rows)**: Use `--summary-only` mode
2. **For analysis**: Use smaller chunk sizes (25-50 rows) for more granular insights
3. **For token optimization**: Balance chunk size with number of requests - larger chunks = fewer API calls but more tokens per call

## Examples

### Example 1: Analyze a sales dataset

```bash
python excel_chunker.py sales_data.xlsx --chunk-size 100 --output sales_summary.md
```

Then feed `sales_summary.md` to your LLM with a prompt like:
```
"Analyze these sales chunks and identify trends by region and product."
```

### Example 2: Extreme token optimization

```bash
python excel_chunker.py customer_data.xlsx --summary-only
```

Get just the statistics - useful for asking aggregate questions.

### Example 3: Detailed chunk-by-chunk analysis

```bash
python excel_chunker.py inventory.xlsx --chunk-size 25
```

Then process each chunk separately to Claude for detailed analysis.

## Dependencies

- **pandas**: Data manipulation and Excel reading
- **openpyxl**: Excel file support

## Error Handling

The script includes error handling for:
- Missing files
- Corrupted Excel files
- Empty sheets
- Encoding issues

## License

Free to use and modify.
