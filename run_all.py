"""
Cognifyz Data Science Project - Level 2
Runs all 3 tasks sequentially.
"""
import subprocess, sys, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

tasks = [
    ("Task 1: Table Booking & Online Delivery", "task1_table_booking_delivery.py"),
    ("Task 2: Price Range Analysis",            "task2_price_range_analysis.py"),
    ("Task 3: Feature Engineering",             "task3_feature_engineering.py"),
]

for title, script in tasks:
    print(f"\n{'='*60}")
    print(f"  Running {title}")
    print(f"{'='*60}")
    result = subprocess.run([sys.executable, script], capture_output=False)
    if result.returncode != 0:
        print(f"[ERROR] {script} failed.")

print("\n✅ All tasks completed! Check the 'outputs/' folder for plots and data.")
