"""
This files is to load data from various sources
"""

import pandas as pd
import seaborn as sns

# Write a function to load the data
def load_data():
    """Load the dataset and return a pandas DataFrame."""
    df = sns.load_dataset("tips")
    # df = pd.read_csv("DownLoads/keans.csv")
    # print(df.head())
    return df

# load_data()