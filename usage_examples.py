#!/usr/bin/env python3
"""
Usage Examples: Programmatic integration of the Excel Chunker
Shows how to use the chunker in your own Python code.
"""

from excel_chunker import ExcelChunker
from pathlib import Path


def example_1_basic_usage():
    """Example 1: Basic usage - chunk an Excel file with defaults."""
    print("=" * 60)
    print("EXAMPLE 1: Basic Usage")
    print("=" * 60)

    chunker = ExcelChunker("sample_data.xlsx")
    chunker.process("example1_output.md")


def example_2_summary_mode():
    """Example 2: Use summary mode for maximum token efficiency."""
    print("=" * 60)
    print("EXAMPLE 2: Summary Mode (Token Efficient)")
    print("=" * 60)

    chunker = ExcelChunker("sample_data.xlsx", summary_only=True)
    chunker.process("example2_summary.md")


def example_3_custom_chunk_size():
    """Example 3: Custom chunk size for different granularity."""
    print("=" * 60)
    print("EXAMPLE 3: Custom Chunk Size")
    print("=" * 60)

    # Small chunks for detailed analysis
    chunker = ExcelChunker("sample_data.xlsx", chunk_size=25)
    chunker.process("example3_detailed.md")


def example_4_batch_processing():
    """Example 4: Process multiple Excel files in batch."""
    print("=" * 60)
    print("EXAMPLE 4: Batch Processing Multiple Files")
    print("=" * 60)

    excel_files = list(Path(".").glob("*.xlsx"))

    for excel_file in excel_files:
        print(f"\nProcessing: {excel_file}")
        output_name = f"batch_{excel_file.stem}_chunks.md"

        chunker = ExcelChunker(str(excel_file), chunk_size=50)
        chunker.process(output_name)


def example_5_programmatic_access():
    """Example 5: Access the chunker's data programmatically."""
    print("=" * 60)
    print("EXAMPLE 5: Programmatic Data Access")
    print("=" * 60)

    chunker = ExcelChunker("sample_data.xlsx")

    if not chunker.load_excel():
        print("Failed to load Excel file")
        return

    # Access the DataFrame directly
    print(f"Loaded {len(chunker.df)} rows and {len(chunker.df.columns)} columns")
    print(f"Columns: {list(chunker.df.columns)}\n")

    # Get data summary
    summary = chunker.get_data_summary()
    print("Data Summary:")
    print(summary)

    # Generate chunks and access them programmatically
    chunks = chunker.chunk_data()
    print(f"\nGenerated {len(chunks)} chunks")
    print(f"First chunk size: {len(chunks[0])} characters")


def example_6_custom_workflow():
    """Example 6: Custom workflow - chunk, filter, and process."""
    print("=" * 60)
    print("EXAMPLE 6: Custom Workflow with Filtering")
    print("=" * 60)

    chunker = ExcelChunker("sample_data.xlsx", chunk_size=50)

    if not chunker.load_excel():
        return

    # Filter data before chunking (example: get only a specific region)
    # Uncomment if sample data has a 'Region' column
    # chunker.df = chunker.df[chunker.df['Region'] == 'North']

    print(f"Processing {len(chunker.df)} rows")

    # Generate and save
    chunker.generate_markdown("example6_filtered.md")


def example_7_dynamic_chunk_sizing():
    """Example 7: Dynamically choose chunk size based on data size."""
    print("=" * 60)
    print("EXAMPLE 7: Dynamic Chunk Sizing")
    print("=" * 60)

    chunker = ExcelChunker("sample_data.xlsx")

    if not chunker.load_excel():
        return

    # Choose chunk size based on data size
    num_rows = len(chunker.df)
    num_cols = len(chunker.df.columns)

    if num_rows > 5000:
        chunk_size = 200
        summary_only = True
    elif num_rows > 1000:
        chunk_size = 100
        summary_only = False
    else:
        chunk_size = 50
        summary_only = False

    print(f"Data size: {num_rows} rows × {num_cols} columns")
    print(f"Selected chunk size: {chunk_size}")
    print(f"Summary only: {summary_only}")

    # Re-create chunker with selected parameters
    chunker = ExcelChunker("sample_data.xlsx", chunk_size=chunk_size, summary_only=summary_only)
    chunker.process("example7_dynamic.md")


def example_8_integration_with_llm():
    """Example 8: Integration workflow - prepare data for LLM processing."""
    print("=" * 60)
    print("EXAMPLE 8: LLM Integration Workflow")
    print("=" * 60)

    import json

    # Step 1: Generate chunks
    chunker = ExcelChunker("sample_data.xlsx", summary_only=True)
    if not chunker.load_excel():
        return

    # Step 2: Create metadata for LLM context
    metadata = {
        "source_file": "sample_data.xlsx",
        "total_rows": len(chunker.df),
        "total_columns": len(chunker.df.columns),
        "columns": list(chunker.df.columns),
        "data_types": {col: str(dtype) for col, dtype in chunker.df.dtypes.items()},
    }

    # Step 3: Generate chunks
    chunker.generate_markdown("example8_llm_ready.md")

    # Step 4: Save metadata
    with open("example8_metadata.json", "w") as f:
        json.dump(metadata, f, indent=2)

    print(f"Generated chunks and metadata for LLM processing")
    print(f"Files created: example8_llm_ready.md, example8_metadata.json")


if __name__ == "__main__":
    import sys

    examples = {
        "1": ("Basic Usage", example_1_basic_usage),
        "2": ("Summary Mode", example_2_summary_mode),
        "3": ("Custom Chunk Size", example_3_custom_chunk_size),
        "4": ("Batch Processing", example_4_batch_processing),
        "5": ("Programmatic Access", example_5_programmatic_access),
        "6": ("Custom Workflow", example_6_custom_workflow),
        "7": ("Dynamic Chunk Sizing", example_7_dynamic_chunk_sizing),
        "8": ("LLM Integration", example_8_integration_with_llm),
    }

    if len(sys.argv) > 1:
        example_num = sys.argv[1]
        if example_num in examples:
            name, func = examples[example_num]
            print(f"\nRunning: {name}\n")
            func()
        else:
            print(f"Example {example_num} not found")
    else:
        print("\nExcel Chunker - Usage Examples\n")
        print("Run individual examples with:")
        print("  python usage_examples.py <number>\n")
        print("Available examples:")
        for num, (name, _) in examples.items():
            print(f"  {num}: {name}")
        print()
        # Run all examples
        for num in sorted(examples.keys()):
            try:
                name, func = examples[num]
                print(f"\nRunning Example {num}: {name}\n")
                func()
            except Exception as e:
                print(f"Error in example {num}: {e}")
                continue
