# Task 3: Interactive dashboard - Milan Marcak
# Part 1: Load the data and check it

import pandas as pd

# Read the CSV file made by the scraper
df = pd.read_csv("all_years.csv")

# Rename the first column for easier use
df = df.rename(columns={"No.": "Rank"})

# Data loaded correctly check
print("First 5 rows:")
print(df.head())

print("Last 5 rows:")
print(df.tail())

print("Shape (rows, columns):")
print(df.shape)

print("Column names:")
print(df.columns)

print("Missing values per column:")
print(df.isna().sum())