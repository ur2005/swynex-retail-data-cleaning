
# Swynex Technologies – Task 1
## Retail Transaction Data Cleaning

### 1. Project Overview

This project focuses on cleaning and validating a simulated retail transaction dataset.

The objective is to improve data quality by identifying duplicate records, handling invalid dates, managing missing values, standardizing categories, and calculating sales revenue.

### 2. Project Objectives

- Identify and remove exact duplicate records.
- Detect and quarantine invalid dates.
- Handle missing unit prices.
- Standardize category names.
- Calculate sales revenue.
- Validate the cleaned dataset.


### 3. Dataset Description

The project uses a simulated retail transaction dataset named `retail-sales-raw.csv`.

The dataset contains 525 records and 8 columns.

The columns include:

- order_id – Unique synthetic transaction identifier.
- date – Transaction date.
- region – Region of the transaction.
- category – Product category.
- quantity – Quantity of products sold.
- unit_price – Selling price per unit.
- unit_cost – Cost per unit.
- returned – Indicates whether the product was returned.

The dataset is provided for practice purposes and does not represent real customer transactions.


### 4. Data Cleaning Process

The following operations were performed to improve the quality of the dataset:

1. **Duplicate Removal:** Identified and removed 25 exact duplicate records while keeping the first occurrence.

2. **Invalid Date Handling:** Detected and quarantined 10 records containing invalid dates.

3. **Missing Value Handling:** Identified and quarantined 7 valid-date records with missing unit prices.

4. **Category Standardization:** Removed unnecessary spaces and standardized category names using consistent capitalization.

5. **Revenue Calculation:** Calculated sales revenue by multiplying quantity by unit price for valid, non-returned transactions.

Formula:

Sales Revenue = Quantity × Unit Price


### 5. Cleaning Results

The dataset contained 525 records before cleaning.

The following results were obtained:

| Description | Record Count |
|---|---:|
| Original records | 525 |
| Exact duplicates removed | 25 |
| Invalid-date records quarantined | 10 |
| Missing-price records quarantined | 7 |
| Final cleaned records | 483 |

After cleaning, the dataset contains 483 valid records.

### 6. Revenue Summary

Sales revenue was calculated for 444 valid, non-returned transactions.

- Revenue formula: Quantity × Unit Price
- Total sales revenue: 699,180.00
- Missing revenue values: 0
- Negative revenue values: 0

Returned transactions were assigned a revenue value of 0.00 as a project convention.

### 7. Validation and Testing

Three validation tests were performed to check the reliability of the cleaning process.

| Test ID | Test Case | Expected Result | Observed Result | Status |
|---|---|---|---|---|
| T01 | Normal input | 483 valid records with no missing prices or invalid dates | All checks passed | PASS |
| T02 | Empty input | Empty input should be detected | Empty input detected successfully | PASS |
| T03 | Constraint violation | Invalid ISO date should be detected | One invalid date detected successfully | PASS |

All three validation tests passed successfully.

**Validation checks included:**
- Record count verification.
- Missing unit-price verification.
- Invalid-date verification.
- Category standardization verification.
- Revenue calculation verification.

### 8. Project Folder Structure

The project is organized into the following folders:

```text
task 1/
│
├── data/
│   ├── retail-sales-raw.csv
│   └── data-dictionary.xlsx
│
├── output/
│   ├── retail-sales-cleaned.csv
│   └── quality_log.csv
│
├── validation/
│   ├── validation-template.csv
│   └── empty_input.csv
│
├── documentation/
│   ├── README.md
│   ├── task-brief.pdf
│   ├── learning-guide.pdf
│   └── submission-checklist.pdf
│
├── src/
│   ├── inspect_data.py
│   ├── create_quality_log.py
│   └── validate_data.py
│
└── .venv/
```

### 9. Tools and Technologies Used

- **Python:** Main programming language.
- **Pandas:** Data cleaning, transformation, and validation.
- **OpenPyXL:** Reading Excel files.
- **Visual Studio Code:** Development environment.
- **CSV:** Input and output data storage.

### 10. How to Run the Project

1. Open the project folder in Visual Studio Code.
2. Open the VS Code terminal.
3. Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install the required library if it is not already installed:

```powershell
python -m pip install pandas
```

5. Run the validation script:

```powershell
python src/validate_data.py
```

**Note:** The cleaning and quality-log scripts were developed and executed during the project workflow. Run them in the appropriate order if you need to reproduce the outputs.

### 11. Assumptions

The following assumptions were used during the cleaning process:

- Exact duplicate records were removed, keeping the first occurrence.
- Dates were checked using date parsing.
- Records with invalid dates were excluded.
- Records with missing unit prices were excluded after invalid-date handling.
- Category names were standardized by trimming spaces and applying consistent capitalization.
- Sales revenue was calculated only for valid, non-returned transactions.
- Returned transactions were assigned a sales revenue value of 0.00 as a project convention.

### 12. Limitations

- The dataset contains simulated retail transaction records.
- The project does not use real customer or business information.
- The results represent a data-cleaning exercise and should not be treated as actual business performance.
- Records excluded during cleaning are not included in the final cleaned dataset.

### 13. Conclusion

This project successfully demonstrates the process of cleaning and validating simulated retail transaction data using Python and Pandas.

The dataset was checked for duplicates, invalid dates, missing values, and inconsistent category names. Sales revenue was calculated for valid, non-returned transactions.

The final cleaned dataset contains 483 records, and all three validation tests passed.

This task provided practical experience in data quality assessment, data cleaning, validation, documentation, and reproducible data workflows.
