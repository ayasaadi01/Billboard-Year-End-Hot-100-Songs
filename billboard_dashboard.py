# Task 3: Interactive dashboard - Milan Marcak
# Filters connected to line chart and bar chart

import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc, callback, Input, Output

# Load data
df = pd.read_csv("all_years.csv")

df = df.rename(columns={"No.": "Rank"})

df["Rank"] = df["Rank"].astype(int)
df["Year"] = df["Year"].astype(int)

# Artists list
artist_list = sorted(df["Artist(s)"].unique())

# Labels under the year slider
year_marks = {}
for year in range(1980, 2026, 5):
    year_marks[year] = str(year)

# Labels under the rank slider
rank_marks = {1: "1", 25: "25", 50: "50", 75: "75", 100: "100"}

# Dash app
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Billboard Year-End Hot 100 Dashboard"),


    html.P(id="row-count"),


    # Year range filter
    html.P("Year range"),
    dcc.RangeSlider(
        id="year-slider",
        min=1980,
        max=2025,
        step=1,
        value=[1980, 2025],
        marks=year_marks
    ),

    # Artist filter
    html.P("Artist credit"),
    dcc.Dropdown(
        id="artist-dropdown",
        options=artist_list,
        multi=True,
        placeholder="All artist credits"
    ),

    # Rank range filter
    html.P("Rank range"),
    dcc.RangeSlider(
        id="rank-slider",
        min=1,
        max=100,
        step=1,
        value=[1, 100],
        marks=rank_marks
    ),

    # Line chart
    dcc.Graph(id="line-chart"),

    #Bar chart
    dcc.Graph(id="bar-chart")
])

@callback(
    Output("row-count", "children"),
    Output("line-chart", "figure"),
    Output("bar-chart", "figure"),
    Input("year-slider", "value"),
    Input("artist-dropdown", "value"),
    Input("rank-slider", "value")
)
def update_dashboard(year_range, selected_artists, rank_range):
    first_year = year_range[0]
    last_year = year_range[1]
    best_rank = rank_range[0]
    worst_rank = rank_range[1]

    selected = df[df["Year"] >= first_year]
    selected = selected[selected["Year"] <= last_year]
    selected = selected[selected["Rank"] >= best_rank]
    selected = selected[selected["Rank"] <= worst_rank]

    if selected_artists:
        selected = selected[selected["Artist(s)"].isin(selected_artists)]

    yearly = selected.groupby("Year")["Artist(s)"].nunique().reset_index()
    yearly = yearly.rename(columns={"Artist(s)": "Distinct artist credits"})

    if len(selected) == 0:
        line_title = "No chart entries match these filters"
        bar_title = "No chart entries match these filters"
    else:
        line_title = "Distinct artist credits per year"
        bar_title = "Top 10 artist credits"

    # Line chart
    line_figure = px.line(
        yearly,
        x="Year",
        y="Distinct artist credits",
        markers=True,
        title=line_title
    )

    # Bar chart
    top_artists = selected["Artist(s)"].value_counts().head(10).reset_index()
    top_artists.columns = ["Artist credit", "Chart entries"]

    bar_figure = px.bar(
        top_artists,
        x="Artist credit",
        y="Chart entries",
        title=bar_title
    )

    row_text = "Matching chart entries: " + str(len(selected))

    return row_text, line_figure, bar_figure

if __name__ == "__main__":
    app.run(debug=True)