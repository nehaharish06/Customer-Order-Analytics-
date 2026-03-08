import logging
from loader import load_csv
from order_processor import process_orders
from loyalty_engine import apply_classification
from reporter import generate_reports

import os


os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/analytics.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():

    customers = load_csv("data/customers.csv")
    orders = load_csv("data/orders.csv")

    processed = process_orders(customers, orders)

    classified = apply_classification(processed)

    generate_reports(classified)

    logging.info("Analytics pipeline completed successfully")


if __name__ == "__main__":
    main() 