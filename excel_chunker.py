#!/usr/bin/env python3
"""
Excel Data Chunker for LLM Ingestion
Analyzes and chunks large Excel files into concise markdown chunks
optimized for LLM token efficiency.
"""

import pandas as pd
import argparse
import sys
from pathlib import Path
from typing import List, Tuple
import json


class ExcelChunker:
    """Intelligently chunk Excel data for LLM ingestion."""

    def __init__(self, excel_file: str, chunk_size: int = 50, summary_only: bool = False):
        """
        Initialize the chunker.

        Args:
            excel_file: Path to the Excel file
            chunk_size: Number of rows per chunk
            summary_only: If True, create summaries instead of full data chunks
        """
        self.excel_file = Path(excel_file)
        self.chunk_size = chunk_size
        self.summary_only = summary_only
        self.df = None
        self.sheets = []
        self.metadata = {}

    def load_excel(self) -> bool:
        """Load and validate Excel file."""
        try:
            if not self.excel_file.exists():
                print(f"Error: File {self.excel_file} not found")
                return False

            excel_file = pd.ExcelFile(self.excel_file)
            self.sheets = excel_file.sheet_names

            # Load first sheet by default, or you can specify
            self.df = pd.read_excel(self.excel_file, sheet_name=0)

            print(f"✓ Loaded Excel file: {self.excel_file.name}")
            print(f"  Sheets: {', '.join(self.sheets)}")
            print(f"  Rows: {len(self.df)}, Columns: {len(self.df.columns)}")

            return True
        except Exception as e:
            print(f"Error loading Excel file: {e}")
            return False

    def get_data_summary(self) -> str:
        """Generate a summary of the dataset."""
        summary = []
        summary.append("## Dataset Summary\n")
        summary.append(f"- **Total Rows**: {len(self.df)}")
        summary.append(f"- **Total Columns**: {len(self.df.columns)}")
        summary.append(f"- **Column Names**: {', '.join(self.df.columns)}\n")

        # Data types
        summary.append("### Data Types\n")
        for col, dtype in self.df.dtypes.items():
            summary.append(f"- {col}: {dtype}")
        summary.append("")

        # Basic statistics for numeric columns
        numeric_cols = self.df.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            summary.append("### Numeric Columns Statistics\n")
            stats = self.df[numeric_cols].describe()
            summary.append(stats.to_markdown())
            summary.append("")

        # Missing data overview
        missing = self.df.isnull().sum()
        if missing.sum() > 0:
            summary.append("### Missing Data\n")
            for col, count in missing[missing > 0].items():
                percentage = (count / len(self.df)) * 100
                summary.append(f"- {col}: {count} rows ({percentage:.1f}%)")
            summary.append("")

        return "\n".join(summary)

    def create_chunk_summary(self, chunk_df: pd.DataFrame, chunk_num: int) -> str:
        """Create a concise summary of a data chunk."""
        summary = []
        summary.append(f"### Chunk {chunk_num} Summary\n")
        summary.append(f"**Rows**: {len(chunk_df)} | **Range**: {chunk_df.index[0]} - {chunk_df.index[-1]}\n")

        # Column-wise summaries
        for col in chunk_df.columns:
            col_data = chunk_df[col]

            # For numeric columns, show min/max/avg
            if pd.api.types.is_numeric_dtype(col_data):
                non_null = col_data.dropna()
                if len(non_null) > 0:
                    summary.append(f"- **{col}**: min={non_null.min()}, max={non_null.max()}, avg={non_null.mean():.2f}")
            # For object columns, show sample values and unique count
            else:
                unique_count = col_data.nunique()
                sample_values = col_data.dropna().unique()[:3]
                sample_str = ", ".join([str(v)[:30] for v in sample_values])
                summary.append(f"- **{col}**: {unique_count} unique values | Samples: {sample_str}")

        summary.append("")
        return "\n".join(summary)

    def create_data_chunk(self, chunk_df: pd.DataFrame, chunk_num: int) -> str:
        """Create a formatted data chunk."""
        chunk = []
        chunk.append(f"### Chunk {chunk_num}\n")
        chunk.append(f"**Rows**: {len(chunk_df)} (Index {chunk_df.index[0]} - {chunk_df.index[-1]})\n")
        chunk.append(chunk_df.to_markdown(index=True))
        chunk.append("")

        return "\n".join(chunk)

    def chunk_data(self) -> List[str]:
        """Split data into chunks."""
        chunks = []
        total_rows = len(self.df)
        num_chunks = (total_rows + self.chunk_size - 1) // self.chunk_size

        print(f"\n✓ Creating {num_chunks} chunks ({self.chunk_size} rows per chunk)...")

        for i in range(num_chunks):
            start_idx = i * self.chunk_size
            end_idx = min((i + 1) * self.chunk_size, total_rows)
            chunk_df = self.df.iloc[start_idx:end_idx]

            if self.summary_only:
                chunk_content = self.create_chunk_summary(chunk_df, i + 1)
            else:
                chunk_content = self.create_data_chunk(chunk_df, i + 1)

            chunks.append(chunk_content)

        return chunks

    def generate_markdown(self, output_file: str = None) -> str:
        """Generate complete markdown output."""
        if self.df is None:
            return None

        if output_file is None:
            output_file = self.excel_file.stem + "_chunks.md"

        md_content = []

        # Header
        md_content.append(f"# Excel Data Chunks\n")
        md_content.append(f"**Source File**: {self.excel_file.name}")
        md_content.append(f"**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}")
        md_content.append(f"**Mode**: {'Summary' if self.summary_only else 'Full Data'}\n")

        # Table of Contents
        num_chunks = (len(self.df) + self.chunk_size - 1) // self.chunk_size
        md_content.append("## Table of Contents\n")
        md_content.append("1. [Dataset Summary](#dataset-summary)")
        for i in range(1, num_chunks + 1):
            md_content.append(f"{i + 1}. [Chunk {i}](#chunk-{i})")
        md_content.append("")

        # Dataset summary
        md_content.append(self.get_data_summary())

        # Chunks
        chunks = self.chunk_data()
        md_content.append("## Data Chunks\n")
        for chunk in chunks:
            md_content.append(chunk)

        full_content = "\n".join(md_content)

        # Write to file
        try:
            output_path = Path(output_file)
            output_path.write_text(full_content, encoding='utf-8')
            print(f"✓ Markdown file created: {output_file}")
            print(f"  File size: {len(full_content) / 1024:.2f} KB")

            # Estimate token reduction
            original_csv = self.df.to_csv().count('\n') * 4  # rough estimate
            new_tokens = len(full_content.split()) * 1.3  # rough word-to-token ratio
            print(f"  Estimated tokens: ~{int(new_tokens)}")

        except Exception as e:
            print(f"Error writing markdown file: {e}")
            return None

        return output_file

    def process(self, output_file: str = None) -> bool:
        """Main processing pipeline."""
        if not self.load_excel():
            return False

        if self.df is None or len(self.df) == 0:
            print("Error: Excel file is empty")
            return False

        result = self.generate_markdown(output_file)
        return result is not None


def main():
    parser = argparse.ArgumentParser(
        description="Chunk large Excel files into concise markdown for LLM ingestion",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python excel_chunker.py data.xlsx
  python excel_chunker.py data.xlsx --chunk-size 100 --output output.md
  python excel_chunker.py data.xlsx --summary-only
        """
    )

    parser.add_argument(
        "excel_file",
        help="Path to the Excel file to chunk"
    )
    parser.add_argument(
        "-c", "--chunk-size",
        type=int,
        default=50,
        help="Number of rows per chunk (default: 50)"
    )
    parser.add_argument(
        "-o", "--output",
        help="Output markdown file path (default: <input_name>_chunks.md)"
    )
    parser.add_argument(
        "-s", "--summary-only",
        action="store_true",
        help="Create summaries instead of full data chunks (reduces token usage)"
    )

    args = parser.parse_args()

    chunker = ExcelChunker(
        args.excel_file,
        chunk_size=args.chunk_size,
        summary_only=args.summary_only
    )

    success = chunker.process(args.output)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
