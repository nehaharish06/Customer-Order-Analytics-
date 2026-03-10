import unittest
from src.loyalty_engine import classify_loyalty
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

class TestLoyaltyEngine(unittest.TestCase):

    def test_platinum_customer_classification(self):
        self.assertEqual(classify_loyalty(15000), "PLATINUM")

    def test_gold_customer_classification(self):
        self.assertEqual(classify_loyalty(6000), "GOLD")

    def test_silver_customer_classification(self):
        self.assertEqual(classify_loyalty(2000), "SILVER")

    def test_bronze_customer_classification(self):
        self.assertEqual(classify_loyalty(500), "BRONZE")