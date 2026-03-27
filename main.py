import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv('data/sales.csv')

# Convert date
df['OrderDate'] = pd.to_datetime(df['OrderDate'])

# Remove duplicates (if any)
df = df.drop_duplicates()

# Check nulls
print("Missing values:\n", df.isnull().sum())

# ----- ANALYSIS -----

# Total Sales
total_sales = df['Sales'].sum()
print("\nTotal Sales:", total_sales)

# Sales by Region
sales_by_region = df.groupby('Region')['Sales'].sum()
print("\nSales by Region:\n", sales_by_region)

# Top Products
top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(3)
print("\nTop Products:\n", top_products)


# Bar plot
sns.barplot(x=sales_by_region.index, y=sales_by_region.values)
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()