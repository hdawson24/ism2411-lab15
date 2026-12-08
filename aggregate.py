import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv")

revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()

revenue_by_region = revenue_by_region.sort_values(
    by="revenue", ascending=False
)

print(revenue_by_region)

top_region = revenue_by_region.iloc[0]

print(
    f"Top region: {top_region['region']} "
    f"with ${top_region['revenue']:,.2f} in revenue."
)

print("--- Exercise 1 ---")


plt.figure(figsize=(10,6))

sns.barplot (
    revenue_by_region["region"],
    revenue_by_region["revenue"],
    color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()



df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()

print("--- Exercise 2 ---")


plt.figure(figsize=(10,6))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o")

plt.xticks(range(1,13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_revenue = monthly_revenue.mean()
percentage_above_average = ((peak_revenue - average_revenue) / average_revenue) * 100

import calendar

print(
    f"Peak month: {calendar.month_name[peak_month]} "
    f"which is {percentage_above_average:.2f}% above average."
)

print("--- Exercise 3 ---")


plt.figure(figsize=(10,6))
plt.hist(df["revenue"], bins=20, color="skyblue", edgecolor="black")

plt.title("Distribution of Order Sizes")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())

if df["revenue"].skew() > 0:
    print("The distribution is right-skewed. The median is more representative because unusually large orders pull the mean upwards.")
elif df["revenue"].skew() < 0:
    print("The distribution is left-skewed. The median is less affected by unusually small orders.")
else:
    print("The distribution is approximately symmetric.")


print("--- Exercise 4 ---")

# A bar chart is appropriate because it comopares revenue across product categories.

revenue_by_product = df.groupby("product")["revenue"].sum().reset_index()
revenue_by_product = revenue_by_product.sort_values(by="revenue", ascending=False)

plt.figure(figsize=(10,6))
plt.bar(revenue_by_product["product"], revenue_by_product["revenue"], color="lightgreen")

plt.title("Total Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()


print("--- Exercise 5 ---")

import seaborn as sns

plt.figure(figsize=(10,6))
sns.barplot(
    data=revenue_by_region,
    x="region",
    y="revenue",
    color="steelblue"
)

plt.title("Revenue by Region - Seaborn")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q5_revenue_by_region_seaborn.png")
plt.show()


# Seaborn provides a cleaner plotting interface and better aesthetics by default. It also integrates well with pandas DataFrames, making it easier to create complex visualizations with less code.


print(" --- Exercise 6 ---")

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count"),
).reset_index()

region_summary["average_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]

print(region_summary)

# The region with the most orders and highest average order value can be identified by sorting the DataFrame accordingly. This information can help in making strategic decisions regarding marketing and sales efforts in different regions.

print("Most orders:", region_summary.loc[region_summary["order_count"].idxmax(), "region"])
print("Highest average order value:", region_summary.loc[region_summary["average_order_value"].idxmax(), "region"])
