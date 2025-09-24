'''
This needs to run after Education_PreProcess.ipynb, which from the public
educational attainment dataset, creates the 4 groups (no high school diploma,
up to high school diploma, up to bachelor's degree, masters+).
This file receives a day of visit data, and for each user, based on their home CBG,
it inserts 4 columns, each containing the proportion of people in each of the
education groups.
'''

import pandas as pd
import os

EducationDf = pd.read_csv("./Datasets/EducationCleaned.csv")
EducationDf["GEO_ID"] = EducationDf["GEO_ID"].astype('str')
EducationDf["GEO_ID"] = EducationDf["GEO_ID"].str.zfill(12)

base_folder = "/home/george/data/Veraset/Visits/local_dataset"
year = "2019"
month = "oct"
day = "09"
df_visits = pd.read_parquet(os.path.join(base_folder, f"{year}/{month}/{day}.parquet"))

df = df_visits[df_visits["location_name"] == "home"]
df = df[df["census_block_group"].notna()]
df["census_block_group"] = df["census_block_group"].astype('int')
df["census_block_group"] = df["census_block_group"].astype('str')
df["census_block_group"] = df["census_block_group"].str.zfill(12)

home_caid = dict(zip(df['caid'], df['census_block_group']))
df_visits["home_cbg"] = df_visits["caid"].map(home_caid)
df_visits = df_visits[df_visits["home_cbg"].notna()]

df_visits = df_visits[~ ((df_visits["location_name"] == "home") | (df_visits["location_name"] == "work"))]
df_visits = df_visits.reset_index(drop=True)

merged_df = pd.merge(df_visits, EducationDf,  how = 'left', left_on = "home_cbg", right_on = "GEO_ID")

columns_check = ["no_school_diploma", "high_school_diploma", "bachelors", "masters_and_above"]
merged_df = merged_df[merged_df[columns_check].isna().all(axis=1) == False]
merged_df = merged_df.reset_index(drop=True)

merged_df.to_parquet(f"./metadata/EducationVisits/{day}-{month}-{year}.parquet")
