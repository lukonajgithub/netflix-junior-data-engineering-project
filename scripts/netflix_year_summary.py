import pandas as pd
from sqlalchemy import create_engine, text

# Connect to the existing SQLite database
engine = create_engine("sqlite:///../netflix.db", echo=False)

# Load the netflix_titles table into a DataFrame
df = pd.read_sql("SELECT * FROM netflix_titles", engine)

print("Loaded rows:", len(df))

# Cleanup of the data (Since only type have NaN it this summary that was only cleaned)
df["release_year"] = df["release_year"].fillna(0)
df["type"] = df["type"].fillna("Unknown")

# Transformation by grouping the release_year of the movies/tv shows and the type of movie that was released
year_summary = (
    df.groupby(["release_year", "type"])
    .size()
    .reset_index(name="count")
    .sort_values("count", ascending=False)
)

# Retrying the index of the file since it was counting at 0
year_summary.reset_index(drop=True, inplace=True)
year_summary.index += 1 

# Saving the results in the db
year_summary.to_sql("netflix_year_summary", engine, if_exists="replace", index=False)

print("Transformation complete!")

# Preview the top 100
print(year_summary.head(100))
