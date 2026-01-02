import requests
import pandas as pd
import matplotlib.pyplot as plt

API_URL = "http://127.0.0.1:8000"
TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI0IiwidHlwZSI6ImFjY2VzcyIsImV4cCI6MTc2NzMzOTQyN30.xhgKikFE5zPbpMxILYPQOZSC7Qc2UGXY4DCB5PwdRhM"

headers = {"Authorization": f"Bearer {TOKEN}"}


orders_day = requests.get(f"{API_URL}/analytics/orders-per-day", headers=headers).json()
df_day = pd.DataFrame(orders_day)

plt.figure()
plt.plot(df_day["date"], df_day["orders"], marker="o")
plt.title("Orders Per Day")
plt.xlabel("Date")
plt.ylabel("Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


orders_hour = requests.get(f"{API_URL}/analytics/orders-per-hour", headers=headers).json()
df_hour = pd.DataFrame(orders_hour)

plt.figure()
plt.bar(df_hour["hour"], df_hour["orders"])
plt.title("Peak Order Hours")
plt.xlabel("Hour")
plt.ylabel("Orders")
plt.show()


top_rest = requests.get(f"{API_URL}/analytics/top-restaurants", headers=headers).json()
df_rest = pd.DataFrame(top_rest)

plt.figure()
plt.barh(df_rest["restaurant"], df_rest["orders"])
plt.title("Top Restaurants")
plt.xlabel("Total Orders")
plt.ylabel("Restaurant")
plt.show()
