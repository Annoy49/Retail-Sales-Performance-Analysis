import pandas as pd
import matplotlib.pyplot as plt

# -------------------------
# 1. Load Dataset
# -------------------------
df = pd.read_csv("data/SuperStoreOrders.csv")   # Change the path if needed

# -------------------------
# 2. Data Cleaning
# -------------------------

# Convert date columns
df["order_date"] = pd.to_datetime(
    df["order_date"],
    dayfirst=True,
    format="mixed"
)

df["ship_date"] = pd.to_datetime(
    df["ship_date"],
    dayfirst=True,
    format="mixed"
)

# Clean sales column
df["sales"] = df["sales"].str.replace(",", "", regex=False)
df["sales"] = pd.to_numeric(df["sales"])

# -------------------------
# 3. Check Data Types
# -------------------------
print(df.info())

# -------------------------
# 4. Sales & Profit by Category
# -------------------------
category_summary = df.groupby("category").agg({
    "sales": "sum",
    "profit": "sum"
})

category_summary = category_summary.sort_values(
    by="sales",
    ascending=False
)

print(category_summary)


# -------------------------
# Sales & Profit Analysis
# -------------------------

# Sales Chart
plt.figure(figsize=(8,5))
plt.bar(category_summary.index, category_summary["sales"])
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.savefig("charts/sales_by_category.png", dpi=300)
plt.show()

# Profit Chart
plt.figure(figsize=(8,5))
plt.bar(category_summary.index, category_summary["profit"])
plt.title("Total Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.savefig("charts/profit _by_category.png", dpi=300)
plt.show()

discount_summary = df.groupby("category").agg({
    "discount": "mean",
    "profit": "mean"
})


# ==========================
# DISCOUNT ANALYSIS
# ==========================

print("\nAVERAGE DISCOUNT AND PROFIT")
print(discount_summary)

# ==========================
# Discount vs Profit
# ==========================

plt.figure(figsize=(8,5))

plt.scatter(df["discount"], df["profit"], alpha=0.3)

plt.title("Discount vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit")

plt.savefig("charts/discount_vs_profit.png", dpi=300)
plt.show()

furniture_discount = df[df["category"] == "Furniture"]

print("\nFURNITURE DISCOUNT")
print(furniture_discount["discount"].describe())

# Average profit for Furniture by discount

furniture_analysis = (
    df[df["category"] == "Furniture"]
    .groupby("discount")["profit"]
    .mean()
)

print("\nFURNITURE: AVERAGE PROFIT BY DISCOUNT")
print(furniture_analysis)

plt.figure(figsize=(10,5))

plt.plot(
    furniture_analysis.index,
    furniture_analysis.values,
    marker="o"
)

plt.title("Furniture: Average Profit by Discount")
plt.xlabel("Discount")
plt.ylabel("Average Profit")
plt.grid()

plt.savefig("charts/furniture_discount_profit.png", dpi=300)
plt.show()

# ==========================
# Sales & Profit by Region
# ==========================

region_summary = df.groupby("region").agg({
    "sales": "sum",
    "profit": "sum"
})

region_summary = region_summary.sort_values(
    by="sales",
    ascending=False
)

print("\nSALES AND PROFIT BY REGION")
print(region_summary)

plt.figure(figsize=(12,6))

plt.bar(region_summary.index, region_summary["sales"])

plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.xticks(rotation=45)

plt.savefig("charts/sales_by_region.png", dpi=300)

plt.show()


plt.figure(figsize=(12,6))

plt.bar(region_summary.index, region_summary["profit"])

plt.title("Total Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")

plt.xticks(rotation=45)

plt.savefig("charts/profit_by_region.png", dpi=300)

plt.show()

# ==========================
# Top 10 Products by Sales
# ==========================

top_products = (
    df.groupby("product_name")
      .agg({
          "sales": "sum",
          "profit": "sum"
      })
      .sort_values(by="sales", ascending=False)
      .head(10)
)

print("\nTOP 10 PRODUCTS")
print(top_products)     

plt.figure(figsize=(12,6))

plt.bar(top_products.index, top_products["sales"])

plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig("charts/top_products_sales.png", dpi=300)

plt.show()

# ==========================
# Monthly Sales Trend
# ==========================

df["month"] = df["order_date"].dt.month_name()

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_sales = (
    df.groupby("month")
      .agg({
          "sales": "sum",
          "profit": "sum"
      })
      .reindex(month_order)
)

print("\nMONTHLY SALES & PROFIT")
print(monthly_sales)

plt.figure(figsize=(12,5))

plt.plot(
    monthly_sales.index,
    monthly_sales["sales"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.xticks(rotation=45)
plt.grid()

plt.tight_layout()

plt.savefig("charts/monthly_sales.png", dpi=300)

plt.show()


plt.figure(figsize=(12,5))

plt.plot(
    monthly_sales.index,
    monthly_sales["profit"],
    marker="o"
)

plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Profit")

plt.xticks(rotation=45)
plt.grid()

plt.tight_layout()

plt.savefig("charts/monthly_profit.png", dpi=300)

plt.show()


# ==========================
# Customer Segment Analysis
# ==========================

segment_summary = (
    df.groupby("segment")
      .agg({
          "sales": "sum",
          "profit": "sum"
      })
      .sort_values(by="sales", ascending=False)
)

print("\nSALES & PROFIT BY CUSTOMER SEGMENT")
print(segment_summary)

# ==========================
# Shipping Mode Analysis
# ==========================

shipping_summary = (
    df.groupby("ship_mode")
      .agg({
          "sales": "sum",
          "profit": "sum"
      })
      .sort_values(by="sales", ascending=False)
)

print("\nSALES & PROFIT BY SHIPPING MODE")
print(shipping_summary)

plt.figure(figsize=(8,5))

plt.bar(shipping_summary.index, shipping_summary["sales"])

plt.title("Sales by Shipping Mode")
plt.xlabel("Shipping Mode")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig("charts/sales_by_shipping_mode.png", dpi=300)

plt.show()


plt.figure(figsize=(8,5))

plt.bar(shipping_summary.index, shipping_summary["profit"])

plt.title("Profit by Shipping Mode")
plt.xlabel("Shipping Mode")
plt.ylabel("Profit")

plt.tight_layout()

plt.savefig("charts/profit_by_shipping_mode.png", dpi=300)

plt.show()

# ==========================
# Top 10 Customers
# ==========================

top_customers = (
    df.groupby("customer_name")
      .agg({
          "sales": "sum",
          "profit": "sum"
      })
      .sort_values(by="sales", ascending=False)
      .head(10)
)

print("\nTOP 10 CUSTOMERS")
print(top_customers)

plt.figure(figsize=(12,6))

plt.bar(top_customers.index, top_customers["sales"])

plt.title("Top 10 Customers by Sales")
plt.xlabel("Customer")
plt.ylabel("Sales")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig("charts/top_customers_sales.png", dpi=300)

plt.show()


plt.figure(figsize=(12,6))

plt.bar(top_customers.index, top_customers["profit"])

plt.title("Top 10 Customers by Profit")
plt.xlabel("Customer")
plt.ylabel("Profit")

plt.xticks(rotation=90)

plt.tight_layout()

plt.savefig("charts/top_customers_profit.png", dpi=300)

plt.show()


# ==========================
# Save Clean Dataset
# ==========================

df.to_csv("cleaned_superstore.csv", index=False)

print("\nCleaned dataset saved successfully!")