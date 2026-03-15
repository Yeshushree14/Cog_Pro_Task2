import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/Dataset.csv")
os.makedirs("outputs", exist_ok=True)

print("=" * 50)
print("TASK 3: Feature Engineering")
print("=" * 50)

# --- 1. Extract length features ---
df["Restaurant Name Length"] = df["Restaurant Name"].str.len()
df["Address Length"] = df["Address"].str.len()

print("New length features added:")
print(df[["Restaurant Name", "Restaurant Name Length", "Address", "Address Length"]].head(5).to_string())

# --- 2. Encode categorical features ---
df["Has Table Booking"] = (df["Has Table booking"] == "Yes").astype(int)
df["Has Online Delivery"] = (df["Has Online delivery"] == "Yes").astype(int)
df["Is Delivering Now"] = (df["Is delivering now"] == "Yes").astype(int)

print("\nEncoded binary features (first 5 rows):")
print(df[["Has Table Booking", "Has Online Delivery", "Is Delivering Now"]].head(5).to_string())

# Summary stats
print("\nFeature Summary:")
print(df[["Restaurant Name Length", "Address Length", "Has Table Booking", "Has Online Delivery"]].describe().round(2).to_string())

# Save engineered dataset
df.to_csv("outputs/engineered_dataset.csv", index=False)
print("\nEngineered dataset saved: outputs/engineered_dataset.csv")

# --- Plots ---
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle("Task 3: Feature Engineering", fontsize=14, fontweight="bold")

# Plot 1: Distribution of restaurant name length
axes[0].hist(df["Restaurant Name Length"], bins=20, color="steelblue", edgecolor="black")
axes[0].set_title("Restaurant Name Length Distribution")
axes[0].set_xlabel("Name Length (chars)")
axes[0].set_ylabel("Frequency")

# Plot 2: Distribution of address length
axes[1].hist(df["Address Length"], bins=20, color="coral", edgecolor="black")
axes[1].set_title("Address Length Distribution")
axes[1].set_xlabel("Address Length (chars)")
axes[1].set_ylabel("Frequency")

# Plot 3: Encoded binary features count
binary_counts = df[["Has Table Booking", "Has Online Delivery", "Is Delivering Now"]].sum()
binary_counts.plot(kind="bar", ax=axes[2], color=["mediumseagreen", "mediumpurple", "gold"], edgecolor="black")
axes[2].set_title("Count of Binary Encoded Features")
axes[2].set_xlabel("Feature")
axes[2].set_ylabel("Count (Yes=1)")
axes[2].tick_params(axis="x", rotation=15)
for i, v in enumerate(binary_counts):
    axes[2].text(i, v + 5, str(v), ha="center", fontweight="bold")

plt.tight_layout()
plt.savefig("outputs/task3_feature_engineering.png", dpi=150, bbox_inches="tight")
plt.show()
print("Plot saved: outputs/task3_feature_engineering.png")
