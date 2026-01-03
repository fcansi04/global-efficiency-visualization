"""
Script 01: Remove 2023 Data
Removes 2023 year entries from energy consumption data since GDP data only goes up to 2022.
"""

import pandas as pd
from pathlib import Path

# Define paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"

# Input file
INPUT_FILE = RAW_DATA_DIR / "energy-use-per-person.csv"

def main():
    # Read energy consumption data
    df = pd.read_csv(INPUT_FILE)
    
    # Original row count
    print(f"Original row count: {len(df)}")
    
    # Filter out 2023 data
    df_filtered = df[df['Year'] != 2023]
    
    # New row count
    print(f"After removing 2023: {len(df_filtered)}")
    print(f"Rows removed: {len(df) - len(df_filtered)}")
    
    # Save to same file
    df_filtered.to_csv(INPUT_FILE, index=False)
    
    print("\n[OK] 2023 data removed successfully!")

if __name__ == "__main__":
    main()

