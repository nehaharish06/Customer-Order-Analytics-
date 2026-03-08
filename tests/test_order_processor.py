import unittest
import pandas as pd
from src.order_processor import process_orders


class TestOrderProcessor(unittest.TestCase):

    def test_customer_order_aggregation(self):

        customers = pd.DataFrame({
            "customer_id": [1],
            "customer_name": ["John"],
            "status": ["ACTIVE"]
        })

        orders = pd.DataFrame({
            "order_id": [1],
            "customer_id": [1],
            "order_date": ["2024-05-10"],
            "order_amount": [2000],
            "order_status": ["DELIVERED"]
        })

        result = process_orders(customers, orders)

        self.assertEqual(result.iloc[0]["total_orders"], 1)
        self.assertEqual(result.iloc[0]["total_spent"], 2000)


    def test_negative_order_amount_ignored(self):

        customers = pd.DataFrame({
            "customer_id": [1],
            "customer_name": ["John"],
            "status": ["ACTIVE"]
        })

        orders = pd.DataFrame({
            "order_id": [1],
            "customer_id": [1],
            "order_date": ["2024-05-10"],
            "order_amount": [-500],
            "order_status": ["DELIVERED"]
        })

        result = process_orders(customers, orders)

        self.assertEqual(result.iloc[0]["total_spent"], 0)