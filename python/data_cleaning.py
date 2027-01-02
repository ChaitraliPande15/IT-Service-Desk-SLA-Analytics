import pandas as pd
import numpy as np
from pathlib import Path

# Define project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define raw dataset path
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "it_service_desk_tickets.csv"

# Load dataset
df = pd.read_csv(RAW_DATA_PATH)

print("=" * 60)
print("IT SERVICE DESK & SLA ANALYTICS")
print("DATA PROFILING REPORT")
print("=" * 60)

# Display dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Display total rows and columns
print("\nTotal Records:", len(df))
print("Total Columns:", len(df.columns))

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())

# Display first five records
print("\nFirst 5 Records:")
print(df.head().to_string())

# Display data types
print("\nColumn Data Types:")
print(df.dtypes)

# Display dataset information
print("\nDataset Information:")
df.info()

# Identify missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Identify duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Display statistical summary
print("\nStatistical Summary:")
print(df.describe().to_string())

print("\nData Profiling Completed Successfully!")
# ============================================================
# MISSING VALUE ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("MISSING VALUE ANALYSIS")
print("=" * 60)

# Calculate missing values
missing_count = df.isnull().sum()

# Calculate missing value percentage
missing_percentage = (missing_count / len(df)) * 100

# Create missing value summary
missing_summary = pd.DataFrame({
    "Missing_Count": missing_count,
    "Missing_Percentage": missing_percentage.round(3)
})

# Display columns containing missing values
missing_summary = missing_summary[
    missing_summary["Missing_Count"] > 0
]

print("\nMissing Value Summary:")
print(missing_summary.to_string())

# Identify records with missing response time
print("\nTickets with Missing Response Time:")

print(
    df[df["Response_Time_Minutes"].isnull()]
    .to_string(index=False)
)

# Display all column names for further validation
print("\nAvailable Columns:")
print(df.columns.tolist())

print("\nMissing Value Analysis Completed Successfully!")

# ============================================================
# DATA CLEANING AND VALIDATION
# ============================================================

print("\n" + "=" * 60)
print("DATA CLEANING AND VALIDATION")
print("=" * 60)

# Store original record count
original_count = len(df)

# Create a separate copy for cleaning
df_clean = df.copy()

# Remove unnecessary whitespace from column names
df_clean.columns = df_clean.columns.str.strip()

# Identify categorical columns
categorical_columns = [
    "Ticket_ID",
    "Employee_Name",
    "Department",
    "Category",
    "Priority",
    "Status",
    "Assigned_Agent",
    "SLA_Status",
    "Reopened"
]

# Remove unnecessary whitespace from categorical values
for column in categorical_columns:
    df_clean[column] = df_clean[column].str.strip()

print("\nCategorical columns standardized successfully.")

# Check and remove exact duplicate records
duplicate_count = df_clean.duplicated().sum()

print("\nDuplicate Records Found:", duplicate_count)

df_clean = df_clean.drop_duplicates().copy()

# Check duplicate ticket IDs
duplicate_ids = df_clean["Ticket_ID"].duplicated().sum()

print("Duplicate Ticket IDs:", duplicate_ids)

# Check missing ticket IDs
print(
    "Missing Ticket IDs:",
    df_clean["Ticket_ID"].isnull().sum()
)

# Validate missing values against ticket status
print("\nMissing Resolution Time by Ticket Status:")

print(
    df_clean[df_clean["Resolution_Time_Hours"].isnull()]
    ["Status"].value_counts(dropna=False)
)

print("\nMissing CSAT Score by Ticket Status:")

print(
    df_clean[df_clean["CSAT_Score"].isnull()]
    ["Status"].value_counts(dropna=False)
)

print("\nMissing Response Time by Ticket Status:")

print(
    df_clean[df_clean["Response_Time_Minutes"].isnull()]
    ["Status"].value_counts(dropna=False)
)

# Display unique categorical values
print("\nCategorical Value Validation:")

