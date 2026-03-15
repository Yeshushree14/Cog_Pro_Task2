import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/Dataset.csv")
os.makedirs("outputs", exist_ok=True)

# --- 1. Percentage of restaurants with table booking and online delivery ---
total = len(df)
pct_table = (df["Has Table booking"] == "Yes").sum() / total * 100
pct_delivery = (df["Has Online delivery"] == "Yes").sum() / total * 100

print("=" * 50)
print("TASK 1: Table Booking & Online Delivery")
print("=" * 50)
print(f"Restaurants with Table Booking:  {pct_table:.2f}%")
print(f"Restaurants with Online Delivery: {pct_delivery:.2f}%")

# --- 2. Average rating: with vs without table booking ---
avg_rating = df.groupby("Has Table booking")["Aggregate rating"].mean()
print("\nAverage Rating by Table Booking:")
print(avg_rating.to_string())

# --- 3. Online delivery availability by price range ---
delivery_by_price = df.groupby("Price range")["Has Online delivery"].apply(
    lambda x: (x == "Yes").sum() / len(x) * 100
).rename("Online Delivery %")
print("\nOnline Delivery % by Price Range:")
print(delivery_by_price.to_string())

# --- Plots ---
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("Task 1: Table Booking & Online Delivery Analysis", fontsize=14, fontweight="bold")

# Plot 1: Pie chart - Table Booking & Online Delivery %
axes[0].bar(["Table Booking", "Online Delivery"], [pct_table, pct_delivery], color=["steelblue", "coral"])
axes[0].set_title("% Restaurants with Services")
axes[0].set_ylabel("Percentage (%)")
for i, v in enumerate([pct_table, pct_delivery]):
    axes[0].text(i, v + 0.5, f"{v:.1f}%", ha="center", fontweight="bold")

# Plot 2: Avg rating with/without table booking
avg_rating.plot(kind="bar", ax=axes[1], color=["tomato", "mediumseagreen"], edgecolor="black")
axes[1].set_title("Avg Rating: Table Booking vs No")
axes[1].set_xlabel("Has Table Booking")
axes[1].set_ylabel("Average Rating")
axes[1].tick_params(axis="x", rotation=0)
for i, v in enumerate(avg_rating):
    axes[1].text(i, v + 0.02, f"{v:.2f}", ha="center", fontweight="bold")

# Plot 3: Online delivery % by price range
delivery_by_price.plot(kind="bar", ax=axes[2], color="mediumpurple", edgecolor="black")
axes[2].set_title("Online Delivery % by Price Range")
axes[2].set_xlabel("Price Range")
axes[2].set_ylabel("Online Delivery (%)")
axes[2].tick_params(axis="x", rotation=0)
for i, v in enumerate(delivery_by_price):
    axes[2].text(i, v + 0.5, f"{v:.1f}%", ha="center", fontsize=9, fontweight="bold")

plt.tight_layout()
plt.savefig("outputs/task1_table_booking_delivery.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nPlot saved: outputs/task1_table_booking_delivery.png")
