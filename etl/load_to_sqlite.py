import pandas as pd
import sqlite3

# Load cleaned data
df = pd.read_csv("../data/processed/clinical_trials_cleaned.csv")

# Create SQLite DB
conn = sqlite3.connect("../data/processed/pharma.db")

# Load into table
df.to_sql("clinical_trials", conn, if_exists="replace", index=False)

print("✅ Data loaded into SQLite database")

# Run a sample query
query = """
SELECT study_type, COUNT(*) as count
FROM clinical_trials
GROUP BY study_type;
"""

result = pd.read_sql(query, conn)

print("\n📊 Top Conditions:")
print(result)

conn.close()