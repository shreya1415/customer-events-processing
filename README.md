# Customer Events Processing System

## Overview
This project implements a simple customer events data pipeline.  
It reads raw customer event data from a CSV file, validates and processes each record
and stores the cleaned data in a SQLite database for further analysis.

The project is designed to demonstrate basic ETL concepts and SQL-based analysis.

---

## Input Data
The input data is provided as a CSV file containing customer activity details.

Fields include:
- customer_id
- event_type (login, purchase, cancel)
- event_date
- plan
- region
- churn_flag

---

## Data Validation and Processing
- Each record is validated for required fields, event type and date format
- Business logic is applied during processing
- Customers with a `cancel` event are marked as churned
- Invalid records are separated from valid ones

---

## Data Storage
- Processed records are stored in a SQLite database
- A unique constraint is used to prevent duplicate entries
- Data is inserted using parameterized SQL queries

---

## Analysis
The stored data can be analyzed using SQL queries, such as:
- Total number of customer events
- Number of churned customers
- Churn percentage
- Churn by plan or region

All analysis is performed using SQL on the SQLite database.

---

## Technologies Used
- Python
- SQLite
- SQL
- Git

---

## How to Run
```bash
python src/main.py

Notes

This project focuses on clarity, correctness and practical data handling
rather than building a large-scale system.


