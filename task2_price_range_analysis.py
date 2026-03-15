import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/Dataset.csv")
os.makedirs("outputs", exist_ok=True)

# --- 1. Most common price range ---
most_common_price = df["Price range"].mode()[0]
price_counts = df["Price range"].value_counts().sort_index()

print("=" * 50)
print("TASK 2: Price Range Analysis")
print("=" * 50)
print(f"Most Common Price Range: {most_common_price}")
print("\nPrice Range Distribution:")
print(price_counts.to_string())

# --- 2. Average rating per price range ---
avg_rating_price = df.groupby("Price range")["Aggregate rating"].mean()
print("\nAverage Rating by Price Range:")
print(avg_rating_price.to_string())

# --- 3. Color representing highest average rating ---
# Map rating color to price range and find which color has highest avg rating
color_avg = df.groupby("Rating color")["Aggregate rating"].mean().sort_values(ascending=False)
top_color = color_avg.idxmax()
print(f"\nRating Color with Highest Average Rating: '{top_color}' ({color_avg.max():.2f})")
print("\nAverage Rating by Rating Color:")
print(color_avg.to_string())

# --- Plots ---
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("Task 2: Price Range Analysis", fontsize=14, fontweight="bold")

# Plot 1: Price range distribution
price_counts.plot(kind="bar", ax=axes[0], color="steelblue", edgecolor="black")
axes[0].set_title("Restaurant Count by Price Range")
axes[0].set_xlabel("Price Range")
axes[0].set_ylabel("Count")
axes[0].tick_params(axis="x", rotation=0)
for i, v in enumerate(price_counts):
    axes[0].text(i, v + 5, str(v), ha="center", fontweight="bold")

# Plot 2: Avg rating by price range
avg_rating_price.plot(kind="bar", ax=axes[1], color="coral", edgecolor="black")
axes[1].set_title("Avg Rating by Price Range")
axes[1].set_xlabel("Price Range")
axes[1].set_ylabel("Average Rating")
axes[1].tick_params(axis="x", rotation=0)
for i, v in enumerate(avg_rating_price):
    axes[1].text(i, v + 0.02, f"{v:.2f}", ha="center", fontweight="bold")

# Plot 3: Avg rating by rating color
color_map = {
    "Dark Green": "darkgreen", "Green": "green", "Yellow": "gold",
    "Orange": "orange", "Red": "red", "White": "lightgray"
}
bar_colors = [color_map.get(c, "blue") for c in color_avg.index]
color_avg.plot(kind="bar", ax=axes[2], color=bar_colors, edgecolor="black")
axes[2].set_title("Avg Rating by Rating Color")
axes[2].set_xlabel("Rating Color")
axes[2].set_ylabel("Average Rating")
axes[2].tick_params(axis="x", rotation=30)
for i, v in enumerate(color_avg):
    axes[2].text(i, v + 0.02, f"{v:.2f}", ha="center", fontsize=9, fontweight="bold")

plt.tight_layout()
plt.savefig("outputs/task2_price_range_analysis.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nPlot saved: outputs/task2_price_range_analysis.png")
