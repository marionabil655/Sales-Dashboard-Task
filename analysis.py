"""Quick analysis of sales_data.csv: prints KPIs and saves charts to charts/."""
import os
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_data.csv", parse_dates=["Date"])
os.makedirs("charts", exist_ok=True)

print("Total revenue:", df.Total.sum(), "EGP")
print("Orders:", len(df), "| Avg order:", round(df.Total.mean(), 1), "EGP")

df.groupby(df.Date.dt.to_period("M")).Total.sum().plot(marker="o")
plt.title("Revenue by Month"); plt.tight_layout(); plt.savefig("charts/revenue_by_month.png"); plt.clf()
df.groupby("Product").Total.sum().sort_values().plot(kind="barh", title="Revenue by Product"); plt.tight_layout(); plt.savefig("charts/revenue_by_product.png"); plt.clf()
df.groupby("City").Total.sum().plot(kind="pie", autopct="%1.0f%%", title="Revenue Share by City"); plt.ylabel(""); plt.tight_layout(); plt.savefig("charts/revenue_by_city.png"); plt.clf()
df.Payment.value_counts().plot(kind="bar", title="Orders by Payment Method"); plt.tight_layout(); plt.savefig("charts/payment_methods.png")
print("Charts saved in charts/")
