import pandas as pd
import logging

def process_orders(customers, orders):

    orders['order_date'] = pd.to_datetime(orders['order_date'], errors='coerce')

    # Filter May 2024
    orders = orders[
        (orders['order_date'].dt.month == 5) &
        (orders['order_date'].dt.year == 2024)
    ]

    #Unknown customer IDs logged
    valid_customer_ids = set(customers["customer_id"])

    for cid in orders["customer_id"]:
        if cid not in valid_customer_ids:
            logging.warning(f"Unknown customer_id found in orders: {cid}")

    # Remove invalid rows
    orders = orders.dropna(subset=['order_date'])

    orders = orders[orders['order_amount'] >= 0]

    # Revenue only for delivered
    delivered = orders[orders['order_status'] == "DELIVERED"]

    agg = delivered.groupby('customer_id').agg(
        total_orders=('order_id', 'count'),
        total_spent=('order_amount', 'sum'),
        average_order_value=('order_amount', 'mean')
    ).reset_index()

    # Merge with customers
    result = customers.merge(agg, on='customer_id', how='left')

    result['total_orders'] = result['total_orders'].fillna(0).astype(int)
    result['total_spent'] = result['total_spent'].fillna(0)
    result['average_order_value'] = result['average_order_value'].fillna(0)

    return result