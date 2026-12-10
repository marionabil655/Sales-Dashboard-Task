"""Generates sales_data.csv (sample coffee-shop sales dataset, fixed seed)."""
import numpy as np, pandas as pd

rng = np.random.default_rng(42)
n = 1000
products = {"Espresso": 35, "Latte": 55, "Cappuccino": 50, "Mocha": 60, "Croissant": 30, "Cheesecake": 70}
cities = ["Cairo", "Giza", "Alexandria", "Mansoura", "Tanta"]
names = rng.choice(list(products), n)
df = pd.DataFrame({
    "OrderID": range(1, n + 1),
    "Date": pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, n), "D"),
    "City": rng.choice(cities, n, p=[.35, .2, .2, .15, .1]),
    "Product": names,
    "Category": ["Food" if p in ("Croissant", "Cheesecake") else "Drink" for p in names],
    "Quantity": rng.integers(1, 6, n),
    "UnitPrice": [products[p] for p in names],
    "Payment": rng.choice(["Cash", "Card", "Wallet"], n, p=[.5, .35, .15]),
})
df["Total"] = df.Quantity * df.UnitPrice
df.sort_values("Date").to_csv("sales_data.csv", index=False)
print(f"saved {len(df)} rows")
