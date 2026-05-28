import pandas as pd
import numpy as np

np.random.seed(42)

n = 1000

data = pd.DataFrame({
    "order_id": range(1, n+1),
    "customer_id": np.random.randint(1000, 2000, n),
    "order_value": np.random.randint(200, 5000, n),
    "product_category": np.random.choice(["Fashion", "Electronics", "Home", "Beauty"], n),
    "payment_method": np.random.choice(["COD", "UPI", "Card"], n),
    "delivery_days": np.random.randint(1, 10, n),
    "return_status": np.random.choice(["Returned", "Not Returned"], n, p=[0.2, 0.8]),
    "marketing_channel": np.random.choice(["Instagram Ads", "Google Ads", "Organic", "Email"], n),
    "customer_rating": np.round(np.random.uniform(2.5, 5.0, n), 1)
})

data.to_csv("d2c_dataset.csv", index=False)