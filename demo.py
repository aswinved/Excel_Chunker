#!/usr/bin/env python3
"""
Demo script: Generate sample Excel file and process it with the chunker.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from excel_chunker import ExcelChunker


def create_sample_excel():
    """Generate a sample Excel file with realistic data."""
    print("Generating sample Excel file...")

    # Create sample data
    np.random.seed(42)
    n_rows = 250  # Smaller sample for demo

    dates = [datetime(2024, 1, 1) + timedelta(days=x) for x in range(n_rows)]
    products = np.random.choice(['Product A', 'Product B', 'Product C', 'Product D'], n_rows)
    regions = np.random.choice(['North', 'South', 'East', 'West'], n_rows)
    sales = np.random.randint(1000, 10000, n_rows)
    quantity = np.random.randint(1, 100, n_rows)
    cost = (sales * np.random.uniform(0.5, 0.8, n_rows)).astype(int)
    profit = sales - cost
    manager = np.random.choice(['Alice', 'Bob', 'Charlie', 'Diana'], n_rows)

    # Create DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Product': products,
        'Region': regions,
        'Sales': sales,
        'Quantity': quantity,
        'Cost': cost,
        'Profit': profit,
        'Manager': manager
    })

    # Add some missing values
    df.loc[np.random.choice(df.index, 10), 'Manager'] = None

    # Save to Excel
    output_file = 'sample_data.xlsx'
    df.to_excel(output_file, index=False)
    print(f"✓ Sample file created: {output_file}")

    return output_file


def demo():
    """Run demo of the Excel chunker."""
    print("\n" + "="*60)
    print("EXCEL CHUNKER DEMO")
    print("="*60 + "\n")

    # Create sample data
    sample_file = create_sample_excel()

    # Demo 1: Full data chunks
    print("\n--- DEMO 1: Full Data Chunks ---")
    chunker = ExcelChunker(sample_file, chunk_size=50, summary_only=False)
    chunker.process("demo_full_chunks.md")

    # Demo 2: Summary-only mode
    print("\n--- DEMO 2: Summary-Only Mode (Low Token Usage) ---")
    chunker = ExcelChunker(sample_file, chunk_size=50, summary_only=True)
    chunker.process("demo_summary_chunks.md")

    # Demo 3: Smaller chunks for detailed analysis
    print("\n--- DEMO 3: Smaller Chunks (25 rows) ---")
    chunker = ExcelChunker(sample_file, chunk_size=25, summary_only=False)
    chunker.process("demo_detailed_chunks.md")

    print("\n" + "="*60)
    print("DEMO COMPLETE!")
    print("="*60)
    print("\nGenerated files:")
    print("  - demo_full_chunks.md (Full data, 50 rows per chunk)")
    print("  - demo_summary_chunks.md (Summaries only, for low token usage)")
    print("  - demo_detailed_chunks.md (Full data, 25 rows per chunk)")
    print("\nOpen these files to see different chunking strategies!")


if __name__ == "__main__":
    demo()
