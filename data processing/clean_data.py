import os
import pandas as pd
base_dir = os.path.dirname(os.path.abspath(__file__))
raw_path = os.path.join(base_dir, "..", "data collection", "mall_customers.csv")
clean_path = os.path.join(base_dir, "cleaned_customers.csv")

df = pd.read_csv(raw_path)
df.dropna(inplace=True)
df.drop_duplicates(inplace=True)

df["CustomerID"] = df["CustomerID"].astype(int)
df["Gender"] = df["Gender"].astype(str).str.strip()
df["Age"] = df["Age"].astype(int)
df["Annual_Income"] = df["Annual_Income"].astype(int)
df["Spending_Score"] = df["Spending_Score"].astype(int)

df.to_csv(clean_path, index=False)
print("Data cleaned and saved successfully.")