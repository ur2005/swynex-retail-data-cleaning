
import pandas as pd

# Load the original dataset
df = pd.read_csv("data/retail-sales-raw.csv")

# 1. Display the first five records
"""print("\n--- FIRST 5 RECORDS ---")
print(df.head())

# 2. Check the number of rows and columns
print("\n--- DATASET SHAPE ---")
print(df.shape)

# 3. Display column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 4. Check data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 5. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 6. Check exact duplicate rows
print("\n--- EXACT DUPLICATE ROWS ---")
print(df.duplicated().sum())"""


#dulpicate inspect

# Check duplicate order IDs
print("\n--- DUPLICATE ORDER IDs ---")

duplicate_orders = df[
    df.duplicated(subset=["order_id"], keep=False)
]

print(duplicate_orders.sort_values("order_id"))

print("\nTotal rows with repeated order IDs:",
      len(duplicate_orders))

print("\nNumber of unique repeated order IDs:",
      duplicate_orders["order_id"].nunique())


# Check invalid dates
print("\n--- INVALID DATES ---")

df["parsed_date"] = pd.to_datetime(
    df["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

invalid_dates = df[df["parsed_date"].isna()]

print(invalid_dates[["order_id", "date"]])

print("\nTotal invalid date rows:", len(invalid_dates))

# Check missing unit prices
print("\n--- MISSING UNIT PRICES ---")

missing_prices = df[df["unit_price"].isnull()]

print(missing_prices)

print("\nTotal rows with missing unit prices:",
      len(missing_prices))

# Check returned transactions
print("\n--- RETURNED TRANSACTIONS ---")

returned_transactions = df[df["returned"] == 1]

print(returned_transactions)

print("\nTotal returned transactions:",
      len(returned_transactions))

# Check non-returned transactions
non_returned_transactions = df[df["returned"] == 0]

print("\nTotal non-returned transactions:",
      len(non_returned_transactions))

# Remove exact duplicate rows
print("\n--- DUPLICATE REMOVAL ---")

before_count = len(df)

df_cleaned = df.drop_duplicates(keep="first")

after_count = len(df_cleaned)

removed_count = before_count - after_count

print("Rows before cleaning:", before_count)
print("Rows after cleaning:", after_count)
print("Duplicate rows removed:", removed_count)

# Handle invalid dates
print("\n--- INVALID DATE HANDLING ---")

# Convert date column into datetime format
df_cleaned["parsed_date"] = pd.to_datetime(
    df_cleaned["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Separate invalid date records
invalid_date_rows = df_cleaned[
    df_cleaned["parsed_date"].isna()
].copy()

# Keep only records with valid dates
df_valid_dates = df_cleaned[
    df_cleaned["parsed_date"].notna()
].copy()

print("Invalid date rows quarantined:",
      len(invalid_date_rows))

print("Rows with valid dates:",
      len(df_valid_dates))

# Handle missing unit prices
print("\n--- MISSING PRICE HANDLING ---")

missing_price_rows = df_valid_dates[
    df_valid_dates["unit_price"].isna()
].copy()

df_valid_data = df_valid_dates[
    df_valid_dates["unit_price"].notna()
].copy()

print("Rows with missing prices quarantined:",
      len(missing_price_rows))

print("Rows with valid dates and prices:",
      len(df_valid_data))

# Clean category labels
print("\n--- CATEGORY CLEANING ---")

print("Categories before cleaning:")
print(df_valid_data["category"].unique())

df_valid_data["category"] = (
    df_valid_data["category"].str.strip()
)

print("\nCategories after cleaning:")
print(df_valid_data["category"].unique())


# Clean category labels
print("\n--- CATEGORY CLEANING ---")

print("Categories before cleaning:")
print(df_valid_data["category"].unique())

df_valid_data["category"] = (
    df_valid_data["category"]
    .str.strip()
    .str.title()
)

print("\nCategories after cleaning:")
print(df_valid_data["category"].unique())

# Calculate sales revenue
print("\n--- SALES REVENUE CALCULATION ---")

# Select non-returned transactions
df_sales = df_valid_data[
    df_valid_data["returned"] == 0
].copy()

# Calculate revenue
df_sales["sales_revenue"] = (
    df_sales["quantity"] * df_sales["unit_price"]
)

print("Valid non-returned transactions:", len(df_sales))

print("\nFirst 5 revenue records:")
print(df_sales[
    ["order_id", "quantity", "unit_price", "sales_revenue"]
].head())

print("\nTotal sales revenue:",
      df_sales["sales_revenue"].sum())

# Validate sales revenue
print("\n--- REVENUE VALIDATION ---")

expected_revenue = (
    df_sales["quantity"] * df_sales["unit_price"]
)

print(
    "All revenue calculations correct:",
    df_sales["sales_revenue"].equals(expected_revenue)
)

print(
    "Missing revenue values:",
    df_sales["sales_revenue"].isnull().sum()
)

print(
    "Negative revenue values:",
    (df_sales["sales_revenue"] < 0).sum()
)


# Save cleaned dataset
print("\n--- SAVING CLEANED DATASET ---")

df_valid_data.to_csv(
    "output/retail-sales-cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully!")
print("Total cleaned records:", len(df_valid_data))

# Add revenue column to cleaned dataset
df_valid_data["sales_revenue"] = 0.0

# Assign calculated revenue to non-returned transactions
df_valid_data.loc[
    df_sales.index, "sales_revenue"
] = df_sales["sales_revenue"]

# Save updated cleaned dataset
df_valid_data.to_csv(
    "output/retail-sales-cleaned.csv",
    index=False
)

print("Updated cleaned dataset saved!")
print(df_valid_data.columns.tolist())
