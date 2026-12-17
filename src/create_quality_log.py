
import pandas as pd

# Create quality log
quality_log = pd.DataFrame([
    {
        "Cleaning Operation": "Exact duplicate removal",
        "Records Affected": 25,
        "Action Taken": "Kept first occurrence"
    },
    {
        "Cleaning Operation": "Invalid date handling",
        "Records Affected": 10,
        "Action Taken": "Quarantined invalid dates"
    },
    {
        "Cleaning Operation": "Missing unit price",
        "Records Affected": 7,
        "Action Taken": "Quarantined missing prices"
    },
    {
        "Cleaning Operation": "Category standardization",
        "Records Affected": 483,
        "Action Taken": "Trimmed spaces and standardized capitalization"
    },
    {
        "Cleaning Operation": "Revenue calculation",
        "Records Affected": 444,
        "Action Taken": "Calculated quantity multiplied by unit price"
    }
])

# Save quality log
quality_log.to_csv(
    "output/quality_log.csv",
    index=False
)

print("Quality log created successfully!")
print(quality_log)
