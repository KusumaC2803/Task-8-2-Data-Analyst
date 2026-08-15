import pandas as pd

df = pd.read_csv("data/payment_events.csv")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Missing cells:", int(df.isna().sum().sum()))
print("Duplicate transaction IDs:", int(df["transaction_id"].duplicated(keep=False).sum()))
print("Event types:", df["event_type"].value_counts().to_dict())
print("Payment statuses:", df.loc[df["event_type"].eq("payment"), "payment_status"].value_counts().to_dict())
