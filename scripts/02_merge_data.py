"""
Script 02: Merge Data
Merges energy consumption and GDP data into a single dataset.
"""

import pandas as pd
from pathlib import Path

# Define paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

# Input files
ENERGY_FILE = RAW_DATA_DIR / "energy-use-per-person.csv"
GDP_FILE = RAW_DATA_DIR / "gdp-per-capita-maddison-project-database.csv"

# Output file
OUTPUT_FILE = PROCESSED_DATA_DIR / "merged_energy_gdp_data.csv"

def main():
    # Read data files
    energy_df = pd.read_csv(ENERGY_FILE)
    gdp_df = pd.read_csv(GDP_FILE)
    
    print(f"Energy data rows: {len(energy_df)}")
    print(f"GDP data rows: {len(gdp_df)}")
    
    # Remove unnecessary annotation column from GDP data
    if '900793-annotations' in gdp_df.columns:
        gdp_df = gdp_df.drop(columns=['900793-annotations'])
    
    # Merge datasets on Entity, Code, and Year
    merged_df = pd.merge(
        energy_df, 
        gdp_df, 
        on=['Entity', 'Code', 'Year'], 
        how='inner'
    )
    
    # Rename columns for readability
    merged_df = merged_df.rename(columns={
        'Primary energy consumption per capita (kWh/person)': 'Energy_Per_Capita_kWh',
        'GDP per capita': 'GDP_Per_Capita'
    })
    
    # Sort by Entity and Year
    merged_df = merged_df.sort_values(['Entity', 'Year'])
    
    print(f"\nMerged data rows: {len(merged_df)}")
    print(f"Country count: {merged_df['Entity'].nunique()}")
    print(f"Year range: {merged_df['Year'].min()} - {merged_df['Year'].max()}")
    
    # Save to output file
    merged_df.to_csv(OUTPUT_FILE, index=False)
    
    print(f"\n[OK] Data merged successfully!")
    print(f"Output: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()