for column in [
    "Department",
    "Category",
    "Priority",
    "Status",
    "SLA_Status",
    "Reopened"
]:
    print(f"\n{column}:")
    print(df_clean[column].unique())

# Display cleaning summary
print("\nCleaning Summary:")
print("Original Records:", original_count)
print("Cleaned Records:", len(df_clean))
print("Records Removed:", original_count - len(df_clean))

print("\nData Cleaning and Validation Completed Successfully!")

# ============================================================
# DATA TRANSFORMATION AND DATE-TIME VALIDATION
# ============================================================

print("\n" + "=" * 60)
print("DATA TRANSFORMATION AND DATE-TIME VALIDATION")
print("=" * 60)

# Define date columns
date_columns = [
    "Created_Date",
    "First_Response_Date",
    "Resolved_Date"
]

# Convert text columns into datetime format
for column in date_columns:

    original_missing = df_clean[column].isna().sum()

    df_clean[column] = pd.to_datetime(
        df_clean[column],
        errors="coerce"
    )

    current_missing = df_clean[column].isna().sum()

    print(f"\nColumn: {column}")
    print("Data Type:", df_clean[column].dtype)
    print("Missing Dates:", current_missing)
    print("Invalid Dates Found:",
          current_missing - original_missing)

# Validate first response date
invalid_response_dates = df_clean[
    df_clean["First_Response_Date"] <
    df_clean["Created_Date"]
]

# Validate resolution date
invalid_resolution_dates = df_clean[
    df_clean["Resolved_Date"] <
    df_clean["Created_Date"]
]

# Validate resolution after first response
invalid_date_sequence = df_clean[
    df_clean["Resolved_Date"] <
    df_clean["First_Response_Date"]
]

# Validate numerical columns
invalid_response_time = df_clean[
    df_clean["Response_Time_Minutes"] < 0
]

invalid_resolution_time = df_clean[
    df_clean["Resolution_Time_Hours"] < 0
]

invalid_sla_target = df_clean[
    df_clean["SLA_Target_Hours"].isna() |
    (df_clean["SLA_Target_Hours"] <= 0)
]

invalid_csat = df_clean[
    df_clean["CSAT_Score"].notna() &
    ~df_clean["CSAT_Score"].isin([1, 2, 3, 4, 5])
]

# Display validation results
print("\nDate and Numerical Validation:")

print("Missing Created Dates:",
      df_clean["Created_Date"].isna().sum())

print("Invalid Response Dates:",
      len(invalid_response_dates))

print("Invalid Resolution Dates:",
      len(invalid_resolution_dates))

print("Invalid Date Sequence:",
      len(invalid_date_sequence))

print("Negative Response Times:",
      len(invalid_response_time))

print("Negative Resolution Times:",
      len(invalid_resolution_time))

print("Invalid SLA Targets:",
      len(invalid_sla_target))

print("Invalid CSAT Scores:",
      len(invalid_csat))

# Display transformed data types
print("\nUpdated Data Types:")
print(df_clean.dtypes)

print("\nData Transformation Completed Successfully!")

# ============================================================
# FEATURE ENGINEERING
# ============================================================

print("\n" + "=" * 60)
print("FEATURE ENGINEERING")
print("=" * 60)

# Store original column count
original_columns = len(df_clean.columns)

# ------------------------------------------------------------
# Date-based features
# ------------------------------------------------------------

df_clean["Created_Year"] = (
    df_clean["Created_Date"].dt.year
)

df_clean["Created_Month"] = (
    df_clean["Created_Date"].dt.month_name()
)

df_clean["Created_Month_Number"] = (
    df_clean["Created_Date"].dt.month
)

df_clean["Created_Year_Month"] = (
    df_clean["Created_Date"].dt.strftime("%Y-%m")
)

df_clean["Created_Quarter"] = (
    df_clean["Created_Date"].dt.quarter
)

df_clean["Created_Day"] = (
    df_clean["Created_Date"].dt.day_name()
)

