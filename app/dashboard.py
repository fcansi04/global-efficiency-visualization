"""
Energy Efficiency Dashboard
Three-Panel Interactive Visualization:
1. World Map (Choropleth) - Spatial view of energy efficiency
2. Animated Bubble Chart - Time-varying GDP vs Energy consumption
3. Country Comparison - Line chart comparing two selected countries
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, html, dcc, callback, Output, Input
from pathlib import Path

# =============================================================================
# DATA LOADING
# =============================================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "processed" / "processed_energy_gdp_data.csv"

df = pd.read_csv(DATA_FILE)
all_countries = sorted(df['Entity'].unique().tolist())
min_year = df['Year'].min()
max_year = df['Year'].max()

# =============================================================================
# DASH APP
# =============================================================================

app = Dash(__name__)
app.title = "Global Energy Efficiency Dashboard"

# =============================================================================
# LAYOUT
# =============================================================================

app.layout = html.Div([
    # Header
    html.Div([
        html.H1("🌍 Global Energy Efficiency Dashboard", 
                style={'textAlign': 'center', 'color': '#2c3e50', 'marginBottom': '5px'}),
        html.P("Analyzing GDP per Capita vs Energy Use per Capita (1965-2022)",
               style={'textAlign': 'center', 'color': '#7f8c8d', 'fontSize': '16px'})
    ], style={'padding': '20px', 'backgroundColor': '#ecf0f1'}),
    
    # Main container
    html.Div([
        # Row 1: Map and Bubble Chart
        html.Div([
            # Panel 1: World Map
            html.Div([
                html.H3("📍 Energy Efficiency by Country", 
                        style={'textAlign': 'center', 'color': '#34495e'}),
                html.P("Higher score = More GDP generated per unit of energy",
                       style={'textAlign': 'center', 'color': '#95a5a6', 'fontSize': '12px'}),
                html.Label("Select Year:", style={'fontWeight': 'bold', 'marginLeft': '10px'}),
                dcc.Slider(
                    id='map-year-slider',
                    min=min_year,
                    max=max_year,
                    value=2020,
                    marks={year: str(year) for year in range(min_year, max_year + 1, 5)},
                    step=1,
                    tooltip={"placement": "bottom", "always_visible": True}
                ),
                dcc.Graph(id='world-map', style={'height': '450px'})
            ], style={'width': '50%', 'display': 'inline-block', 'padding': '10px', 
                      'backgroundColor': '#fff', 'borderRadius': '10px', 
                      'boxShadow': '0 2px 10px rgba(0,0,0,0.1)', 'marginRight': '1%'}),
            
            # Panel 2: Animated Bubble Chart
            html.Div([
                html.H3("🎬 GDP per Capita vs Energy Use per Capita", 
                        style={'textAlign': 'center', 'color': '#34495e'}),
                html.P("Watch countries evolve from 1965 to 2022",
                       style={'textAlign': 'center', 'color': '#95a5a6', 'fontSize': '12px'}),
                dcc.Graph(id='bubble-chart', style={'height': '500px'})
            ], style={'width': '48%', 'display': 'inline-block', 'padding': '10px',
                      'backgroundColor': '#fff', 'borderRadius': '10px',
                      'boxShadow': '0 2px 10px rgba(0,0,0,0.1)'})
        ], style={'display': 'flex', 'justifyContent': 'space-between', 'marginBottom': '20px'}),
        
        # Row 2: Country Comparison
        html.Div([
            html.H3("📊 Country Comparison", 
                    style={'textAlign': 'center', 'color': '#34495e'}),
            html.P("Compare energy efficiency trends between two countries",
                   style={'textAlign': 'center', 'color': '#95a5a6', 'fontSize': '12px'}),
            
            # Country selectors
            html.Div([
                html.Div([
                    html.Label("Country 1:", style={'fontWeight': 'bold', 'color': '#e74c3c'}),
                    dcc.Dropdown(
                        id='country1-dropdown',
                        options=[{'label': c, 'value': c} for c in all_countries],
                        value='Turkey',
                        clearable=False,
                        style={'width': '250px'}
                    )
                ], style={'display': 'inline-block', 'marginRight': '50px'}),
                
                html.Div([
                    html.Label("Country 2:", style={'fontWeight': 'bold', 'color': '#3498db'}),
                    dcc.Dropdown(
                        id='country2-dropdown',
                        options=[{'label': c, 'value': c} for c in all_countries],
                        value='Germany',
                        clearable=False,
                        style={'width': '250px'}
                    )
                ], style={'display': 'inline-block'})
            ], style={'textAlign': 'center', 'marginBottom': '20px'}),
            
            dcc.Graph(id='comparison-chart', style={'height': '400px'})
        ], style={'padding': '20px', 'backgroundColor': '#fff', 'borderRadius': '10px',
                  'boxShadow': '0 2px 10px rgba(0,0,0,0.1)'})
        
    ], style={'padding': '20px', 'backgroundColor': '#f5f6fa'}),
    
    # Footer
    html.Div([
        html.P("Data Source: Our World in Data | Maddison Project Database",
               style={'textAlign': 'center', 'color': '#bdc3c7', 'fontSize': '12px'})
    ], style={'padding': '10px', 'backgroundColor': '#2c3e50'})
    
], style={'fontFamily': 'Segoe UI, Arial, sans-serif', 'backgroundColor': '#f5f6fa'})

# =============================================================================
# CALLBACKS
# =============================================================================

@callback(
    Output('world-map', 'figure'),
    Input('map-year-slider', 'value')
)
def update_map(selected_year):
    """Update choropleth map based on selected year"""
    df_year = df[df['Year'] == selected_year]
    
    fig = px.choropleth(
        df_year,
        locations='Code',
        color='Efficiency_Score',
        hover_name='Entity',
        hover_data={
            'Code': False,
            'GDP_Per_Capita': ':,.0f',
            'Energy_Per_Capita_kWh': ':,.0f',
            'GDP_per_Energy_Ratio': ':.2f',
            'Efficiency_Score': ':.2f'
        },
        color_continuous_scale='RdYlGn',
        range_color=[0, 1],
        labels={
            'Efficiency_Score': 'Efficiency Score',
            'GDP_Per_Capita': 'GDP per Capita ($)',
            'Energy_Per_Capita_kWh': 'Energy Use per Capita (kWh)',
            'GDP_per_Energy_Ratio': 'GDP / Energy Use Ratio'
        }
    )
    
    fig.update_layout(
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_type='natural earth',
            bgcolor='rgba(0,0,0,0)'
        ),
        margin=dict(l=0, r=0, t=30, b=0),
        paper_bgcolor='rgba(0,0,0,0)',
        coloraxis_colorbar=dict(
            title="Efficiency<br>Score",
            tickvals=[0, 0.25, 0.5, 0.75, 1],
            ticktext=['Low', '', 'Medium', '', 'High']
        )
    )
    
    return fig


@callback(
    Output('bubble-chart', 'figure'),
    Input('map-year-slider', 'value')
)
def update_bubble_chart(_):
    """Create animated bubble chart showing GDP vs Energy over time"""
    
    # Select top countries by GDP for cleaner visualization
    top_countries = df.groupby('Entity')['GDP_Per_Capita'].max().nlargest(50).index.tolist()
    
    # Add notable countries if not already included
    notable = ['Turkey', 'China', 'India', 'Brazil', 'South Africa', 'Indonesia', 'Mexico']
    for country in notable:
        if country not in top_countries and country in df['Entity'].values:
            top_countries.append(country)
    
    df_subset = df[df['Entity'].isin(top_countries)]
    
    fig = px.scatter(
        df_subset,
        x='GDP_Per_Capita',
        y='Energy_Per_Capita_kWh',
        animation_frame='Year',
        animation_group='Entity',
        size='GDP_Per_Capita',
        size_max=50,
        color='Efficiency_Score',
        color_continuous_scale='Viridis',
        hover_name='Entity',
        hover_data={
            'GDP_Per_Capita': ':,.0f',
            'Energy_Per_Capita_kWh': ':,.0f',
            'Year': True,
            'Efficiency_Score': ':.2f'
        },
        labels={
            'GDP_Per_Capita': 'GDP per Capita ($)',
            'Energy_Per_Capita_kWh': 'Energy Use per Capita (kWh)',
            'Efficiency_Score': 'Efficiency Score'
        },
        log_x=True,
        log_y=True
    )
    
    fig.update_layout(
        xaxis_title="GDP per Capita ($) - Log Scale",
        yaxis_title="Energy Use per Capita (kWh) - Log Scale",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(245,246,250,1)',
        margin=dict(l=60, r=20, t=40, b=60),
        coloraxis_colorbar=dict(title="Efficiency<br>Score")
    )
    
    # Slow down animation
    fig.layout.updatemenus[0].buttons[0].args[1]['frame']['duration'] = 500
    fig.layout.updatemenus[0].buttons[0].args[1]['transition']['duration'] = 300
    
    return fig


@callback(
    Output('comparison-chart', 'figure'),
    [Input('country1-dropdown', 'value'),
     Input('country2-dropdown', 'value')]
)
def update_comparison(country1, country2):
    """Create comparison line chart for two selected countries"""
    
    df_c1 = df[df['Entity'] == country1]
    df_c2 = df[df['Entity'] == country2]
    
    fig = go.Figure()
    
    # Country 1
    fig.add_trace(go.Scatter(
        x=df_c1['Year'],
        y=df_c1['Efficiency_Score'],
        name=f'{country1}',
        line=dict(color='#e74c3c', width=3),
        mode='lines+markers',
        marker=dict(size=6),
        hovertemplate=f'<b>{country1}</b><br>Year: %{{x}}<br>Efficiency Score: %{{y:.2f}}<extra></extra>'
    ))
    
    # Country 2
    fig.add_trace(go.Scatter(
        x=df_c2['Year'],
        y=df_c2['Efficiency_Score'],
        name=f'{country2}',
        line=dict(color='#3498db', width=3),
        mode='lines+markers',
        marker=dict(size=6),
        hovertemplate=f'<b>{country2}</b><br>Year: %{{x}}<br>Efficiency Score: %{{y:.2f}}<extra></extra>'
    ))
    
    fig.update_layout(
        title=dict(
            text=f'Energy Efficiency Trend: {country1} vs {country2}',
            x=0.5,
            font=dict(size=16)
        ),
        xaxis_title='Year',
        yaxis_title='Efficiency Score (0-1)',
        hovermode='x unified',
        legend=dict(
            orientation='h',
            yanchor='bottom',
            y=1.02,
            xanchor='center',
            x=0.5
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(245,246,250,1)',
        margin=dict(l=60, r=20, t=80, b=60)
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='rgba(0,0,0,0.1)')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(0,0,0,0.1)')
    
    return fig


# =============================================================================
# RUN SERVER
# =============================================================================

def run():
    """Start the dashboard server"""
    print("\n" + "=" * 60)
    print("Starting Energy Efficiency Dashboard")
    print("=" * 60)
    print(f"\nLoaded {len(df)} data points from {df['Entity'].nunique()} countries")
    print(f"Year range: {min_year} - {max_year}")
    print(f"\nOpen your browser at: http://127.0.0.1:8050")
    print("\nPress Ctrl+C to stop the server\n")
    
    app.run(debug=True)


if __name__ == '__main__':
    run()

