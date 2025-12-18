import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Load data
df = pd.read_csv("transactions.csv", encoding="utf-8")


# Basic info
print(df.head())
print(df.describe())

# Total transaction amount by type
transaction_summary = df.groupby("TransactionType")["Amount"].sum()
print(transaction_summary)

# Plot transaction type distribution
transaction_summary.plot(kind='bar', title='Total Amount by Transaction Type')
plt.ylabel("Amount")
plt.show()

# Account balance distribution
plt.hist(df["AccountBalance"], bins=5)
plt.title("Account Balance Distribution")
plt.xlabel("Balance")
plt.ylabel("Frequency")
plt.show()

# Flag potential risky transactions
df["RiskFlag"] = df["Amount"].apply(lambda x: "High Risk" if x > 5000 else "Normal")

print("\nRisk Flag Summary:")
print(df["RiskFlag"].value_counts())

