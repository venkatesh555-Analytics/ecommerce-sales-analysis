import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ===============================
# Chart Style (Premium Look)
# ===============================
sns.set_theme(style="whitegrid", palette="deep")
plt.rcParams["figure.figsize"] = (12,6)

# ===============================
# Load Dataset
# ===============================
df = pd.read_csv("online_retail.csv", encoding="ISO-8859-1")

# ===============================
# Data Cleaning
# ===============================
df.dropna(subset=["CustomerID"], inplace=True)
df = df[df["Quantity"] > 0]

df["Revenue"] = df["Quantity"] * df["UnitPrice"]
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Month"] = df["InvoiceDate"].dt.to_period("M")
df["Day"] = df["InvoiceDate"].dt.day_name()

# ===============================
# 1 Top Selling Products
# ===============================
top_products = df.groupby("Description")["Quantity"].sum().sort_values(ascending=False).head(10)

plt.figure()
sns.barplot(x=top_products.values, y=top_products.index)

plt.title("Top 10 Best Selling Products")
plt.xlabel("Quantity Sold")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("top_products.png", dpi=300)
plt.close()

# ===============================
# 2 Revenue by Country
# ===============================
country_sales = df.groupby("Country")["Revenue"].sum().sort_values(ascending=False).head(10)

plt.figure()
sns.barplot(x=country_sales.values, y=country_sales.index)

plt.title("Top Countries by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig("country_sales.png", dpi=300)
plt.close()

# ===============================
# 3 Monthly Sales Trend
# ===============================
monthly_sales = df.groupby("Month")["Revenue"].sum()

plt.figure()
sns.lineplot(x=monthly_sales.index.astype(str), y=monthly_sales.values, marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_sales.png", dpi=300)
plt.close()

# ===============================
# 4 Top Customers
# ===============================
top_customers = df.groupby("CustomerID")["Revenue"].sum().sort_values(ascending=False).head(10)

plt.figure()
sns.barplot(x=top_customers.values, y=top_customers.index)

plt.title("Top Customers by Spending")
plt.xlabel("Revenue")
plt.ylabel("Customer ID")
plt.tight_layout()
plt.savefig("top_customers.png", dpi=300)
plt.close()

# ===============================
# 5 Top Invoices
# ===============================
top_invoices = df.groupby("InvoiceNo")["Revenue"].sum().sort_values(ascending=False).head(10)

plt.figure()
sns.barplot(x=top_invoices.values, y=top_invoices.index)

plt.title("Top Invoices by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Invoice Number")
plt.tight_layout()
plt.savefig("top_invoices.png", dpi=300)
plt.close()

# ===============================
# 6 Sales by Day
# ===============================
sales_day = df.groupby("Day")["Revenue"].sum()

plt.figure()
sns.barplot(x=sales_day.index, y=sales_day.values)

plt.title("Sales by Day of Week")
plt.xlabel("Day")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("sales_day.png", dpi=300)
plt.close()

# ===============================
# 7 Quantity Distribution
# ===============================
plt.figure()
sns.histplot(df["Quantity"], bins=50)

plt.title("Order Quantity Distribution")
plt.xlabel("Quantity")
plt.tight_layout()
plt.savefig("quantity_distribution.png", dpi=300)
plt.close()

# ===============================
# 8 Average Order Value
# ===============================
order_value = df.groupby("InvoiceNo")["Revenue"].sum()
avg_order_value = order_value.mean()

plt.figure()
sns.histplot(order_value, bins=40)

plt.axvline(avg_order_value, color="red", linestyle="--", label=f"Average Order Value: {round(avg_order_value,2)}")

plt.title("Average Order Value Distribution")
plt.xlabel("Order Value")
plt.legend()
plt.tight_layout()
plt.savefig("average_order_value.png", dpi=300)
plt.close()

print("Average Order Value:", round(avg_order_value,2))

# ===============================
# 9 Revenue by Product
# ===============================
product_revenue = df.groupby("Description")["Revenue"].sum().sort_values(ascending=False).head(10)

plt.figure()
sns.barplot(x=product_revenue.values, y=product_revenue.index)

plt.title("Top Products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("product_revenue.png", dpi=300)
plt.close()

# ===============================
# 10 Country Revenue Heatmap
# ===============================
country_month = df.groupby(["Country","Month"])["Revenue"].sum().unstack().fillna(0)

plt.figure(figsize=(14,8))
sns.heatmap(country_month.head(10), cmap="viridis")

plt.title("Revenue Heatmap by Country and Month")
plt.tight_layout()
plt.savefig("country_heatmap.png", dpi=300)
plt.close()

print("Analysis complete. All premium charts saved.")