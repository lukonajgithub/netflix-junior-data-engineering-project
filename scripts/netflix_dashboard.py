import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# Dashboard title
st.title("📺 Netflix Data Dashboard")

# Connect to the existing SQLite database
engine = create_engine("sqlite:///../netflix.db")


# Select from the db the two scripts for displaying 
year_df = pd.read_sql("SELECT * FROM netflix_year_summary", engine)

# Sub header title for the data display
st.subheader("Netflix Releases per Year!")
pivot = year_df.pivot(index="release_year", columns="type", values="count").fillna(0)
st.line_chart(pivot)
