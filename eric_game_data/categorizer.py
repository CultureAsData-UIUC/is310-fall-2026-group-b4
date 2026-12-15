import csv
from rich.console import Console
import pandas as pd
import numpy as np

# the goal of this script is to categorize jobs in our Rockstar_Epic_H1B_Job_Salaries.csv


# takes in the Rockstar_Epic_H1B_Job_Salaries_Adjusted.csv. 
# spits out a new csv that categorizes our data
# leaves seniors alone, but marks them as seniors.
# Karr's dataset pretty much makes all engineers/programmers into software developers, so I followed that.  
# up to the user to now categorize further.
def categorizeJobs(dataframe):
    df = dataframe

    conditions = [
        # senior, lead, director
        df['Job Title'].str.contains('SENIOR'),
        df['Job Title'].str.contains('LEAD'),
        df['Job Title'].str.contains('DIRECTOR'),
        df['Job Title'].str.contains('PRODUCER'),
        df['Job Title'].str.contains('QA'),
        df['Job Title'].str.contains('ENGINEER'),
        df['Job Title'].str.contains('PROGRAMMER'),
        df['Job Title'].str.contains('ARTIST'),
        df['Job Title'].str.contains('ANIMATOR'),
        df['Job Title'].str.contains('DESIGNER')

    ]
    choices = [
        'Senior', 
        'Senior',
        'Senior',
        'Producer',
        'QA',
        'Software Developer',
        'Software Developer',
        'Artist',
        'Animator',
        'Game Designer'
    ]

    df['Job Category'] = np.select(conditions, choices, default = 'Uncategorized')
    df.to_csv("eric_game_data/RockEpicCategoryInflation.csv", index=False)
    
    return None

def main ():
    data = pd.read_csv("eric_game_data/Rockstar_Epic_H1B_Job_Salaries_Adjusted.csv", encoding='cp1252')
    categorizeJobs(data)
    

main()