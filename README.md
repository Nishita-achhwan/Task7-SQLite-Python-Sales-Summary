# Task 7 - Basic Sales Summary Using SQLite and Python

## Objective

Use SQL queries inside Python to retrieve sales information from a SQLite database and visualize the results using a simple bar chart.

## Tools Used

- Python
- SQLite3
- Pandas
- Matplotlib
- VS Code

## Dataset

Sales Data Sample stored in a SQLite database (`sales_analysis.db`).

## SQL Queries Used

### Query 1: Revenue by Product Line

```sql
SELECT
    productline AS product,
    SUM(quantityordered) AS total_qty,
    ROUND(SUM(sales),2) AS revenue
FROM sales
GROUP BY productline
ORDER BY revenue DESC;
```

### Query 2: Top 10 Countries by Revenue

```sql
SELECT
    country,
    ROUND(SUM(sales),2) AS revenue
FROM sales
GROUP BY country
ORDER BY revenue DESC
LIMIT 10;
```

## Analysis Performed

- Connected Python to SQLite database using sqlite3.
- Executed SQL queries from within Python.
- Loaded query results into Pandas DataFrames.
- Displayed sales summaries using print statements.
- Calculated total quantity sold and revenue.
- Analyzed revenue by product line and country.
- Created a bar chart to visualize revenue by product line.
- Saved the chart as an image file.

## Files Included

- task7_sales_summary.py
- sales_analysis.db
- sales_chart.png
- screenshot.png
- README.md

## Key Findings

- Classic Cars generated the highest revenue among product lines.
- Revenue distribution varied across different product categories.
- A few countries contributed the majority of overall sales revenue.
- SQL and Python can be combined effectively for business analysis and reporting.

## Outcome

Successfully connected Python to a SQLite database, executed SQL aggregation queries, summarized sales performance, and visualized business insights using a bar chart.