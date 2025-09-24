'''
This file preprocesses the Median Income public dataset.
The raw dataset can be obtained from: https://www.census.gov/programs-surveys/acs
Then, receives a day of visit data, and for each user, based on their home CBG,
it inserts a new column for the corresponding median household income of their
home CBG.
'''

import pandas as pd
import os

demographic = "MedianIncome"

# Select the date to perform the analysis on
year = "2019"
month = "nov"
day = "04"
base_folder = "/home/george/data/Veraset/Visits/local_dataset" # after local_date.py
df_visits = pd.read_parquet(os.path.join(base_folder, f"{year}/{month}/{day}.parquet"))
print(len(df_visits))
df = df_visits[df_visits["location_name"] == "home"]

df_demo = pd.read_csv(f"Datasets/{demographic}.csv")
df_demo = df_demo[1:] # Remove first row which is metadata


df_demo["GEO_ID"] = df_demo["GEO_ID"].str[9:] # CBG
cols = [1,4]
df_demo = df_demo.drop(df_demo.columns[cols],axis=1)
df_demo.columns = ["census_block_group", "median_income", "error_margin"]
df_demo = df_demo[["census_block_group", "median_income"]] # Keep only necessary cols
df_demo['census_block_group']=df_demo['census_block_group'].astype('int')

# Merge visit data with median household income data
df = pd.merge(df, df_demo,  how = 'left', on = "census_block_group")
df = df[df["median_income"] != "-"]
df = df.dropna(subset = ["median_income"])

# Replace the above and below margins with the actual number for consistency
df["median_income"] = df["median_income"].astype('str').str.replace("250,000+", "250000", regex=False)
df["median_income"] = df["median_income"].astype('str').str.replace("2,500-", "2500", regex=False)
df["median_income"] = df["median_income"].astype('int')

# Connect CAID - Median Income
caid_to_income_dict = dict(zip(df['caid'], df['median_income']))
# Map the median income to each visit in the initial df
df_visits["median_income"] = df_visits["caid"].map(caid_to_income_dict)
# Remove visits from users that we do not have information about (no home, or no location)
df_visits = df_visits.dropna(subset = ["median_income"])
df_visits["median_income"] = df_visits["median_income"].astype('int')
# Create a metadata file to be loaded later for analysis
df_visits.to_parquet('2019-nov-04-income.parquet')
