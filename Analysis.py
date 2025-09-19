# -------------------------------------------------------------
# Analyzing Sales Data with Pandas and Visualizing Results with Matplotlib
# With Error Handling
# -------------------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Optional: make plots look nicer
sns.set(style="whitegrid")

# -------------------------------------------------------------
# Task 1: Load the Dataset with Error Handling
# -------------------------------------------------------------

try:
    # Replace with your own CSV file if needed
    # df = pd.read_csv("sales.csv")
    
    # Example dataset (in case CSV is not provided)
    data = {
        "Date": pd.date_range(start="2023-01-01", periods=12, freq="M"),
        "Region": ["North", "South", "East", "West"] * 3,
        "Product": ["A", "B", "C"] * 4,
        "Sales": [250, 300, 200, 400, 150, 280, 320, 500, 450, 380, 290, 310],
        "Profit": [50, 70, 40, 90, 30, 60, 80, 120, 100, 85, 55, 65]
    }
    df = pd.DataFrame(data)
    print("✅ Dataset loaded successfully!\n")

except FileNotFoundError:
    print("❌ Error: The dataset file was not found. Please check the file path.")
    exit()

except pd.errors.EmptyDataError:
    print("❌ Error: The dataset is empty.")
    exit()

except Exception as e:
    print(f"❌ Unexpected error while loading dataset: {e}")
    exit()

# -------------------------------------------------------------
# Explore Dataset
# -------------------------------------------------------------
print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

# Handle missing values (if any)
df = df.dropna()
# or: df = df.fillna(0)

# -------------------------------------------------------------
# Task 2: Basic Data Analysis
# -------------------------------------------------------------
print("\nBasic Statistics:")
print(df.describe())

# Group by region and compute average sales
grouped_region = df.groupby("Region")["Sales"].mean()
print("\nAverage Sales per Region:")
print(grouped_region)

# Group by product and compute total profit
grouped_product = df.groupby("Product")["Profit"].sum()
print("\nTotal Profit per Product:")
print(grouped_product)

# -------------------------------------------------------------
# Task 3: Data Visualization
# -------------------------------------------------------------

try:
    # 1. Line Chart (Sales over Time)
    plt.figure(figsize=(8,5))
    plt.plot(df["Date"], df["Sales"], marker="o", color="blue", label="Sales")
    plt.title("Sales Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.legend()
    plt.xticks(rotation=45)
    plt.show()

    # 2. Bar Chart (Average Sales per Region)
    plt.figure(figsize=(8,5))
    grouped_region.plot(kind="bar", color=["red", "green", "blue", "orange"])
    plt.title("Average Sales per Region")
    plt.xlabel("Region")
    plt.ylabel("Average Sales")
    plt.show()

    # 3. Histogram (Distribution of Profit)
    plt.figure(figsize=(8,5))
    plt.hist(df["Profit"], bins=10, color="purple", edgecolor="black")
    plt.title("Distribution of Profit")
    plt.xlabel("Profit")
    plt.ylabel("Frequency")
    plt.show()

    # 4. Scatter Plot (Sales vs Profit)
    plt.figure(figsize=(8,5))
    sns.scatterplot(x="Sales", y="Profit", hue="Region", data=df, palette="Set1")
    plt.title("Sales vs Profit by Region")
    plt.xlabel("Sales")
    plt.ylabel("Profit")
    plt.legend(title="Region")
    plt.show()

except Exception as e:
    print(f"❌ Error during visualization: {e}")

# -------------------------------------------------------------
# ✅ Findings / Observations
# -------------------------------------------------------------
print("\nFindings / Observations:")
print("- Sales show an increasing trend over time (line chart).")
print("- The West region recorded the highest average sales.")
print("- Profit distribution shows most transactions fall between 50–100.")
print("- Scatter plot shows a positive correlation between Sales and Profit, especially in the West region.")