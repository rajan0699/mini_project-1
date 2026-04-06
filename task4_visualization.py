import pandas as pd
import matplotlib.pyplot as plt
import os

# -------------------------------
# 1 — SETUP
# -------------------------------

file_path = "data/trends_analysed.csv"

try:
    df = pd.read_csv(file_path)
    print("Data loaded successfully")
except Exception as e:
    print("Error loading file:", e)
    exit()

# Create outputs folder if it doesn't exist
if not os.path.exists("outputs"):
    os.makedirs("outputs")

# -------------------------------
# Helper: shorten long titles
# -------------------------------
def shorten_title(title, max_len=50):
    if len(title) > max_len:
        return title[:max_len] + "..."
    return title

# -------------------------------
# 2 — CHART 1: Top 10 Stories by Score
# -------------------------------

top10 = df.sort_values(by="score", ascending=False).head(10)

titles = top10["title"].apply(shorten_title)
scores = top10["score"]

plt.figure(figsize=(10, 6))
plt.barh(titles, scores)
plt.xlabel("Score")
plt.ylabel("Story Title")
plt.title("Top 10 Stories by Score")
plt.gca().invert_yaxis()

plt.tight_layout()
plt.savefig("outputs/chart1_top_stories.png")
plt.close()

# -------------------------------
# 3 — CHART 2: Stories per Category
# -------------------------------

category_counts = df["category"].value_counts()

plt.figure(figsize=(8, 5))
plt.bar(category_counts.index, category_counts.values,
        color=["blue", "green", "red", "purple", "orange"])

plt.xlabel("Category")
plt.ylabel("Number of Stories")
plt.title("Stories per Category")

plt.tight_layout()
plt.savefig("outputs/chart2_categories.png")
plt.close()

# -------------------------------
# 4 — CHART 3: Score vs Comments
# -------------------------------

plt.figure(figsize=(8, 6))

popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

plt.scatter(popular["score"], popular["num_comments"],
            color="green", label="Popular", alpha=0.6)

plt.scatter(not_popular["score"], not_popular["num_comments"],
            color="red", label="Not Popular", alpha=0.6)

plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.title("Score vs Comments")

plt.legend()
plt.tight_layout()
plt.savefig("outputs/chart3_scatter.png")
plt.close()

# -------------------------------
# BONUS — DASHBOARD
# -------------------------------

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Chart 1 in dashboard
axes[0].barh(titles, scores)
axes[0].set_title("Top 10 Stories")
axes[0].set_xlabel("Score")
axes[0].invert_yaxis()

# Chart 2 in dashboard
axes[1].bar(category_counts.index, category_counts.values,
            color=["blue", "green", "red", "purple", "orange"])
axes[1].set_title("Categories")
axes[1].set_xlabel("Category")

# Chart 3 in dashboard
axes[2].scatter(popular["score"], popular["num_comments"],
                color="green", label="Popular", alpha=0.6)
axes[2].scatter(not_popular["score"], not_popular["num_comments"],
                color="red", label="Not Popular", alpha=0.6)
axes[2].set_title("Score vs Comments")
axes[2].set_xlabel("Score")
axes[2].legend()

# Overall title
fig.suptitle("TrendPulse Dashboard", fontsize=16)

plt.tight_layout()
plt.savefig("outputs/dashboard.png")
plt.close()

print("All charts saved in outputs/ folder")

#plt.xticks(rotation=30)