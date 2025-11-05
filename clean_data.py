import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("customer.csv")

# Preview
print("Before cleaning:", df.shape)

# Drop duplicate customers
df = df.drop_duplicates(subset=["customer_id"])

# Convert numeric columns to numbers
num_cols = ["annual_inc", "annual_inc_joint", "avg_cur_bal", "Tot_cur_bal"]
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Combine incomes (replace missing with 0 first)
df["annual_inc"] = df["annual_inc"].fillna(0)
df["annual_inc_joint"] = df["annual_inc_joint"].fillna(0)
df["total_income"] = df["annual_inc"] + df["annual_inc_joint"]

# Clean employment length to numeric years
def clean_emp_length(x):
    if pd.isna(x): return np.nan
    x = str(x).lower()
    if "<" in x: return 0.5
    if "10+" in x: return 10
    val = ''.join(filter(str.isdigit, x))
    return float(val) if val else np.nan

df["emp_length_years"] = df["emp_length"].apply(clean_emp_length)

# Clean home ownership text
df["home_ownership"] = df["home_ownership"].astype(str).str.upper().str.strip()

# Clean verification status text
df["verification_status"] = df["verification_status"].astype(str).str.upper().str.strip()

# Fix ZIP code
df["zip_clean"] = df["zip_code"].astype(str).str.extract(r"(\d{3,5})")

# Save cleaned data
df.to_csv("cleaned_customer.csv", index=False)

print("After cleaning:", df.shape)
print("✅ Cleaning Done! Cleaned file saved as cleaned_customer.csv")
