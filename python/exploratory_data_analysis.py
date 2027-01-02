import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Import cleaned dataset from existing Python script
from data_cleaning import df_clean

# Create a separate copy for analysis
df = df_clean.copy()

# Define project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Define chart output folder
CHART_DIR = BASE_DIR / "screenshots" / "eda"

# Create folder if it does not exist
CHART_DIR.mkdir(parents=True, exist_ok=True)

# Set visualization theme
sns.set_theme(style="whitegrid")

print("\n" + "=" * 60)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# ============================================================
# 1. BUSINESS KPI SUMMARY
# ============================================================

total_tickets = len(df)

resolved_tickets = df["Is_Resolved"].sum()

unresolved_tickets = df["Is_Unresolved"].sum()

sla_met = df["SLA_Met_Flag"].sum()

sla_breached = df["SLA_Breached_Flag"].sum()

sla_pending = df["SLA_Pending_Flag"].sum()

resolution_rate = (
    resolved_tickets / total_tickets
) * 100

# Exclude pending tickets from SLA compliance
evaluated_tickets = sla_met + sla_breached

sla_compliance = (
    sla_met / evaluated_tickets * 100
    if evaluated_tickets > 0 else 0
)

print("\nBUSINESS KPI SUMMARY")

print("Total Tickets:", total_tickets)
print("Resolved Tickets:", resolved_tickets)
print("Unresolved Tickets:", unresolved_tickets)
print("SLA Met:", sla_met)
print("SLA Breached:", sla_breached)
print("SLA Pending:", sla_pending)

print(f"Resolution Rate: {resolution_rate:.2f}%")
print(f"SLA Compliance Rate: {sla_compliance:.2f}%")

print(
    f"Average Response Time: "
    f"{df['Response_Time_Minutes'].mean():.2f} minutes"
)

print(
    f"Average Resolution Time: "
    f"{df['Resolution_Time_Hours'].mean():.2f} hours"
)

print(
    f"Average CSAT Score: "
    f"{df['CSAT_Score'].mean():.2f}/5"
)

# ============================================================
# 2. TICKETS BY DEPARTMENT
# ============================================================

department_counts = df["Department"].value_counts()

print("\nTickets by Department:")
print(department_counts)

plt.figure(figsize=(12, 6))

department_counts.sort_values().plot(
    kind="barh",
    color="steelblue"
)

plt.title("Total Tickets by Department")
plt.xlabel("Number of Tickets")
plt.ylabel("Department")
plt.tight_layout()

plt.savefig(
    CHART_DIR / "01_tickets_by_department.png",
    dpi=300
)

plt.close()

# ============================================================
# 3. TICKETS BY CATEGORY
# ============================================================

category_counts = df["Category"].value_counts()

print("\nTickets by Category:")
print(category_counts)

plt.figure(figsize=(12, 6))

category_counts.sort_values().plot(
    kind="barh",
    color="teal"
)

plt.title("Total Tickets by Category")
plt.xlabel("Number of Tickets")
plt.ylabel("Category")
plt.tight_layout()

plt.savefig(
    CHART_DIR / "02_tickets_by_category.png",
    dpi=300
)

plt.close()

# ============================================================
# 4. PRIORITY DISTRIBUTION
# ============================================================

priority_counts = df["Priority"].value_counts().sort_index()

print("\nPriority Distribution:")
print(priority_counts)

plt.figure(figsize=(8, 6))

priority_counts.plot(
    kind="bar",
    color="royalblue"
)

plt.title("Ticket Priority Distribution")
plt.xlabel("Priority")
plt.ylabel("Number of Tickets")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    CHART_DIR / "03_priority_distribution.png",
    dpi=300
)

plt.close()

# ============================================================
# 5. SLA STATUS DISTRIBUTION
# ============================================================

sla_counts = df["SLA_Status"].value_counts()

plt.figure(figsize=(8, 6))

sla_counts.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90,
    colors=[
        {
            "Met": "seagreen",
            "Breached": "indianred",
            "Pending": "orange"
        }.get(status, "gray")
        for status in sla_counts.index
    ]
)

plt.title("SLA Status Distribution")
plt.ylabel("")
plt.tight_layout()

plt.savefig(
    CHART_DIR / "04_sla_distribution.png",
    dpi=300
)

plt.close()

# ============================================================
# 6. MONTHLY TICKET TREND
# ============================================================

monthly_tickets = (
    df.groupby("Created_Year_Month")
    .size()
    .sort_index()
)

print("\nMonthly Ticket Trend:")
print(monthly_tickets)

plt.figure(figsize=(14, 6))

monthly_tickets.plot(
    kind="line",
    marker="o",
    color="darkblue"
)

