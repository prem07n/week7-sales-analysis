Sales Data Analysis Dashboard
Project Overview

This project is a simple sales data analysis system built using Python and pandas. The goal of the project is to load sales data from a CSV file, clean the data, analyze it, and generate useful business insights such as total sales, top categories, and monthly trends.

The project simulates how a company might analyze its sales performance to make better decisions.

What This Project Does

Loads sales data from a CSV file

Cleans missing values and duplicate records

Calculates total sales and average order value

Finds top-selling categories and products

Analyzes monthly sales trends

Generates charts for better understanding

Exports reports to Excel

Technologies Used

Python

pandas

numpy

matplotlib

openpyxl

Project Structure
week7-sales-analysis/
│
├── sales_analyzer/
├── data/
│   ├── raw/
│   ├── processed/
│   └── reports/
├── generate_data.py
├── main.py
└── requirements.txt
How to Run

Install required libraries:

pip install -r requirements.txt

Generate sample sales data:

python generate_data.py

Run the analysis:

python main.py
Key Output

The program generates:

Total Sales

Average Order Value

Monthly Sales Trend

Category-wise Sales

Sales Charts

Excel Report

What I Learned

Through this project, I improved my understanding of:

Working with pandas DataFrames

Cleaning and transforming real-world data

Using groupby and aggregation

Creating visualizations

Generating reports from data
