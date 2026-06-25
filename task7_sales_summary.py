import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("sales_analysis.db")

# Query 1: Revenue by Product Line
query1 = """
SELECT
    productline AS product,
    SUM(quantityordered) AS total_qty,
    ROUND(SUM(sales),2) AS revenue
FROM sales
GROUP BY productline
ORDER BY revenue DESC;
"""

# Query 2: Revenue by Country
query2 = """
SELECT
    country,
    ROUND(SUM(sales),2) AS revenue
FROM sales
GROUP BY country
ORDER BY revenue DESC
LIMIT 10;
"""

df1 = pd.read_sql_query(query1, conn)
df2 = pd.read_sql_query(query2, conn)

print("=== Revenue by Product Line ===")
print(df1)

print("\n=== Top 10 Countries by Revenue ===")
print(df2)

plt.figure(figsize=(8,5))
plt.bar(df1["product"], df1["revenue"])

plt.title("Revenue by Product Line")
plt.xlabel("Product Line")
plt.ylabel("Revenue")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("sales_chart.png")

plt.show()

conn.close()