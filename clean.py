import pandas as pd
import numpy as np

# 1. Messy Data - Raw file, dani touch cheyamu
raw = pd.DataFrame({
    "name": [" Asha ", "ravi", "Ravi ", "Meena", "  MEENA", "Arjun", "arjun", "Priya", "priya ", "Kiran", "Sita", "Rahul"],
    "city": ["Mumbai", "mumbai", "Bombay", "Pune", "pune ", "Hyderabad", "hyderabad", "Vijayawada", "vijayawada", "Guntur", "GUNTUR", "Nellore"],
    "age": ["28", "ninety", "31", "250", "27", "22", "22", "19", "19", "45", "N/A", "33"],
    "joined": ["2025-01-05", "05/02/2025", "2025.03.10", "2025-04-01", "2025-04-01", "10-05-2025", "2025-05-10", "2025/06/01", "2025-06-01", "2025-07-15", "2025-07-15", "2025-08-20"],
    "email": ["a@x.in", "r@x.in", "r@x.in", "m@x.in", "m@x.in", "a2@x.in", "a2@x.in", "p@x.in", "p@x.in", "k@x.in", "s@x.in", "rahul@x.in"]
})
raw.to_csv("raw_messy.csv", index=False)
print("BEFORE:")
print(raw)
print("\nMissing before:\n", raw.isna().sum())
print("Duplicates by email:", raw.duplicated(subset="email").sum())
print("Rows before:", len(raw))

# 2. Cleaning - copy meedha matrame
df = raw.copy()

# Text clean
df["name"] = df["name"].str.strip().str.title()
df["city"] = df["city"].str.strip().str.title()

# City standardise: Mumbai, Bombay -> Mumbai
df["city"] = df["city"].replace({"Bombay": "Mumbai"})

# Numbers: age ni number ga marchu, thappu values NaN avuthayi
df["age"] = pd.to_numeric(df["age"], errors="coerce")
# Impossible value: age 250 -> NaN
df.loc[~df["age"].between(0, 100), "age"] = np.nan
# Missing age -> median tho fill
df["age"] = df["age"].fillna(df["age"].median())

# Dates standardise
df["joined"] = pd.to_datetime(df["joined"], errors="coerce", dayfirst=True)

# Duplicates: same email unte, recent dani unchukoni migilinavi delete
df = df.sort_values("joined").drop_duplicates(subset="email", keep="last")

# 3. Validate - assert checks
assert df["email"].is_unique, "emails not unique"
assert df["age"].between(0, 100).all(), "age out of range"
assert df["age"].isna().sum() == 0, "missing age"
print("\nALL CHECKS PASSED ✅")

print("\nAFTER:")
print(df)
print("Rows after:", len(df))
df.to_csv("cleaned.csv", index=False)
print("cleaned.csv saved")
