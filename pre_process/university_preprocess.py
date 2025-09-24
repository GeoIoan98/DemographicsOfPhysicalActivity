'''
This code receives as input the open us-colleges-and-universities.csv dataset.
The raw dataset can be obtained from:
https://public.opendatasoft.com/explore/assets/us-colleges-and-universities/
We utilize only the name of the universities, with the corresponding
longitudes and latitues. Based on those, we utilize an API to retrieve the
corresponding CBG for each university. We then store the processed dataset,
to be loaded later for analysis.
'''

import requests
import pandas as pd
from tqdm import tqdm

tqdm.pandas()

# Function to get CBG from lat/lon using FCC API
def get_cbg(lat, lon):
    url = f"https://geo.fcc.gov/api/census/block/find?format=json&latitude={lat}&longitude={lon}"
    try:
        resp = requests.get(url, timeout=5)
        data = resp.json()
        block_fips = data['Block']['FIPS']
        cbg = block_fips[:12]
        return cbg
    except Exception as e:
        return None

universities = pd.read_csv("us-colleges-and-universities.csv", delimiter=';')
university_small_df = universities[["NAME", "LATITUDE", "LONGITUDE"]].copy()

university_small_df['CBG'] = university_small_df.progress_apply(
    lambda row: get_cbg(row['LATITUDE'], row['LONGITUDE']), axis=1
)

print(university_small_df.head())
university_small_df.to_csv("CBG_processed.csv",index=False)
