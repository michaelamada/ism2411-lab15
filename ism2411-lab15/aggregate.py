import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# SETUP & DATA LOADING

df = pd.read_csv("data/clean_sales.csv")
print("Columns in dataset:", df.columns.tolist())
print(df.head(), "\n")



# Q1: Revenue by Region (Exercises 1 & 5 — Seaborn Bar Chart)
# Business Question: Which sales region generates the highest total revenue?

q1_df = df.groupby("region")["revenue"].sum().reset_index()
q1_df = q1_df.sort_values(by="revenue", ascending=False)
print("--- Q1: Total Revenue by Region ---")
print(q1_df, "\n")

plt.figure(figsize=(8, 5))
sns.barplot(
    data=q1_df,
    x="region",
    y="revenue",
    hue="region",
    palette="Blues_d",
    legend=False
)
plt.title("Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region", fontsize=12)
plt.ylabel("Total Revenue ($)", fontsize=12)
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=300)
plt.close()

# Exercise 1 Finding:
# The South region generated the highest total revenue at $596,255.96.

# Exercise 5 Observation:
# Compared to raw Matplotlib, Seaborn applies cleaner default styling and color
# palettes automatically while mapping DataFrame columns directly via x and y.



# Q2: Monthly Revenue Trend (Exercise 2)
# Business Question: How does total revenue fluctuate across all 12 months?

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

q2_df = df.groupby("month")["revenue"].sum().reset_index()
avg_monthly = q2_df["revenue"].mean()
peak_row = q2_df.loc[q2_df["revenue"].idxmax()]
pct_above_avg = ((peak_row["revenue"] - avg_monthly) / avg_monthly) * 100

print("--- Q2: Monthly Revenue Trend ---")
print(q2_df)
print(f"Peak Month: {int(peak_row['month'])} | Revenue: ${peak_row['revenue']:,.2f} | {pct_above_avg:.1f}% above average\n")

plt.figure(figsize=(10, 5))
plt.plot(
    q2_df["month"],
    q2_df["revenue"],
    marker="o",
    linestyle="-",
    color="#1f77b4",
    linewidth=2
)
plt.title("Monthly Revenue Trend (All 12 Months)", fontsize=14, fontweight="bold")
plt.xlabel("Month", fontsize=12)
plt.ylabel("Total Revenue ($)", fontsize=12)
plt.xticks(range(1, 13))
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=300)
plt.close()

# Exercise 2 Finding:
# Month 12 (December) was the peak revenue month at $199,684.11, which is 26.5% above the monthly average.



# Q3: Order Size Distribution (Exercise 3)
# Business Question: What is the typical order size, and how skewed is revenue per order?

mean_rev = df["revenue"].mean()
median_rev = df["revenue"].median()

print("--- Q3: Order Size Stats ---")
print(f"Mean Order Size:   ${mean_rev:,.2f}")
print(f"Median Order Size: ${median_rev:,.2f}\n")

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#4c72b0", edgecolor="black", alpha=0.85)
plt.axvline(mean_rev, color="red", linestyle="--", linewidth=1.5, label=f"Mean (${mean_rev:,.2f})")
plt.axvline(median_rev, color="green", linestyle="-", linewidth=1.5, label=f"Median (${median_rev:,.2f})")
plt.title("Distribution of Order Sizes (Revenue per Order)", fontsize=14, fontweight="bold")
plt.xlabel("Order Revenue ($)", fontsize=12)
plt.ylabel("Number of Orders (Frequency)", fontsize=12)
plt.legend()
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=300)
plt.close()

# Exercise 3 Finding:
# The distribution is right-skewed (mean is $409.20 vs. median of $144.00), meaning a business
# analyst should use the median to represent a typical order without distortion from large outliers.



# Q4: Custom Business Question — Revenue by Product Category (Exercise 4)
# Business Question: Which product category generates the highest total revenue?

q4_df = df.groupby("product_category")["revenue"].sum().reset_index()
q4_df = q4_df.sort_values(by="revenue", ascending=True)

# Chart Type Justification:
# A horizontal bar chart compares discrete product categories cleanly and prevents
# category names on the axis from overlapping.

plt.figure(figsize=(8, 5))
plt.barh(q4_df["product_category"], q4_df["revenue"], color="#2e8b57")
plt.title("Total Revenue by Product Category", fontsize=14, fontweight="bold")
plt.xlabel("Total Revenue ($)", fontsize=12)
plt.ylabel("Product Category", fontsize=12)
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=300)
plt.close()



# EXERCISE 6: Multiple Aggregations by Region (.agg)

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()

region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]
print("--- Exercise 6: Region Summary ---")
print(region_summary, "\n")

# Exercise 6 Answers:
# Most orders: South (1,439 orders)
# Highest average order value: North ($452.25 per order)



# SELF-ASSESSMENT REFLECTION

# 1. 10-Second Chart Clarity:
#    Yes—each chart uses a descriptive title, labeled axes, and clear visual markers
#    (such as mean/median vertical lines on the histogram and markers on all 12 months)
#    so a new reader can immediately spot the top region, peak month, and distribution skew.
#
# 2. Findings With Context:
#    - Q1: The South region drove $596,255.96 in revenue, which is 28.3% above the regional average ($464,759.23).
#    - Q2: Month 12 (December) generated $199,684.11 in revenue, which is 26.5% above the monthly average ($157,883.43).
#    - Q3: Individual orders had a median revenue of $144.00 compared to a mean of $409.20,
#          showing that high-value orders pull the average 184.2% above the median.
#
# 3. Capstone Dress Rehearsal Notes:
#    Checking exact column names (such as product_category vs. category), parsing date
#    columns before extracting months, and ensuring the output folder exists before
#    calling savefig() are key habits to carry into the Module 16 Capstone project.