df_clean["Created_Day_Number"] = (
    df_clean["Created_Date"].dt.dayofweek + 1
)

df_clean["Created_Hour"] = (
    df_clean["Created_Date"].dt.hour
)

# Identify weekend tickets
df_clean["Is_Weekend"] = np.where(
    df_clean["Created_Date"].dt.dayofweek >= 5,
    "Yes",
    "No"
)

# Preserve missing dates in weekend classification
df_clean.loc[
    df_clean["Created_Date"].isna(),
    "Is_Weekend"
] = None

# ------------------------------------------------------------
# Ticket resolution features
# ------------------------------------------------------------

df_clean["Is_Resolved"] = (
    df_clean["Resolved_Date"].notna().astype(int)
)

df_clean["Is_Unresolved"] = (
    df_clean["Resolved_Date"].isna().astype(int)
)

# ------------------------------------------------------------
# SLA performance features
# ------------------------------------------------------------

df_clean["SLA_Met_Flag"] = (
    df_clean["SLA_Status"].eq("Met").fillna(False).astype(int)
)

df_clean["SLA_Breached_Flag"] = (
    df_clean["SLA_Status"].eq("Breached").fillna(False).astype(int)
)

df_clean["SLA_Pending_Flag"] = (
    df_clean["SLA_Status"].eq("Pending").fillna(False).astype(int)
)

# ------------------------------------------------------------
# Reopened ticket feature
# ------------------------------------------------------------

df_clean["Reopened_Flag"] = (
    df_clean["Reopened"].eq("Yes").fillna(False).astype(int)
)

# ------------------------------------------------------------
# Customer satisfaction classification
# ------------------------------------------------------------

conditions = [
    df_clean["CSAT_Score"].isin([4, 5]),
    df_clean["CSAT_Score"].eq(3),
    df_clean["CSAT_Score"].isin([1, 2])
]

categories = [
    "Satisfied",
    "Neutral",
    "Dissatisfied"
]

df_clean["CSAT_Category"] = np.select(
    conditions,
    categories,
    default="Invalid Score"
)

df_clean.loc[
    df_clean["CSAT_Score"].isna(),
    "CSAT_Category"
] = "Not Rated"

# ------------------------------------------------------------
# SLA variance calculation
# ------------------------------------------------------------

df_clean["SLA_Variance_Hours"] = (
    df_clean["Resolution_Time_Hours"] -
    df_clean["SLA_Target_Hours"]
)

# ------------------------------------------------------------
# Feature engineering summary
# ------------------------------------------------------------

print("\nOriginal Columns:", original_columns)
print("New Total Columns:", len(df_clean.columns))

print(
    "New Features Created:",
    len(df_clean.columns) - original_columns
)

print("\nResolved Tickets:",
      df_clean["Is_Resolved"].sum())

print("Unresolved Tickets:",
      df_clean["Is_Unresolved"].sum())

print("SLA Met Tickets:",
      df_clean["SLA_Met_Flag"].sum())

print("SLA Breached Tickets:",
      df_clean["SLA_Breached_Flag"].sum())

print("SLA Pending Tickets:",
      df_clean["SLA_Pending_Flag"].sum())

print("Reopened Tickets:",
      df_clean["Reopened_Flag"].sum())

print("\nCustomer Satisfaction Distribution:")
print(df_clean["CSAT_Category"].value_counts())

print("\nWeekend Ticket Distribution:")
print(df_clean["Is_Weekend"].value_counts(dropna=False))

print("\nUpdated Dataset Shape:")
print(df_clean.shape)

print("\nFeature Engineering Completed Successfully!")

# ============================================================
# FINAL DATA QUALITY VALIDATION
# ============================================================

print("\n" + "=" * 60)
print("FINAL DATA QUALITY VALIDATION")
print("=" * 60)

