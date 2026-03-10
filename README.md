# Customer Order Analytics & Loyalty Classification Engine

## Overview
This project implements a Customer Order Analytics Engine that processes customer and order datasets to analyze purchasing behavior and classify customers into loyalty segments.

The system reads customer and order data, applies validation rules, calculates purchase metrics, and generates analytical reports. Logging and unit tests are included to ensure reliability and maintainability.

---

## Features

- Load customer and order datasets
- Validate and filter order data
- Aggregate order metrics per customer
- Classify customers into loyalty segments
- Determine customer activity status
- Handle invalid records safely
- Generate analytics output files
- Implement logging for system monitoring
- Unit testing for core logic

---


## Input Data

### customers.csv

Columns:

- customer_id
- customer_name
- email
- status (ACTIVE / INACTIVE)
- signup_date

### orders.csv

Columns:

- order_id
- customer_id
- order_date
- order_amount
- order_status (DELIVERED / CANCELLED / RETURNED)

---

## Processing Rules

### Order Filtering

The system processes orders using the following rules:

- Only orders from **May 2024** are considered
- Orders with **invalid dates are ignored**
- Orders with **negative amounts are ignored**
- Only **DELIVERED** orders contribute to revenue

---

## Aggregation Rules

For each customer, the system calculates:

- total_orders
- total_spent
- average_order_value

Customers with **no valid orders must still appear in the output.**

---

## Loyalty Classification

Customers are classified based on their total spending:

| Total Spent | Loyalty Segment |
|-------------|----------------|
| ≥ 10000 | PLATINUM |
| ≥ 5000 | GOLD |
| ≥ 1000 | SILVER |
| < 1000 | BRONZE |

---

## Customer Activity Status

| Condition | Status |
|-----------|--------|
| ACTIVE customer with orders | ACTIVE_CUSTOMER |
| ACTIVE customer with zero orders | INACTIVE_CUSTOMER |
| INACTIVE customer | INACTIVE_CUSTOMER |

---

## Output Files

### 1. customer_loyalty_report.csv

Columns:

- customer_id
- customer_name
- total_orders
- total_spent
- average_order_value
- loyalty_segment
- customer_activity_status

---

### 2. analytics_summary.json

Metrics included:

- total_customers
- active_customers
- inactive_customers
- platinum_customers
- gold_customers
- silver_customers
- bronze_customers
- total_revenue

---

## Logging

System logs are stored in:

```
logs/analytics.log
```

Logging records include:

- Invalid records skipped
- Unknown customer IDs
- Processing completion messages

---

## Running the Application

Run the analytics pipeline using:

```
python src/main.py
```


## Running Unit Tests

Execute unit tests using:

```
python -m unittest discover -v
```

## Test Coverage

To measure coverage:

```
coverage run -m unittest discover
coverage report
```

Minimum required coverage: **80%**

---

## Technologies Used

- Python
- Pandas
- Logging
- Unittest

---
