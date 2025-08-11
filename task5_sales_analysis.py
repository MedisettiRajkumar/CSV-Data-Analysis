import pandas as pd
import matplotlib.pyplot as plt
import os

# --------------------------
# Step 1: Load CSV or create dummy data
# --------------------------
file_path = "sales_data.csv"

if not os.path.exists(file_path):
    print("⚠ sales_data.csv not found. Creating sample CSV...")
    sample_data = {
        "Date": pd.date_range(start="2025-01-01", periods=10, freq="D"),
        "Product": ["Product A", "Product B", "Product C", "Product A", "Product B",
                    "Product C", "Product A", "Product B", "Product C", "Product A"],
        "Sales": [150, 200, 50, 400, 300, 100, 250, 350, 150, 500]
    }
    pd.DataFrame(sample_data).to_csv(file_path, index=False)

df = pd.read_csv(file_path)

# --------------------------
# Step 2: Preview the data
# --------------------------
print("📄 First 5 rows of data:")
print(df.head())
print("\n📊 Data Info:")
print(df.info())

# --------------------------
# Step 3: Group & summarize
# --------------------------
sales_by_product = df.groupby("Product")["Sales"].sum()
print("\n💰 Total Sales by Product:")
print(sales_by_product)

# --------------------------
# Step 4: Filtering examples
# --------------------------
high_sales = df[df["Sales"] > 300]
print("\n🔥 Sales > 300:")
print(high_sales)

# --------------------------
# Step 5: Visualization
# --------------------------
# Bar chart
plt.figure(figsize=(6,4))
sales_by_product.plot(kind="bar", color="skyblue")
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sales_by_product.png")
plt.show()

# Line chart of sales over time
plt.figure(figsize=(6,4))
plt.plot(df["Date"], df["Sales"], marker="o", color="green")
plt.title("Sales Over Time")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("sales_over_time.png")
plt.show()

print("\n✅ Analysis complete! Charts saved as 'sales_by_product.png' and 'sales_over_time.png'")
