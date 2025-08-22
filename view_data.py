import sqlite3
import pandas as pd

# Connect to the database
conn = sqlite3.connect("diabetes_data.db")

# Load data from the predictions table
df = pd.read_sql_query("SELECT * FROM predictions", conn)

# Show it
print(df)

conn.close()
