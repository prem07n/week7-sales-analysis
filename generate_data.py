import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# Ensure correct folder structure
BASE_DIR = "data"
RAW_DIR = os.path.join(BASE_DIR, "raw")

os.makedirs(RAW_DIR, exist_ok=True)

np.random.seed(42)

# Parameters
num_records = 1000
start_date = datetime(2024, 1, 1)

categories = ["Electronics", "Clothing", "Home & Garden", "Books", "Sports"]

products = {
    "Electronics": ["Laptop", "Smartphone", "Headphones", "Tablet"],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Shoes"],
    "Home & Garden": ["Chair", "Table", "Lamp", "Plant"],
    "Books": ["Novel", "Biography", "Comics", "Textbook"],
    "Sports": ["Football", "Cricket Bat", "Tennis Racket", "Gym Bag"]
}

data = []

for i in range(num_records):
    category = random.choice(categories)
    product = random.choice(products[category])
    quantity = random.randint(1, 5)
    price = round(random.uniform(10, 1000), 2)
    total = round(quantity * price, 2)

    order_date = start_date + timedelta(days=random.randint(0, 365))

    data.append([
        i + 1,
        order_date.strftime("%Y-%m-%d"),
        random.randint(1000, 1100),
        random.randint(2000, 2100),
        category,
        product,
        quantity,
        price,
        total
    ])

columns = [
    "order_id",
    "order_date",
    "customer_id",
    "product_id",
    "category",
    "product_name",
    "quantity",
    "price",
    "total_amount"
]

df = pd.DataFrame(data, columns=columns)

file_path = os.path.join(RAW_DIR, "sales_data.csv")
df.to_csv(file_path, index=False)

print(f"Sales dataset generated successfully at {file_path}")