validation_checks = {
    "Unexpected Record Count":
        int(len(df_clean) != 50000),

    "Unexpected Column Count":
        int(len(df_clean.columns) != 33),

    "Duplicate Records":
        df_clean.duplicated().sum(),

    "Duplicate Ticket IDs":
        df_clean["Ticket_ID"].duplicated().sum(),

    "Missing Ticket IDs":
        (
            df_clean["Ticket_ID"].isna() |
            df_clean["Ticket_ID"].eq("")
        ).sum(),

    "Missing Created Dates":
        df_clean["Created_Date"].isna().sum(),

    "Invalid Response Dates":
        len(invalid_response_dates),

    "Invalid Resolution Dates":
        len(invalid_resolution_dates),

    "Invalid Date Sequence":
        len(invalid_date_sequence),

    "Negative Response Times":
        len(invalid_response_time),

    "Negative Resolution Times":
        len(invalid_resolution_time),

    "Invalid SLA Targets":
        len(invalid_sla_target),

    "Invalid CSAT Scores":
        len(invalid_csat),

    "SLA Flag Inconsistencies":
        (
            df_clean[
                [
                    "SLA_Met_Flag",
                    "SLA_Breached_Flag",
                    "SLA_Pending_Flag"
                ]
            ].sum(axis=1) != 1
        ).sum(),

    "Resolution Flag Inconsistencies":
        (
            df_clean["Is_Resolved"] +
            df_clean["Is_Unresolved"] != 1
        ).sum()
}

# Create validation report
validation_report = pd.DataFrame(
    list(validation_checks.items()),
    columns=["Validation_Check", "Issue_Count"]
)

validation_report["Status"] = np.where(
    validation_report["Issue_Count"] == 0,
    "PASS",
    "FAIL"
)

print("\nData Quality Validation Report:")
print(validation_report.to_string(index=False))

passed_checks = (
    validation_report["Status"] == "PASS"
).sum()

failed_checks = (
    validation_report["Status"] == "FAIL"
).sum()

print("\nTotal Validation Checks:", len(validation_report))
print("Passed Checks:", passed_checks)
print("Failed Checks:", failed_checks)

# Define processed folder
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Define output file paths
CLEANED_DATA_PATH = (
    PROCESSED_DIR / "it_service_desk_tickets_cleaned.csv"
)

VALIDATION_REPORT_PATH = (
    PROCESSED_DIR / "data_quality_report.csv"
)

# Save validation report for troubleshooting
validation_report.to_csv(
    VALIDATION_REPORT_PATH,
    index=False
)

# Stop cleaned dataset export if validation fails
if failed_checks > 0:
    raise ValueError(
        "Data quality validation failed. "
        "Check the data quality report."
    )

# ============================================================
# EXPORTING CLEANED DATASET
# ============================================================

print("\n" + "=" * 60)
print("EXPORTING CLEANED DATASET")
print("=" * 60)

# Export cleaned dataset
df_clean.to_csv(
    CLEANED_DATA_PATH,
    index=False,
    encoding="utf-8"
)

# Reload exported dataset
exported_df = pd.read_csv(CLEANED_DATA_PATH)

# Verify dataset dimensions
assert exported_df.shape == df_clean.shape, (
    "Exported dataset shape does not match."
)

# Verify missing values
assert exported_df.isna().sum().equals(
    df_clean.isna().sum()
), "Missing value counts changed during export."

# Calculate file size
file_size = (
    CLEANED_DATA_PATH.stat().st_size / (1024 ** 2)
)

print("\nFINAL EXPORT SUMMARY")

print("Total Records:", len(exported_df))
print("Total Columns:", len(exported_df.columns))
print(f"File Size: {file_size:.2f} MB")

print("\nCleaned Dataset Saved At:")
print(CLEANED_DATA_PATH)

print("\nData Quality Report Saved At:")
print(VALIDATION_REPORT_PATH)

print("\nRemaining Missing Values:")

remaining_missing = exported_df.isna().sum()

print(
    remaining_missing[
        remaining_missing > 0
    ].to_string()
)

print("\nDataset Export Completed Successfully!")