
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("output/retail-sales-cleaned.csv")

print("--- T01: NORMAL INPUT TEST ---")

# Check record count
print("Record count:", len(df))
print("Expected 483:", len(df) == 483)

# Check missing prices
print("Missing prices:", df["unit_price"].isna().sum())

# Check invalid dates
parsed_dates = pd.to_datetime(df["date"], errors="coerce")
print("Invalid dates:", parsed_dates.isna().sum())

# Check categories
expected_categories = {
    "Office", "Electronics", "Home", "Accessories"
}
actual_categories = set(df["category"].unique())

print("Categories:", actual_categories)
print("Category check:", actual_categories == expected_categories)

# Check revenue calculation
non_returned = df[df["returned"] == 0]

correct_revenue = (
    non_returned["quantity"] * non_returned["unit_price"]
)

print(
    "Revenue check:",
    non_returned["sales_revenue"].equals(correct_revenue)
)


print("\n--- T02: EMPTY INPUT TEST ---")

try:
    empty_df = pd.read_csv("validation/empty_input.csv")

    if empty_df.empty:
        print("Result: Empty dataset detected")
    else:
        print("Result: Dataset contains records")

except pd.errors.EmptyDataError:
    print("Result: Empty input detected successfully")


print("\n--- T03: CONSTRAINT VIOLATION TEST ---")

# Create a synthetic record with an invalid date
test_data = pd.DataFrame({
    "order_id": ["TEST-001"],
    "date": ["not-a-valid-date"],
    "quantity": [2],
    "unit_price": [100]
})

# Validate the ISO date format
test_data["parsed_date"] = pd.to_datetime(
    test_data["date"],
    errors="coerce"
)

invalid_count = test_data["parsed_date"].isna().sum()

print("Test date:", test_data["date"].iloc[0])
print("Invalid date records:", invalid_count)
print("Constraint violation detected:", invalid_count == 1)
