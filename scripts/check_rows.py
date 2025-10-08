import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///../netflix.db")

df = pd.read_sql("SELECT * FROM netflix_titles LIMIT 20", engine)

# Show all columns
pd.set_option('display.max_columns', None)

# Show all rows (optional)
pd.set_option('display.max_rows', None)

# Make sure wide columns fit nicely
pd.set_option('display.width', None)

print(df)