plt.title("Monthly Ticket Volume Trend")
plt.xlabel("Year-Month")
plt.ylabel("Number of Tickets")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    CHART_DIR / "05_monthly_ticket_trend.png",
    dpi=300
)

plt.close()

# ============================================================
# 7. SLA BREACH RATE BY PRIORITY
# ============================================================

# Include only evaluated SLA tickets
evaluated_df = df[
    df["SLA_Status"].isin(["Met", "Breached"])
]

priority_breach = (
    evaluated_df.groupby("Priority")["SLA_Breached_Flag"]
    .mean() * 100
)

print("\nSLA Breach Rate by Priority:")
print(priority_breach.round(2))

plt.figure(figsize=(8, 6))

priority_breach.plot(
    kind="bar",
    color="indianred"
)

plt.title("SLA Breach Rate by Priority")
plt.xlabel("Priority")
plt.ylabel("Breach Rate (%)")
plt.ylim(0, 100)
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    CHART_DIR / "06_sla_breach_by_priority.png",
    dpi=300
)

plt.close()

# ============================================================
# 8. CUSTOMER SATISFACTION ANALYSIS
# ============================================================

csat_counts = (
    df["CSAT_Category"]
    .value_counts()
)

print("\nCustomer Satisfaction Distribution:")
print(csat_counts)

plt.figure(figsize=(10, 6))

csat_counts.plot(
    kind="bar",
    color="mediumseagreen"
)

plt.title("Customer Satisfaction Distribution")
plt.xlabel("Satisfaction Category")
plt.ylabel("Number of Tickets")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    CHART_DIR / "07_customer_satisfaction.png",
    dpi=300
)

plt.close()

# ============================================================
# 9. TICKET CREATION BY HOUR
# ============================================================

hourly_tickets = (
    df["Created_Hour"]
    .value_counts()
    .reindex(range(24), fill_value=0)
)

print("\nTicket Volume by Hour:")
print(hourly_tickets)

plt.figure(figsize=(12, 6))

hourly_tickets.plot(
    kind="line",
    marker="o",
    color="purple"
)

plt.title("Ticket Creation by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Number of Tickets")
plt.xticks(range(24))
plt.tight_layout()

plt.savefig(
    CHART_DIR / "08_hourly_ticket_volume.png",
    dpi=300
)

plt.close()

# ============================================================
# FINAL SUMMARY
# ============================================================

print("\n" + "=" * 60)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nTotal Charts Generated: 8")
print("Charts Saved At:", CHART_DIR)

# ============================================================
# FINAL DATA QUALITY VALIDATION
# ============================================================

print("\n" + "=" * 60)
print("FINAL DATA QUALITY VALIDATION")
print("=" * 60)

# Create validation checks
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

# Assign validation status
validation_report["Status"] = np.where(
    validation_report["Issue_Count"] == 0,
    "PASS",
    "FAIL"
)

print("\nData Quality Validation Report:")
print(validation_report.to_string(index=False))

# Calculate total passed and failed checks
passed_checks = (
    validation_report["Status"] == "PASS"
).sum()

failed_checks = (
    validation_report["Status"] == "FAIL"
).sum()

print("\nTotal Validation Checks:", len(validation_report))
print("Passed Checks:", passed_checks)
print("Failed Checks:", failed_checks)

# Stop export if validation fails
if failed_checks > 0:
    raise ValueError(
        "Data quality validation failed. "
        "Review the issues before exporting."
    )

# ============================================================
# EXPORT CLEANED DATASET
# ============================================================

print("\n" + "=" * 60)
print("EXPORTING CLEANED DATASET")
print("=" * 60)

# Define processed data folder
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# Create folder if required
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Define output file paths
CLEANED_DATA_PATH = (
    PROCESSED_DIR / "it_service_desk_tickets_cleaned.csv"
)

VALIDATION_REPORT_PATH = (
    PROCESSED_DIR / "data_quality_report.csv"
)

# Export cleaned dataset
df_clean.to_csv(
    CLEANED_DATA_PATH,
    index=False,
    encoding="utf-8"
)

# Export validation report
validation_report.to_csv(
    VALIDATION_REPORT_PATH,
    index=False
)

# Reload exported dataset for verification
exported_df = pd.read_csv(CLEANED_DATA_PATH)

# Verify exported dataset dimensions
assert exported_df.shape == df_clean.shape, (
    "Exported dataset shape does not match."
)

# Verify missing value counts after export
assert exported_df.isna().sum().equals(
    df_clean.isna().sum()
), "Missing value counts changed during export."

# Calculate file size in MB
file_size = (
    CLEANED_DATA_PATH.stat().st_size / (1024 ** 2)
)

# Display final export summary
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