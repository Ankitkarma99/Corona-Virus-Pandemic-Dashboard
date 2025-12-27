import numpy as np
import pandas as pd
import plotly.graph_objs as go
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

# ------------------ UI THEME ------------------
bootstrap_theme = [
    {
        'href': "https://cdn.jsdelivr.net/npm/bootstrap@5.0.2/dist/css/bootstrap.min.css",
        'rel': "stylesheet",
        'integrity': "sha384-EVSTQN3/azprG1Anm3QDgpJLIm9Nao0Yz1ztcQTwFspd3yD65VohhpuuCOmLASjC",
        'crossorigin': "anonymous"
    }
]

# ------------------ DATA LOADING ------------------
state_covid_data = pd.read_csv("state_wise_daily data file IHHPET.csv")

record_count = state_covid_data.shape[0]
confirmed_cases = state_covid_data[state_covid_data["Status"] == "Confirmed"].shape[0]
recovered_cases = state_covid_data[state_covid_data["Status"] == "Recovered"].shape[0]
death_cases = state_covid_data[state_covid_data["Status"] == "Deceased"].shape[0]

# ------------------ DROPDOWN OPTIONS ------------------
case_status_options = [
    {'label': 'All', 'value': 'All'},
    {'label': 'Hospitalized', 'value': 'Hospitalized'},
    {'label': 'Recovered', 'value': 'Recovered'},
    {'label': 'Deceased', 'value': 'Deceased'}
]

resource_supply_options = [
    {'label': 'All', 'value': 'All'},
    {'label': 'Mask', 'value': 'Mask'},
    {'label': 'Sanitizer', 'value': 'Sanitizer'},
    {'label': 'Oxygen', 'value': 'Oxygen'}
]

zone_wise_options = [
    {'label': 'All', 'value': 'Status'},
    {'label': 'Red Zone', 'value': 'Red Zone'},
    {'label': 'Blue Zone', 'value': 'Blue Zone'},
    {'label': 'Green Zone', 'value': 'Green Zone'},
    {'label': 'Orange Zone', 'value': 'Orange Zone'}
]

# ------------------ APP INIT ------------------
dashboard_app = dash.Dash(__name__, external_stylesheets=bootstrap_theme)

# ------------------ LAYOUT ------------------
dashboard_app.layout = html.Div([

    html.H1(
        "Corona Virus Pandemic Dashboard",
        style={'color': '#fff', 'text-align': 'center'}
    ),

    # ----------- TOP STATS CARDS -----------
    html.Div([

        html.Div([
            html.Div([
                html.Div([
                    html.H3("Total Records", className="text-light"),
                    html.H4(record_count, className="text-light")
                ], className="card-body")
            ], className="card bg-danger")
        ], className="col-md-3"),

        html.Div([
            html.Div([
                html.Div([
                    html.H3("Confirmed Cases", className="text-light"),
                    html.H4(confirmed_cases, className="text-light")
                ], className="card-body")
            ], className="card bg-info")
        ], className="col-md-3"),

        html.Div([
            html.Div([
                html.Div([
                    html.H3("Recovered Cases", className="text-light"),
                    html.H4(recovered_cases, className="text-light")
                ], className="card-body")
            ], className="card bg-warning")
        ], className="col-md-3"),

        html.Div([
            html.Div([
                html.Div([
                    html.H3("Death Cases", className="text-light"),
                    html.H4(death_cases, className="text-light")
                ], className="card-body")
            ], className="card bg-success")
        ], className="col-md-3")

    ], className="row"),

    # ----------- LINE + PIE CHART ROW -----------
    html.Div([

        html.Div([
            html.Div([
                html.Div([
                    dcc.Dropdown(
                        id='resource-selector',
                        options=resource_supply_options,
                        value='All'
                    ),
                    dcc.Graph(id='resource-line-chart')
                ], className="card-body")
            ], className="card bg-success")
        ], className="col-md-6"),

        html.Div([
            html.Div([
                html.Div([
                    dcc.Dropdown(
                        id='zone-selector',
                        options=zone_wise_options,
                        value='Status'
                    ),
                    dcc.Graph(id='zone-pie-chart')
                ], className="card-body")
            ], className="card bg-info")
        ], className="col-md-6")

    ], className="row"),

    # ----------- BAR CHART ROW -----------
    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    dcc.Dropdown(
                        id='case-selector',
                        options=case_status_options,
                        value='All'
                    ),
                    dcc.Graph(id='state-bar-chart')
                ], className="card-body")
            ], className="card bg-warning")
        ], className="col-md-12")
    ], className="row")

], className="container")


# ------------------ CALLBACKS ------------------

@dashboard_app.callback(
    Output('state-bar-chart', 'figure'),
    Input('case-selector', 'value')
)
def build_state_bar_chart(selected_case):

    if selected_case == 'All':
        y = state_covid_data['Total']
    else:
        y = state_covid_data[selected_case]

    return {
        'data': [go.Bar(x=state_covid_data['State'], y=y)],
        'layout': go.Layout(title='State Total Count')
    }


@dashboard_app.callback(
    Output('resource-line-chart', 'figure'),
    Input('resource-selector', 'value')
)
def draw_resource_trend_chart(selected_resource):

    if selected_resource == 'All':
        y = state_covid_data['Total']
    else:
        y = state_covid_data[selected_resource]

    return {
        'data': [go.Scatter(
            x=state_covid_data['Status'],
            y=y,
            mode='lines'
        )],
        'layout': go.Layout(title='Commodities Total Count')
    }


@dashboard_app.callback(
    Output('zone-pie-chart', 'figure'),
    Input('zone-selector', 'value')
)
def render_zone_distribution_pie(selected_zone):

    return px.pie(
        data_frame=state_covid_data,
        names=selected_zone,
        hole=0.3
    )


if __name__ == '__main__':
    dashboard_app.run(debug=True)
