import pandas as pd
import numpy as np

# -------------------------------
# 1 — LOAD AND EXPLORE DATA
# -------------------------------

file_path = "data/trends_clean.csv"

try:
    df = pd.read_csv(file_path)
    print(f"Loaded data: {df.shape}")
except Exception as e:
    print("Error loading CSV file:", e)
    exit()

# Show first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Calculate averages using Pandas
avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"\nAverage score   : {int(avg_score)}")
print(f"Average comments: {int(avg_comments)}")

# -------------------------------
# 2 — NUMPY ANALYSIS
# -------------------------------

scores = df["score"].to_numpy()

mean_score = np.mean(scores)
median_score = np.median(scores)
std_score = np.std(scores)

max_score = np.max(scores)
min_score = np.min(scores)

print("\n--- NumPy Stats ---")
print(f"Mean score   : {int(mean_score)}")
print(f"Median score : {int(median_score)}")
print(f"Std deviation: {int(std_score)}")
print(f"Max score    : {int(max_score)}")
print(f"Min score    : {int(min_score)}")

# Category with most stories
category_counts = df["category"].value_counts()
top_category = category_counts.idxmax()
top_count = category_counts.max()

print(f"\nMost stories in: {top_category} ({top_count} stories)")

# Story with most comments
max_comments_row = df.loc[df["num_comments"].idxmax()]

print(f"\nMost commented story: \"{max_comments_row['title']}\" — {max_comments_row['num_comments']} comments")

# -------------------------------
# 3 — ADD NEW COLUMNS
# -------------------------------

# Engagement = comments per upvote (avoid division by zero using +1)
df["engagement"] = df["num_comments"] / (df["score"] + 1)

# is_popular = score > average score
df["is_popular"] = df["score"] > avg_score

# -------------------------------
# 4 — SAVE RESULT
# -------------------------------

output_file = "data/trends_analysed.csv"

df.to_csv(output_file, index=False)

print(f"\nSaved to {output_file}")
# imporve update
#print(f"Mean score   : {mean_score:,.0f}")