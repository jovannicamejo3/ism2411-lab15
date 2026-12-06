# Self-Assessment
# 1.
# I think someone could get the key finding from Q1, Q2, and Q4 in 10 seconds because the bars are sorted and the titles say what the chart is about.
# Q3 is the hardest one to read fast, because a histogram doesn't say "most orders are small" unless you already know how to read one.
# To fix that I put the median and mean right in the title of Q3 and drew lines for them, so the skew is obvious without any explaining.
# 2.
# Q1: The South region drove $575,322.98 in revenue, which is 29.0% above the regional average of $445,923.71.
# Q2: December was the peak month with $198,798.23 in revenue, which is 31.2% above the monthly average of $151,510.77.
# Q3: The median order was $143.00 while the mean order was $388.99, so the mean is about 2.7 times the median because a few big orders pull it up.
# 3.
# The hardest part was getting all 12 months to show on the x-axis, because matplotlib skips some tick labels unless you set them with `plt.xticks`.
# It was also unclear at first whether rows with a missing `region` should count, but `groupby` leaves them out on its own, so Q1 only covers orders with a known region.
# For the capstone I want to work out the percentage-above-average math before I make the charts so the sentences are quicker to write.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])

#Exercise 1
# Business question: Which region brings in the most revenue?
region_revenue = df.groupby('region')['revenue'].sum().reset_index()
region_revenue = region_revenue.sort_values('revenue', ascending=False)
print(region_revenue)

plt.figure(figsize=(8, 5))
plt.bar(region_revenue['region'], region_revenue['revenue'], color=['#1f4e79', '#2e75b6', '#5b9bd5', '#9dc3e6'])
plt.title('Total Revenue by Region (2025)')
plt.xlabel('Region')
plt.ylabel('Total Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q1_revenue_by_region.png')
plt.close()
# The South is the top region with $575,322.98 in total revenue.

#Exercise 2
# Business question: Which month of the year brings in the most revenue?
df['month'] = df['order_date'].dt.month
monthly_revenue = df.groupby('month')['revenue'].sum().reset_index()
print(monthly_revenue)

plt.figure(figsize=(9, 5))
plt.plot(monthly_revenue['month'], monthly_revenue['revenue'], marker='o', color='#2e75b6')
plt.title('Monthly Revenue Trend (2025)')
plt.xlabel('Month')
plt.ylabel('Total Revenue ($)')
plt.xticks(range(1, 13), ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
plt.tight_layout()
plt.savefig('charts/q2_monthly_trend.png')
plt.close()

peak = monthly_revenue.loc[monthly_revenue['revenue'].idxmax()]
pct_above = (peak['revenue'] - monthly_revenue['revenue'].mean()) / monthly_revenue['revenue'].mean() * 100
print(peak, round(pct_above, 1))
# December is the peak month with $198,798.23 in revenue, which is 31.2% above the monthly average.

#Exercise 3
# Business question: How big is a typical order, and do a few large orders change the picture?
plt.figure(figsize=(8, 5))
plt.hist(df['revenue'], bins=20, color='#5b9bd5', edgecolor='white')
plt.title('Distribution of Order Size')
plt.xlabel('Order Revenue ($)')
plt.ylabel('Number of Orders')
plt.tight_layout()
plt.savefig('charts/q3_order_distribution.png')
plt.close()

print('Median order size:', round(df['revenue'].median(), 2))
print('Mean order size:', round(df['revenue'].mean(), 2))
# The distribution is right-skewed, since the mean ($388.99) is much higher than the median ($143.00), so a business analyst should use the median to describe a typical order because the mean gets pulled up by a few large orders.

#Exercise 4
# Business question: Which product categories drive the most revenue, and how much do the top ones carry the business?
# I used a horizontal bar chart because it compares totals across categories, the long category names are easier to read on the side, and sorting it shows the ranking right away.
category_revenue = df.groupby('product_category')['revenue'].sum().sort_values()
print(category_revenue)

plt.figure(figsize=(9, 5))
plt.barh(category_revenue.index, category_revenue.values, color='#2e75b6')
plt.title('Total Revenue by Product Category (2025)')
plt.xlabel('Total Revenue ($)')
plt.ylabel('Product Category')
plt.tight_layout()
plt.savefig('charts/q4_custom.png')
plt.close()

top_two_share = category_revenue.tail(2).sum() / category_revenue.sum() * 100
print(round(top_two_share, 1))
# Electronics and Furniture bring in 52.9% of all revenue, so a manager should make sure those two categories stay in stock and get the most attention.

#Exercise 5
# Business question: How big is a typical order? (Seaborn version of Q3, which replaces the matplotlib chart)
plt.figure(figsize=(8, 5))
sns.histplot(df['revenue'], bins=20, color='#5b9bd5')
plt.axvline(df['revenue'].median(), color='green', linestyle='--', label='Median ($143.00)')
plt.axvline(df['revenue'].mean(), color='red', linestyle='--', label='Mean ($388.99)')
plt.title('Distribution of Order Size: Median \\$143 vs Mean \\$389')
plt.xlabel('Order Revenue ($)')
plt.ylabel('Number of Orders')
plt.legend()
plt.tight_layout()
plt.savefig('charts/q3_order_distribution.png')
plt.close()
# One difference I noticed is that `sns.histplot` gives the bars edges and a cleaner look on its own, while with matplotlib I had to add `edgecolor` myself to tell the bars apart.

#Exercise 6
region_summary = df.groupby('region').agg(total_revenue=('revenue', 'sum'), order_count=('order_id', 'count'))
region_summary['avg_order_value'] = region_summary['total_revenue'] / region_summary['order_count']
print(region_summary)
# The South has the most orders with 1,457.
# The North has the highest average order value at $423.03, even though it has fewer orders than the South and West.
