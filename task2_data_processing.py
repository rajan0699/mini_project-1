import pandas as pd
import os

# File path (make sure the JSON file exists from Task 1)
file_path = "data/trends_20240115.json"  # change date if needed

# 1 — Load JSON file into DataFrame
try:
    df = pd.read_json(file_path)
    print(f"Loaded {len(df)} stories from {file_path}")
except Exception as e:
    print("Error loading JSON file:", e)
    exit()

# -------------------------------
# 2 — CLEANING THE DATA
# -------------------------------

# Remove duplicate rows based on post_id
df = df.drop_duplicates(subset="post_id")
print(f"After removing duplicates: {len(df)}")

# Remove rows with missing critical values
df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls: {len(df)}")

# Ensure correct data types
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# Remove low-quality stories (score < 5)
df = df[df["score"] >= 5]
print(f"After removing low scores: {len(df)}")

# Clean whitespace from title
df["title"] = df["title"].str.strip()

# -------------------------------
# 3 — SAVE CLEANED DATA
# -------------------------------

# Ensure data folder exists
if not os.path.exists("data"):
    os.makedirs("data")

output_file = "data/trends_clean.csv"

# Save to CSV
df.to_csv(output_file, index=False)

print(f"\nSaved {len(df)} rows to {output_file}")

# -------------------------------
# CATEGORY SUMMARY
# -------------------------------

print("\nStories per category:")
print(df["category"].value_counts())

# ------------------------------
# import glob
#json_files = glob.glob("data/trends_*.json")
#file_path = max(json_files, key=os.path.getctime)