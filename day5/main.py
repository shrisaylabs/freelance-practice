import os
from dotenv import load_dotenv
import utils

load_dotenv()
print("Key loaded:", os.getenv("API_KEY"))

utils.clean_orders("raw_orders.json", "paid_orders.json")
print("Paid orders have been cleaned and saved to paid_orders.json")