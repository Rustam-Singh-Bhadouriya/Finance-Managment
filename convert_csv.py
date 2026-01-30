
# Main File to Convert customer summery to csv!

import pandas.errors
from Managment import Customer # to get Customer Class - For TestCase
import pandas as pd # For Create DataFrame - pip install pandas
from os import system # For Commands
from collections import Counter # for Compressing Data

# Compressing Side
# It Takes list and send a compress dict like
"""
I/P = ['Cakes', 'Bread', 'Bread', 'Cakes']

O/P {
    'Cakes' : 2,
    'Bread' : 2
}
"""
def get_counts_idiomatic(datalist: list) -> dict:
    return dict(Counter(datalist))

# For Clean The Data - Data Cleaning Part
# It Takes Data and returns clean Dict for DataFrame
"""
I/P
{
    "Name" : "Any",
    "Orders" : ['Cakes', 'Bread', 'Bread', 'Cakes']
}

O/P
{
    "Name": "Any",
    "Cakes": 2,
    "Bread": 2
}
returns a clean data
"""
def make_data(data : dict) -> dict:
    new_data = {
        "Name" : data['Customer Name']
    }
    
    new_data_part2 = get_counts_idiomatic(data['Orders'])
    df_Data = new_data | new_data_part2 # adding both dict with '|' operator
    df_Data['Date'] = data['Date']

    return df_Data


# Converting To DataFrame
# It Takes Clean Data and Make a complete df with old and new Data For good experience and return these
# totaly it converts data to df and combines old and new df together
def to_df(data : dict):
    try:
        df_old = pd.read_csv("Data2.csv")
        df_Finance = pd.DataFrame(data, index=[1])

        df_Finance = pd.concat([df_Finance, df_old])
        df_Finance = df_Finance.fillna(0)

        dates = df_Finance.Date
        df_Finance = df_Finance.drop('Date', axis=1)
        df_Finance['Date'] = dates

    except FileNotFoundError:
        """Comment first command if you are in linux and uncomment second command"""
        print("Creating File..")

        # For Windows
        # system("type nul > Data2.csv")

        # For Linux
        system("touch Data2.csv")

    except pandas.errors.EmptyDataError:
        # df_old = pd.read_csv("Data.csv")
        df_Finance = pd.DataFrame(data, index=[1])

        # df_Finance = pd.concat([df_Finance, df_old])
        df_Finance = df_Finance.fillna(0)

        return df_Finance
    
    return df_Finance

# Again Data Cleaning and Converting to csv - removes duplicate also
# It Takes df and creates file
def change(df):
    df.to_csv("Data2.csv", index=False)

# Main Function Where unclean Data goes and convert to csv! - main setup
def Convert_Csv(data : dict):

    if len(data['Orders']) == 0:
        print(f"No Order Found In User {data['Customer Name']}")
        return 0

    # Cleaning the Data
    clean_Data = make_data(data)

    # Creating DataFrame
    shop_df = to_df(clean_Data)

    # Converting to Csv
    change(shop_df)

    return 1


# Test Cases
if __name__ == "__main__":
    MrRamu = Customer("Mr.Ramu")
    MrRamu.addOrder(["Cake"])

    MrRamu.addOrder(["Cake", "Chocolate", "Ice Cream"])
    print(MrRamu.generateSummery())

    MrRamu.addOrder(['Cake', 'Chocolate', 'Prestry'])
    print(MrRamu.Order_list)
    Convert_Csv(MrRamu.generateSummery())

    MrRamu.addOrder(['Cake', 'Chocolate', 'Prestry'])
    print(MrRamu.Order_list)
    Convert_Csv(MrRamu.generateSummery())

    MrRamu.addOrder(['Cake', 'Chocolate', 'Prestry', 'Bread'])
    print(MrRamu.Order_list)
    Convert_Csv(MrRamu.generateSummery())

# EveryThing Works Fine Currently! :D