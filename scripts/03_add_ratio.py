"""
Script 03: Add Efficiency Ratio
Calculates and adds GDP per Energy consumption ratio column.
"""

import pandas as pd
from pathlib import Path

# Define paths
BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

# Input/Output file
DATA_FILE = PROCESSED_DATA_DIR / "merged_energy_gdp_data.csv"

def main():
    # Read merged data
    df = pd.read_csv(DATA_FILE)
    
    print(f"Total rows: {len(df)}")
    
    # Filter out rows where energy consumption is 0 or very small (avoid division by zero)
    df = df[df['Energy_Per_Capita_kWh'] > 1]  # At least 1 kWh per capita
    
    # Calculate GDP per Energy ratio (rounded to 4 decimal places)
    df['GDP_per_Energy_Ratio'] = (df['GDP_Per_Capita'] / df['Energy_Per_Capita_kWh']).round(4)
    
    # Remove any remaining inf or NaN values
    df = df[~df['GDP_per_Energy_Ratio'].isin([float('inf'), float('-inf')])]
    df = df.dropna(subset=['GDP_per_Energy_Ratio'])
    
    # Save updated file
    df.to_csv(DATA_FILE, index=False)
    
    print("\n[OK] GDP/Energy ratio column added!")
    print(f"Updated: {DATA_FILE}")
    
    # Show statistics
    print("\n--- Ratio Statistics ---")
    print(f"Min: {df['GDP_per_Energy_Ratio'].min():.4f}")
    print(f"Max: {df['GDP_per_Energy_Ratio'].max():.4f}")
    print(f"Mean: {df['GDP_per_Energy_Ratio'].mean():.4f}")

if __name__ == "__main__":
    main()

