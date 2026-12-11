"""
Group Assignment: Introduction to programming
Participants: 
-Rayk Jungclaus
-Astrid
-Aya
-Milan
-Melissa
"""

"""
Before running,
Install required packages in Terminal:

python -m pip install pandas
python -m pip install plotly
python -m pip install dash
python -m pip install wordcloud
python -m pip install matplotlib
python -m pip install requests
python -m pip install time
"""


"""
Imports pasted from slides, if required change them
"""
from io import StringIO
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS
from dash import Dash, html, dcc
import requests
import time
import lxml


# Copy pasted from slides. Purpose is to pretend we are a Mozilla user, python gets blocked by many websites
request_headers = {'User-Agent': 'SDU_Student_Project'}
# Initialize an empty list before the loop, so that the different years can be saved in here as df
all_years = []



#Use loop index to select relevant pages (1980 bis 2025). We take 2026 because otherwise the index is only until 24
for year in range(1980, 2026):
    
    url = f"https://en.wikipedia.org/wiki/Billboard_Year-End_Hot_100_singles_of_{year}"

    # try & except check for python errors, however not for network errors etc.
    try:
        response = requests.get(url, headers=request_headers)



        attempts = 0
        # Condition because scraping so many pages often gives too many requests (429)
        while response.status_code == 429:
            attempts += 1
            print("Number of attempts: ", attempts)
            time.sleep(30)
            response = requests.get(url, headers=request_headers)


        # check if request is successfull 200 means yes. If it is not 200 print the error
        if response.status_code == 200:
            html = response.text
            table = pd.read_html(StringIO(html), match = "Title")
            # Used prints to identify the number of imported lists & their content
            print("Number of tables:", len(table))
            print(table[0].head())
            #print(table[1].head())
            # Prints showed that only the first table included the relevant content so we save it to df
            df = table[0]
            # New column for df that displays the year or the current iteration
            df["Year"] = year


            # Data cleaning

            # for some years the row No. has a wierd format so all are changed to a uniform name
            df = df.rename(columns={df.columns[0]: "No."})
            print(df.head())
            # remove all empty rows
            df = df.dropna(subset="No.")
            # astype because we work with a pandas column. Turn 5.5 to 5
            df["No."] = df["No."].astype(int)
            #remove "" symbols around Titles, to work with them if required
            df["Title"] = df["Title"].str.replace('"', '')
            



            all_years.append(df)

            
        else:
            print("Status Code:", response.status_code)

    # if an error occurs while running "try" gives out the type of error and for which year it happened
    except Exception as error:
        print("Following error encoutered:" , error, "at year:", year)
    
    # Time function to avoid too many requests too quickly
    time.sleep(3)

# after the loop merge the list of df to one df containing all. Index is irrelevant because we have column "No."
all_years_cleaned = pd.concat(all_years, ignore_index=True)
all_years_cleaned.to_csv("all_years.csv", index=False)


    


