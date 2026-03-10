import unittest
import pandas as pd
from src.order_processor import process_orders
from src.loyalty_engine import classify_activity
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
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
    
    def test_unknown_customer_id_handled(self):

        customers = pd.DataFrame({
            "customer_id": [1],
            "customer_name": ["John"],
            "status": ["ACTIVE"]
        })

        orders = pd.DataFrame({
            "order_id": [1],
            "customer_id": [999],   # unknown customer
            "order_date": ["2024-05-10"],
            "order_amount": [2000],
            "order_status": ["DELIVERED"]
        })

        result = process_orders(customers, orders)

        # Only known customers should appear
        self.assertEqual(len(result), 1)

        # Unknown order should not affect known customer metrics
        self.assertEqual(result.iloc[0]["total_spent"], 0)
    
    def test_invalid_order_date_ignored(self):

        customers = pd.DataFrame({
            "customer_id": [1],
            "customer_name": ["John"],
            "status": ["ACTIVE"]
     })

        orders = pd.DataFrame({
            "order_id": [1],
            "customer_id": [1],
            "order_date": ["invalid-date"],
            "order_amount": [1000],
            "order_status": ["DELIVERED"]
        })

        result = process_orders(customers, orders)

        self.assertEqual(result.iloc[0]["total_orders"], 0)
    
    def test_cancelled_order_not_counted(self):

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
            "order_status": ["CANCELLED"]
        })

        result = process_orders(customers, orders)

        self.assertEqual(result.iloc[0]["total_spent"], 0)

    def test_returned_order_not_counted(self):

        customers = pd.DataFrame({
            "customer_id": [1],
            "customer_name": ["John"],
            "status": ["ACTIVE"]
        })

        orders = pd.DataFrame({
            "order_id": [1],
            "customer_id": [1],
            "order_date": ["2024-05-10"],
            "order_amount": [1500],
            "order_status": ["RETURNED"]
        })

        result = process_orders(customers, orders)

        self.assertEqual(result.iloc[0]["total_spent"], 0)
    def test_customer_with_no_orders(self):

        customers = pd.DataFrame({
            "customer_id": [1],
            "customer_name": ["John"],
            "status": ["ACTIVE"]
        })

        orders = pd.DataFrame({
            "order_id": pd.Series(dtype="int"),
            "customer_id": pd.Series(dtype="int"),
            "order_date": pd.Series(dtype="str"),
            "order_amount": pd.Series(dtype="float"),
            "order_status": pd.Series(dtype="str")
        })

        result = process_orders(customers, orders)

        self.assertEqual(result.iloc[0]["total_orders"], 0)
        self.assertEqual(result.iloc[0]["total_spent"], 0)

    def test_active_customer_without_orders(self):

        status = "ACTIVE"
        total_orders = 0

        result = classify_activity(status, total_orders)

        self.assertEqual(result, "INACTIVE_CUSTOMER")

    def test_inactive_customer_status(self):

        status = "INACTIVE"
        total_orders = 5

        result = classify_activity(status, total_orders)

        self.assertEqual(result, "INACTIVE_CUSTOMER")