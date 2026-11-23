# Run this cell first, every time you open the notebook.
import sys
from pathlib import Path

# Your project lives in the CST1510_CW2 folder. This notebook looks for it in the usual places.
# If it cannot find it, paste the full path between the quotes, for example "C:/Users/sam/Documents/CST1510_CW2"
MY_FOLDER = ""


def find_project():
    if MY_FOLDER:
        return Path(MY_FOLDER)
    here = Path.cwd()
    for folder in [here, *here.parents]:
        if folder.name == "CST1510_CW2":
            return folder
    for base in [Path.home(), Path.home() / "Documents", Path.home() / "Desktop", Path.home() / "OneDrive" / "Documents"]:
        if (base / "CST1510_CW2").exists():
            return base / "CST1510_CW2"
    return here


PROJECT = find_project()
if str(PROJECT) not in sys.path:
    sys.path.insert(0, str(PROJECT))
print("Project folder:", PROJECT)
if PROJECT.name != "CST1510_CW2":
    print("\nI could not find your CST1510_CW2 folder. Paste its full path into MY_FOLDER above, then run this cell again.")


def show_checks(checks):
    """Print PASS or FAIL for each (passed, description) pair."""
    for passed, description in checks:
        print("PASS" if passed else "FAIL", "-", description)
    print("\nAll checks passed." if all(p for p, _ in checks) else "\nFix the lines marked FAIL, save, and run again.")


print("Project folder:", PROJECT)



raw = PROJECT / "DATA" / "raw.csv"
df = pd.read_csv(raw) if raw.exists() else pd.DataFrame()

numbers = df.select_dtypes("number").columns.tolist()
texts = df.select_dtypes(exclude="number").columns.tolist()
good_names = all(c.islower() and " " not in c and "." not in c for c in df.columns)

show_checks([
    (raw.exists(),          "DATA/raw.csv exists"),
    (len(df) >= 50,         f"{len(df)} rows (need 50 or more)"),
    (len(numbers) >= 1,     f"number columns: {numbers}"),
    (len(texts) >= 1,       f"text columns: {texts}"),
    (df.shape[1] <= 12,     f"{df.shape[1]} columns (keep it to 12 or fewer)"),
    (good_names,            "column names are lower case, with no spaces or dots"),
])
df.head()


# step 2
import requests

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}

response = requests.get(URL, params=PARAMS, timeout=15)

print("Status:", response.status_code)
print(response.text[:300])
import json

text = '{"name": "Rex", "age": 4, "vaccinated": true, "tags": ["dog", "friendly"]}'
pet = json.loads(text)          # this is what response.json() does for you
print(type(pet), pet["name"], pet["vaccinated"], pet["tags"][0])

# step 3
data = response.json()
print("Type:", type(data))
if isinstance(data, dict):
    print("Keys:", list(data.keys()))      # which key holds the list?
else:
    print("It is already a list of", len(data), "records")


# step 4

import pandas as pd

RECORDS_KEY = None          # <- CHANGE to your key from Step 3 (for example "features")

records = data[RECORDS_KEY] if RECORDS_KEY else data
table = pd.json_normalize(records, sep="_")
print(table.shape, "(rows, columns)")
print(list(table.columns))
table.head()

# step 5

RENAME = {}
KEEP = ["country", "continent", "cases", "deaths", "population"]     # <- your columns
MUST_HAVE = ["cases", "continent"]                                   # <- your must-have columns

tidy = table.rename(columns=RENAME)
tidy = tidy[KEEP]
tidy = tidy.dropna(subset=MUST_HAVE)
print(tidy.shape)
tidy.head()
# step 6
''' python
fetch_data.py - Week 8: get data from an API and save it as DATA/raw.csv.

Run it:  python fetch_data.py'''

from pathlib import Path

import pandas as pd
import requests

URL = "https://disease.sh/v3/covid-19/countries"
PARAMS = {}
RECORDS_KEY = None                # the key that holds the list of records (None if the reply is already a list)

RENAME = {}                       # ugly column name -> short column name

KEEP = ["country", "continent", "cases", "deaths", "population"] 
MUST_HAVE = ["cases", "continent"]  # drop any row that is empty in these columns

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"
def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()          # turns 404, 500 ... into an error
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None

def make_table(data, records_key):
    """Turn the JSON reply into a pandas table."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")      

def tidy_data(df):
    """Rename, keep and clean the columns."""
    df = df.rename(columns=RENAME)

    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)
    return df

def save_data(df, path):
    """Save the table as a CSV file."""
    path.parent.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    if data is not None:
        table = make_table(data, RECORDS_KEY)
        table = tidy_data(table)
        print(table.head())
        save_data(table, RAW_FILE)