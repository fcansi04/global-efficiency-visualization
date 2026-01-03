"""
Script 04: Data Preprocessing
Performs three key preprocessing steps:
1. Filtering - Remove noise (small island countries, incomplete data)
2. Linear Interpolation - Fill missing years mathematically
3. Normalization - Scale different units to comparable range [0-1]
"""

import pandas as pd
import numpy as np
from pathlib import Path

# Define paths
BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

# Input/Output files
INPUT_FILE = PROCESSED_DATA_DIR / "merged_energy_gdp_data.csv"
OUTPUT_FILE = PROCESSED_DATA_DIR / "processed_energy_gdp_data.csv"

def main():
    # Read merged data
    df = pd.read_csv(INPUT_FILE)
    
    print("=" * 60)
    print("PREPROCESSING PIPELINE")
    print("=" * 60)
    print(f"\nOriginal data: {len(df)} rows, {df['Entity'].nunique()} countries")
    
    # =========================================================================
    # STEP 1: FILTERING
    # =========================================================================
    
    # Small island nations and territories to exclude (noise)
    noise_entities = [
        'Aruba', 'Bermuda', 'Cayman Islands', 'Curacao', 'Greenland',
        'Guam', 'Hong Kong', 'Macao', 'Puerto Rico', 'Virgin Islands (U.S.)',
        'American Samoa', 'Faroe Islands', 'Gibraltar', 'Guadeloupe',
        'Martinique', 'New Caledonia', 'French Polynesia', 'Reunion',
        'Saint Martin (French part)', 'Sint Maarten (Dutch part)',
        'Turks and Caicos Islands', 'British Virgin Islands',
        'Bonaire Sint Eustatius and Saba', 'Saint Barthelemy',
        'Wallis and Futuna', 'Saint Pierre and Miquelon',
        'Montserrat', 'Anguilla', 'Falkland Islands', 'Nauru',
        'Palau', 'Tuvalu', 'Cook Islands', 'Niue', 'Tokelau',
        'Northern Mariana Islands', 'Kosovo'
    ]
    
    # Aggregate regions (not actual countries)
    aggregate_entities = [
        'World', 'Africa', 'Asia', 'Europe', 'North America', 'South America',
        'Oceania', 'European Union', 'European Union (27)', 'High-income countries',
        'Low-income countries', 'Middle-income countries', 'Upper-middle-income countries',
        'Lower-middle-income countries', 'OECD', 'Non-OECD', 'G20', 'G7',
        'BRICS', 'OPEC', 'Africa (EI)', 'Asia Pacific (EI)', 'CIS (EI)',
        'Europe (EI)', 'Middle East (EI)', 'North America (EI)', 
        'South and Central America (EI)', 'Eastern Africa (EI)',
        'Middle Africa (EI)', 'Western Africa (EI)', 'Northern Africa (EI)',
        'Southern Africa (EI)', 'USSR'
    ]
    
    all_excluded = noise_entities + aggregate_entities
    df_filtered = df[~df['Entity'].isin(all_excluded)]
    
    # Remove countries with less than 10 years of data
    country_year_counts = df_filtered.groupby('Entity')['Year'].count()
    valid_countries = country_year_counts[country_year_counts >= 10].index
    df_filtered = df_filtered[df_filtered['Entity'].isin(valid_countries)]
    
    print(f"\n[STEP 1] FILTERING")
    print(f"  - Removed noise entities (islands, territories, aggregates)")
    print(f"  - Removed countries with < 10 years of data")
    print(f"  - Remaining: {len(df_filtered)} rows, {df_filtered['Entity'].nunique()} countries")
    
    # =========================================================================
    # STEP 2: LINEAR INTERPOLATION
    # =========================================================================
    
    all_years = list(range(df_filtered['Year'].min(), df_filtered['Year'].max() + 1))
    
    # Interpolate each country separately
    interpolated_dfs = []
    
    for entity, group in df_filtered.groupby('Entity'):
        group = group.set_index('Year')
        group = group.reindex(all_years)
        
        # Interpolate numeric columns
        numeric_cols = ['Energy_Per_Capita_kWh', 'GDP_Per_Capita', 'GDP_per_Energy_Ratio']
        for col in numeric_cols:
            group[col] = group[col].interpolate(method='linear')
        
        # Fill entity and code
        group['Entity'] = entity
        group['Code'] = group['Code'].ffill().bfill()
        
        group = group.reset_index()
        group = group.rename(columns={'index': 'Year'})
        interpolated_dfs.append(group)
    
    df_interpolated = pd.concat(interpolated_dfs, ignore_index=True)
    df_interpolated = df_interpolated.dropna()
    
    print(f"\n[STEP 2] LINEAR INTERPOLATION")
    print(f"  - Filled missing years using linear interpolation")
    print(f"  - Year range: {df_interpolated['Year'].min()} - {df_interpolated['Year'].max()}")
    print(f"  - Data points: {len(df_interpolated)} rows")
    
    # =========================================================================
    # STEP 3: NORMALIZATION
    # =========================================================================
    
    # Remove any inf values before normalization
    df_interpolated = df_interpolated.replace([float('inf'), float('-inf')], float('nan'))
    df_interpolated = df_interpolated.dropna()
    
    # Min-Max normalization to [0-1] range
    df_interpolated['Energy_Normalized'] = (
        (df_interpolated['Energy_Per_Capita_kWh'] - df_interpolated['Energy_Per_Capita_kWh'].min()) /
        (df_interpolated['Energy_Per_Capita_kWh'].max() - df_interpolated['Energy_Per_Capita_kWh'].min())
    ).round(4)
    
    df_interpolated['GDP_Normalized'] = (
        (df_interpolated['GDP_Per_Capita'] - df_interpolated['GDP_Per_Capita'].min()) /
        (df_interpolated['GDP_Per_Capita'].max() - df_interpolated['GDP_Per_Capita'].min())
    ).round(4)
    
    # Use percentile-based normalization for Efficiency to handle outliers
    # This gives a better distribution across 0-1 range
    df_interpolated['Efficiency_Score'] = df_interpolated['GDP_per_Energy_Ratio'].rank(pct=True).round(4)
    
    print(f"\n[STEP 3] NORMALIZATION")
    print(f"  - Added Energy_Normalized [0-1]")
    print(f"  - Added GDP_Normalized [0-1]")
    print(f"  - Added Efficiency_Score [0-1]")
    
    # =========================================================================
    # SAVE PROCESSED DATA
    # =========================================================================
    
    # Round numeric columns
    df_interpolated['Energy_Per_Capita_kWh'] = df_interpolated['Energy_Per_Capita_kWh'].round(2)
    df_interpolated['GDP_Per_Capita'] = df_interpolated['GDP_Per_Capita'].round(2)
    df_interpolated['GDP_per_Energy_Ratio'] = df_interpolated['GDP_per_Energy_Ratio'].round(4)
    
    # Convert Year to integer
    df_interpolated['Year'] = df_interpolated['Year'].astype(int)
    
    # Sort and save
    df_interpolated = df_interpolated.sort_values(['Entity', 'Year'])
    df_interpolated.to_csv(OUTPUT_FILE, index=False)
    
    print(f"\n" + "=" * 60)
    print("PREPROCESSING COMPLETE!")
    print("=" * 60)
    print(f"\nOutput: {OUTPUT_FILE}")
    print(f"Final: {len(df_interpolated)} rows, {df_interpolated['Entity'].nunique()} countries")

if __name__ == "__main__":
    main()

