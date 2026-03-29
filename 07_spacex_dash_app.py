# SpaceX Dash Application
import pandas as pd
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

# Read data
spacex_df = pd.read_csv('dataset_part_2.csv')
max_payload = spacex_df['PayloadMass'].max()
min_payload = spacex_df['PayloadMass'].min()

# Create Dash app
app = dash.Dash(__name__)

# Dropdown options
site_options = [{'label': 'All Sites', 'value': 'ALL'}]
for site in spacex_df['LaunchSite'].unique():
    site_options.append({'label': site, 'value': site})

# Layout
app.layout = html.Div([
    html.H1('SpaceX Launch Records Dashboard',
            style={'textAlign': 'center', 'color': '#503D36', 'fontSize': 40}),
    
    # Dropdown for launch site
    dcc.Dropdown(
        id='site-dropdown',
        options=site_options,
        value='ALL',
        placeholder='Select a Launch Site',
        searchable=True
    ),
    html.Br(),
    
    # Pie chart
    html.Div(dcc.Graph(id='success-pie-chart')),
    html.Br(),
    
    html.P("Payload range (Kg):"),
    # Payload range slider
    dcc.RangeSlider(
        id='payload-slider',
        min=0, max=10000, step=1000,
        marks={i: str(i) for i in range(0, 10001, 2500)},
        value=[min_payload, max_payload]
    ),
    
    # Scatter chart
    html.Div(dcc.Graph(id='success-payload-scatter-chart')),
])

# Callback for pie chart
@app.callback(
    Output('success-pie-chart', 'figure'),
    Input('site-dropdown', 'value')
)
def get_pie_chart(entered_site):
    if entered_site == 'ALL':
        fig = px.pie(spacex_df, values='Class', names='LaunchSite',
                     title='Total Success Launches by Site')
    else:
        filtered_df = spacex_df[spacex_df['LaunchSite'] == entered_site]
        fig = px.pie(filtered_df, names='Class',
                     title=f'Total Success Launches for site {entered_site}')
    return fig

# Callback for scatter chart
@app.callback(
    Output('success-payload-scatter-chart', 'figure'),
    [Input('site-dropdown', 'value'),
     Input('payload-slider', 'value')]
)
def get_scatter_chart(entered_site, payload):
    low, high = payload
    filtered_df = spacex_df[(spacex_df['PayloadMass'] >= low) & (spacex_df['PayloadMass'] <= high)]
    
    if entered_site == 'ALL':
        fig = px.scatter(filtered_df, x='PayloadMass', y='Class',
                        color='BoosterVersion',
                        title='Correlation between Payload and Success for all Sites')
    else:
        filtered_df = filtered_df[filtered_df['LaunchSite'] == entered_site]
        fig = px.scatter(filtered_df, x='PayloadMass', y='Class',
                        color='BoosterVersion',
                        title=f'Correlation between Payload and Success for {entered_site}')
    return fig

if __name__ == '__main__':
    app.run_server(debug=True)
