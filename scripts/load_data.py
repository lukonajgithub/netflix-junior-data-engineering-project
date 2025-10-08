import pandas as pd
from sqlalchemy import create_engine, text

# Read the CSV file
df = pd.read_csv("../data/netflix_titles.csv")

# Create an SQLite database connection
engine = create_engine("sqlite:///../netflix.db", echo=False)

# Load the CSV data into a table called 'netflix_titles'
df.to_sql("netflix_titles", con=engine, if_exists="replace", index=False)


# Check how many rows were loaded
with engine.connect() as conn:
    result = conn.execute(text("SELECT COUNT(*) FROM netflix_titles"))
    print("Rows loaded:", result.scalar())
