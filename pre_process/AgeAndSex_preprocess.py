'''
This file preprocesses the public age and gender datasets from U.S. Census Bureau.
The raw dataset can be obtained from: https://www.census.gov/programs-surveys/acs
From all the categories that exist in the dataset, it creates for each CBG
the proportion of people aged 18-24, aged 25-44, aged 45-65, aged 65+.
Moreover, it creates for each CBG the proportion of males and females.
'''


import pandas as pd
import os

demographic = "AgeAndSex"
# Load Income Data and PreProcess
AgeSexDf = pd.read_csv(f"Datasets/{demographic}.csv")
AgeSexDf = AgeSexDf[1:] # Remove first row which is metadata
AgeSexDf["GEO_ID"] = AgeSexDf["GEO_ID"].str[9:]

# 18-19,20,21,22-24 male
male_18_24_cols = ["B01001_007E", "B01001_008E", "B01001_009E", "B01001_010E"]
# 25-29, 30-34, 35-39, 40-44 male
male_25_44_cols = ["B01001_011E", "B01001_012E", "B01001_013E", "B01001_014E"]
# 45-49, 50-54, 55-59, 60-61, 62-64 male
male_45_64_cols = ["B01001_015E", "B01001_016E", "B01001_017E", "B01001_018E", "B01001_019E"]
# 65-66, 67-69, 70-74, 75-79, 80-84, >=85 male
male_65_above_cols = ["B01001_020E", "B01001_021E", "B01001_022E", "B01001_023E", "B01001_024E", "B01001_025E"]
# 18-19,20,21,22-24 female
female_18_24_cols = ["B01001_031E", "B01001_032E", "B01001_033E", "B01001_034E"]
# 25-29, 30-34, 35-39, 40-44 female
female_25_44_cols = ["B01001_035E", "B01001_036E", "B01001_037E", "B01001_038E"]
# 45-49, 50-54, 55-59, 60-64 female
female_45_64_cols = ["B01001_039E", "B01001_040E", "B01001_041E", "B01001_042E", "B01001_043E"]
# 65-66, 67-69, 70-74, 75-79, 80-84, >=85 female
female_65_above_cols = ["B01001_044E", "B01001_045E", "B01001_046E", "B01001_047E", "B01001_048E", "B01001_049E"]

AgeSexDf["male_18_24"] = AgeSexDf[male_18_24_cols].astype('int').sum(axis=1)
AgeSexDf["male_25_44"] = AgeSexDf[male_25_44_cols].astype('int').sum(axis=1)
AgeSexDf["male_45_64"] = AgeSexDf[male_45_64_cols].astype('int').sum(axis=1)
AgeSexDf["male_65_above"] = AgeSexDf[male_65_above_cols].astype('int').sum(axis=1)
AgeSexDf["female_18_24"] = AgeSexDf[female_18_24_cols].astype('int').sum(axis=1)
AgeSexDf["female_25_44"] = AgeSexDf[female_25_44_cols].astype('int').sum(axis=1)
AgeSexDf["female_45_64"] = AgeSexDf[female_45_64_cols].astype('int').sum(axis=1)
AgeSexDf["female_65_above"] = AgeSexDf[female_65_above_cols].astype('int').sum(axis=1)

cleaned_df = AgeSexDf[["GEO_ID","male_18_24","male_25_44","male_45_64","male_65_above",
                       "female_18_24", "female_25_44", "female_45_64", "female_65_above"]]

# Insert proportions of each group
proportions_df = cleaned_df.drop(columns=["GEO_ID"]).div( cleaned_df.drop(columns=["GEO_ID"]).sum(axis=1), axis=0 )
new_col_names = [current + '_proportion' for current in proportions_df.columns]
proportions_df.columns = new_col_names
final_df = pd.concat([cleaned_df, proportions_df], axis=1)
print(final_df)
final_df.to_csv("./Datasets/AgeAndSexCleaned.csv", index=False)
