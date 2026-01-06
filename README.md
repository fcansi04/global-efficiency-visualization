# 🌍 Global Energy Efficiency Dashboard

This study interactively visualizes the process of 'decoupling' between economic growth and resource consumption by analyzing GDP per Capita and Primary Energy Consumption data across 165 countries from 1980 to 2022.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Data Processing Pipeline](#data-processing-pipeline)
- [Visualization Panels](#visualization-panels)
- [Data Sources](#data-sources)
- [License](#license)

## Overview

This project visualizes the **energy efficiency** of countries worldwide by calculating how much GDP is generated per unit of energy consumed. The dashboard provides three complementary views:

- **Spatial Analysis**: World map showing efficiency scores by country
- **Temporal Analysis**: Animated bubble chart showing evolution over time
- **Comparative Analysis**: Side-by-side country comparison

### What is Energy Efficiency Score?

```
Efficiency = GDP per Capita ($) / Energy Use per Capita (kWh)
```

A **higher score** means the country generates more economic output per unit of energy consumed, indicating better energy efficiency.

## Features

✅ Interactive choropleth world map with year slider  
✅ Animated scatter plot (1965-2022 time evolution)  
✅ Country comparison tool with dropdown selectors  
✅ Hover tooltips with detailed statistics  
✅ Responsive design  
✅ Data preprocessing pipeline (filtering, interpolation, normalization)

## Installation

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/yourusername/energy-efficiency-dashboard.git
   cd energy-efficiency-dashboard
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**

   ```bash
   python run.py
   ```

4. **Open your browser**
   ```
   http://127.0.0.1:8050
   ```

## Usage

### Full Pipeline (Process Data + Launch Dashboard)

```bash
python run.py
```

### Data Processing Only

```bash
python run.py --process
```

### Dashboard Only (if data already processed)

```bash
python run.py --dashboard
```

## Data Processing Pipeline

The raw data goes through a **4-step preprocessing pipeline**:

### Step 1: Data Cleaning

- Remove 2023 entries (GDP data only available until 2022)
- Ensure consistent year range across datasets

### Step 2: Data Merging

- Inner join on `Entity`, `Code`, `Year`
- Combine energy consumption and GDP data

### Step 3: Efficiency Ratio Calculation

```python
GDP_per_Energy_Ratio = GDP_Per_Capita / Energy_Per_Capita_kWh
```

- Filter out entries where energy < 1 kWh (avoid division errors)

### Step 4: Advanced Preprocessing

| Technique                    | Purpose                                                   |
| ---------------------------- | --------------------------------------------------------- |
| **Filtering**                | Remove small island nations and aggregate regions (noise) |
| **Linear Interpolation**     | Fill missing years for smooth animations                  |
| **Percentile Normalization** | Scale efficiency to 0-1 range                             |

#### Why Percentile Normalization?

Traditional Min-Max normalization was skewed by outliers. Percentile-based ranking provides a more meaningful distribution:

```python
Efficiency_Score = GDP_per_Energy_Ratio.rank(pct=True)
```

- Score of **0.75** = Country is more efficient than 75% of all data points

## Visualization Panels

### 1. 📍 World Map (Choropleth)

- **Type**: Spatial visualization
- **Color Scale**: Red (low efficiency) → Yellow → Green (high efficiency)
- **Interaction**: Year slider, hover tooltips

### 2. 🎬 Animated Bubble Chart

- **Type**: Temporal visualization
- **X-Axis**: GDP per Capita (log scale)
- **Y-Axis**: Energy Use per Capita (log scale)
- **Animation**: Play/pause through years 1965-2022
- **Bubble Size**: GDP per Capita
- **Color**: Efficiency Score

### 3. 📊 Country Comparison

- **Type**: Qualitative comparison
- **Chart**: Dual line chart
- **Interaction**: Two dropdown selectors for country selection

## Data Sources

| Dataset               | Source                                                                                   | Description                                 |
| --------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------- |
| Energy Use per Capita | [Our World in Data](https://ourworldindata.org/energy-production-consumption/)           | Primary energy consumption per person (kWh) |
| GDP per Capita        | [Maddison Project Database](https://ourworldindata.org/grapher/gdp-per-capita-worldbank) | GDP per capita in international dollars     |

## Tech Stack

- **Python 3.10+** - Core programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computations
- **Plotly** - Interactive visualizations
- **Dash** - Web application framework

## Key Insights

📈 **Developed countries** generally show higher efficiency (more GDP per energy unit)

🛢️ **Oil-rich nations** tend to have lower efficiency scores (high energy consumption, relatively lower GDP/energy ratio)

📊 **Global trend**: Overall efficiency has improved over time due to technological advancement

🌏 **Regional patterns**: Europe and East Asia show consistently high efficiency scores

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---
