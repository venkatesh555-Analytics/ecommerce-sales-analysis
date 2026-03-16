# ecommerce-sales-analysis
A data analysis project using Python, Pandas, Seaborn, and Matplotlib to analyze the Online Retail Dataset, exploring sales trends, customer spending patterns, and product performance.
Project Overview

This project analyzes an e-commerce transaction dataset to uncover business insights, sales trends, customer behavior, and product performance.

The analysis was performed using Python with libraries like Pandas, Seaborn, and Matplotlib to perform data cleaning, feature engineering, exploratory data analysis, and visualization.

The goal of this project is to simulate a real-world data analyst workflow and derive insights that can support business decision-making.

🗂 Dataset

Dataset used:

Online Retail Dataset

The dataset contains 540,000+ online retail transactions from a UK-based online store between 2010 and 2011.

Key Columns
Column	Description
InvoiceNo	Unique invoice number
StockCode	Product code
Description	Product name
Quantity	Number of items purchased
InvoiceDate	Date and time of purchase
UnitPrice	Price per unit
CustomerID	Unique customer identifier
Country	Customer country
🧹 Data Cleaning

Before performing analysis, the following preprocessing steps were applied:

Removed missing customer IDs

Removed negative quantities (returns)

Converted date columns to datetime

Created a Revenue column

Extracted Month and Day features

Example:

Revenue = Quantity × UnitPrice
📊 Business Questions Answered

This project answers 10 real business questions commonly explored by data analysts:

1️⃣ What are the top selling products?
2️⃣ Which countries generate the most revenue?
3️⃣ What is the monthly sales trend?
4️⃣ Who are the top spending customers?
5️⃣ Which invoices generate the highest revenue?
6️⃣ What day of the week generates the most sales?
7️⃣ What is the distribution of order quantities?
8️⃣ What is the average order value?
9️⃣ Which products generate the most revenue?
🔟 How does revenue vary by country and month?

📈 Key Visualizations

The analysis produces the following visualizations:

Top selling products

Revenue by country

Monthly revenue trend

Top customers by spending

Top invoices by revenue

Sales by day of week

Order quantity distribution

Average order value distribution

Revenue by product

Country-month revenue heatmap
Example output:

charts/
 ├── top_products.png
 ├── monthly_sales.png
 ├── country_sales.png
 ├── average_order_value.png
 └── country_heatmap.png
🛠 Tools & Technologies
Tool	Purpose
Python	Data analysis
Pandas	Data manipulation
Seaborn	Data visualization
Matplotlib	Chart creation
Visual Studio Code	Development environment
📊 Example Insights

Some key findings from the analysis:

• Certain gift items and decorative products dominate sales volume
• The United Kingdom generates the majority of revenue
• Sales increase significantly during holiday seasons
• A small group of repeat customers contributes a large portion of revenue

These insights demonstrate typical e-commerce sales patterns.

🚀 How to Run the Project

1️⃣ Clone the repository

git clone https://github.com/yourusername/ecommerce-sales-analysis

2️⃣ Install required libraries

pip install pandas matplotlib seaborn

3️⃣ Run the analysis

python analysis.py

Charts will be saved automatically in the charts folder.

📌 Skills Demonstrated

This project demonstrates key Data Analyst skills:

✔ Data Cleaning
✔ Exploratory Data Analysis
✔ Feature Engineering
✔ Data Visualization
✔ Business Insight Generation

👤 Author

Venkatesh

Data Analyst | Data Visualizer

Skills:

Python

SQL

Power BI

Data Analysis

⭐ If you found this project useful

Please consider starring the repository ⭐ on GitHub.
