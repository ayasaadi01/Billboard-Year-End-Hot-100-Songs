# Task 3: Interactive dashboard - Milan Marcak
# Part 2: Empty Dash app

import pandas as pd
from dash import Dash, html

# Load data
df = pd.read_csv("all_years.csv")

# Rename the first column for easier use
df = df.rename(columns={"No.": "Rank"})

# Dash app
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Billboard Year-End Hot 100 Dashboard"),
    html.P("Rows loaded: " + str(len(df)))
])

if __name__ == "__main__":
    app.run(debug=True)