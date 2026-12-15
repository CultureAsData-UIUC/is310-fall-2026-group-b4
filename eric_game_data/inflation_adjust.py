import csv
from rich.console import Console
import pandas as pd
import cpi 

# takes in a dataframe. 
# 1. removes rows that are in the year 2026. The CPI calc does not have that data yet
# 2. we add an adjusted salary. row year --> 2020 dollars.
# 3. the calc returns a float. we turn round to nearest dollar and back into an int
# 4. we create an adjusted csv 
def clean_data(dataframe):
    df = dataframe
    df = df[df['Start Year'] < 2026]
    df['Adjusted Salary (2020 USD)'] = df.apply(lambda row: cpi.inflate(row['Salary'], int(row['Start Year']), to=2020), axis=1)
    df['Adjusted Salary (2020 USD)'] = df['Adjusted Salary (2020 USD)'].round().astype(int)
    df.to_csv(f"eric_game_data/Rockstar_Epic_H1B_Job_Salaries_Adjusted.csv", index=False)

    return None


def main():
    cpi.update()
    # i want to be able to take in a csv file, and then adjust the salaries in it for inflation in a new column.
    # i want to inflate the salaries to 2020 dollars.
    data = pd.read_csv("eric_game_data/Rockstar_Epic_H1B_Job_Salaries.csv", encoding='cp1252')
    clean_data(data)
    
    


main()