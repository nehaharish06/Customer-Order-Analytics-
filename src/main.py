import logging
from loader import load_csv
from order_processor import process_orders
from loyalty_engine import apply_classification
from reporter import generate_reports
import time
import os
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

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

start = time.perf_counter()

#  pipeline code
customers = load_csv("data/customers.csv")
orders = load_csv("data/orders.csv")

processed = process_orders(customers, orders)
classified = apply_classification(processed)

generate_reports(classified)

end = time.perf_counter()

print(f"Pipeline executed in {(end-start):.3f} seconds")
if __name__ == "__main__":
    main() 