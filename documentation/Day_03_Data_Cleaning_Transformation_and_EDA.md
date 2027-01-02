# Day 3 – Data Cleaning, Transformation and Exploratory Data Analysis

**Date:** 2 January 2027  
**Project:** IT Service Desk & SLA Analytics  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, VS Code and Git

---

## 1. Objective of the Day

After completing the environment setup on Day 1 and business requirements, KPI definitions, stakeholder analysis and dataset generation on Day 2, I started working on the data preparation and analytical phase of my project.

My main objective was to understand the raw dataset, identify potential data quality issues, clean and transform the data, create meaningful analytical features and perform exploratory data analysis.

I also wanted to prepare a reliable dataset that could be used for further SQL analysis and Power BI dashboard development.

## 2. Project Environment Verification

I started by opening my existing project folder in Visual Studio Code and checking the project environment.

I used the following commands:

```powershell
python --version
python -m pip --version
git status
tree /F
```

The purpose of these commands was to check the Python installation, package manager, Git repository status and project folder structure.

I confirmed that my existing raw dataset, Python scripts and previous documentation were available in their respective folders.

## 3. Python Library Installation

Before starting data analysis, I installed the Python libraries required for data manipulation, numerical calculations and visualization.

```powershell
python -m pip install pandas numpy matplotlib seaborn
```

### Libraries and Their Uses

| Library | Purpose |
|---|---|
| Pandas | Loading, cleaning, filtering, transforming and analyzing structured data. |
| NumPy | Numerical calculations, conditional operations and feature engineering. |
| Matplotlib | Creating and exporting charts and visualizations. |
| Seaborn | Applying statistical visualization styles and improving chart readability. |
| Pathlib | Managing project directories and file paths dynamically. |

Pathlib is part of Python's standard library and does not require a separate installation.

I verified the installed libraries using:

```powershell
python -c "import pandas, numpy, matplotlib, seaborn; print('All libraries installed successfully!')"
```

## 4. Dataset Loading and Data Profiling

I created a new Python script named:

`python/data_cleaning.py`

I loaded the raw CSV dataset using Pandas.

```python
df = pd.read_csv(RAW_DATA_PATH)
```

Instead of immediately modifying the dataset, I first performed data profiling to understand its structure and quality.

I examined:

- Total number of records and columns.
- Column names.
- First five records.
- Data types.
- Missing values.
- Duplicate records.
- Descriptive statistics.

### Important Python Functions Used

```python
df.shape
df.head()
df.info()
df.dtypes
df.isnull().sum()
df.duplicated().sum()
df.describe()
```

These functions helped me understand the dataset before performing any cleaning operations.

### Initial Dataset Summary

| Parameter | Result |
|---|---:|
| Total records | 50,000 |
| Original columns | 16 |
| Average response time | 62.16 minutes |
| Average resolution time | 22.82 hours |
| Average SLA target | 27.81 hours |
| Average CSAT score | 3.65 out of 5 |

This initial analysis gave me a better understanding of the IT service desk's simulated operational performance.

## 5. Missing Value Analysis

One of the most important tasks I performed today was identifying and understanding missing values.

I calculated both the total number and percentage of missing values.

```python
missing_count = df.isnull().sum()

missing_percentage = (
    missing_count / len(df)
) * 100
```

### Missing Values Identified

| Column | Missing Records | Percentage |
|---|---:|---:|
| Response_Time_Minutes | 2 | 0.004% |
| Resolution_Time_Hours | 7,667 | 15.334% |
| CSAT_Score | 7,667 | 15.334% |

I investigated the two tickets with missing response times.

Both tickets were in progress, had no recorded first response date and had a pending SLA status.

This helped me understand that missing values are not always data quality errors.

For example, an unresolved ticket may not have a resolution date or resolution time because the resolution process has not yet been completed.

### My Cleaning Decision

I decided not to replace these business-justified missing values with zero or average values.

Replacing missing resolution times with zero would incorrectly indicate that unresolved tickets were resolved immediately.

Similarly, replacing missing customer satisfaction scores with average values would introduce feedback that customers had not actually provided.

Preserving these missing values helps maintain the accuracy of future business calculations.

## 6. Data Cleaning and Validation

After understanding the dataset, I created a separate working copy.

```python
df_clean = df.copy()
```

This allowed me to perform cleaning operations without modifying the original DataFrame or raw CSV file.

### Cleaning Operations Performed

- Removed unnecessary whitespace from column names.
- Standardized categorical text by removing leading and trailing spaces.
- Checked for duplicate records.
- Applied exact duplicate removal.
- Checked for duplicate and missing ticket IDs.
- Examined unique categorical values.
- Analyzed missing values against ticket status.

I used the following functions:

```python
df_clean.columns.str.strip()
df_clean.drop_duplicates()
df_clean["Ticket_ID"].duplicated()
df_clean["Status"].value_counts()
df_clean["Priority"].unique()
```

### Data Cleaning Results

| Parameter | Result |
|---|---:|
| Original records | 50,000 |
| Cleaned records | 50,000 |
| Records removed | 0 |
| Data retention | 100% |

No records needed to be removed during the cleaning operation.

This step helped me understand the importance of preserving raw data and maintaining data integrity throughout an analytical project.

## 7. Data Transformation and Date-Time Validation

CSV files may store dates as text. To perform time-based analysis, I converted the relevant date columns into datetime format.

The columns transformed were:

- Created_Date
- First_Response_Date
- Resolved_Date

```python
df_clean[column] = pd.to_datetime(
    df_clean[column],
    errors="coerce"
)
```

The `errors="coerce"` parameter converts invalid date values into `NaT`, which represents a missing datetime value.

### Logical Validation Checks

I implemented checks to identify:

- Missing ticket creation dates.
- First response dates occurring before ticket creation.
- Resolution dates occurring before ticket creation.
- Resolution dates occurring before the first response.
- Negative response times.
- Negative resolution times.
- Invalid SLA targets.
- Customer satisfaction scores outside the allowed rating scale.

These validations were important because a dataset can have valid data types but still contain logically incorrect information.

## 8. Feature Engineering

Once the dataset was cleaned and transformed, I performed feature engineering.

Feature engineering helped me create additional business-oriented columns from existing information.

I added 17 analytical features to support future SQL queries, Power BI visualizations and KPI calculations.

### Date-Based Features

| Feature | Purpose |
|---|---|
| Created_Year | Yearly ticket analysis. |
| Created_Month | Monthly ticket analysis. |
| Created_Month_Number | Correct month sorting. |
| Created_Year_Month | Monthly trends across multiple years. |
| Created_Quarter | Quarterly performance analysis. |
| Created_Day | Weekday workload analysis. |
| Created_Day_Number | Correct weekday sorting. |
| Created_Hour | Hourly ticket volume analysis. |
| Is_Weekend | Weekend workload identification. |

### Business and Performance Features

| Feature | Purpose |
|---|---|
| Is_Resolved | Identifies resolved tickets. |
| Is_Unresolved | Identifies unresolved tickets. |
| SLA_Met_Flag | Identifies tickets meeting SLA. |
| SLA_Breached_Flag | Identifies tickets breaching SLA. |
| SLA_Pending_Flag | Identifies pending SLA outcomes. |
| Reopened_Flag | Identifies reopened tickets. |
| CSAT_Category | Classifies customer satisfaction. |
| SLA_Variance_Hours | Measures resolution time against the SLA target. |

### Binary Flag Creation

I converted several business conditions into binary values.

A value of 1 represents a true condition, while 0 represents a false condition.

```python
df_clean["Is_Resolved"] = (
    df_clean["Resolved_Date"].notna().astype(int)
)
```

These flags will simplify aggregation and KPI calculations in SQL and Power BI.

### Customer Satisfaction Classification

I classified customer feedback using the following project-specific business rules:

| CSAT Score | Classification |
|---|---|
| 4 or 5 | Satisfied |
| 3 | Neutral |
| 1 or 2 | Dissatisfied |
| Missing | Not Rated |

### SLA Variance Calculation

I created an additional column to calculate the difference between actual resolution time and the assigned SLA target.

```python
df_clean["SLA_Variance_Hours"] = (
    df_clean["Resolution_Time_Hours"] -
    df_clean["SLA_Target_Hours"]
)
```

A negative variance indicates resolution before the SLA target, while a positive variance indicates resolution after the target.

Unresolved tickets retain missing variance values.

### Dataset Transformation Summary

| Parameter | Value |
|---|---:|
| Original columns | 16 |
| Additional features | 17 |
| Expected final columns | 33 |
| Total records | 50,000 |

## 9. Exploratory Data Analysis (EDA)

After preparing the dataset, I created another Python script:

`python/exploratory_data_analysis.py`

I separated the exploratory analysis from the data cleaning script to maintain a more organized project structure.

I imported the cleaned DataFrame from the existing cleaning script.

```python
from data_cleaning import df_clean
```

I used Pandas for aggregations, Matplotlib for chart creation and Seaborn for visualization styling.

### Business KPIs Analyzed

- Total tickets.
- Resolved tickets.
- Unresolved tickets.
- Resolution rate.
- SLA compliance rate.
- SLA breach rate.
- Average response time.
- Average resolution time.
- Average customer satisfaction score.

### KPI Calculation Logic

**Resolution Rate**

Resolved Tickets / Total Tickets × 100

**SLA Compliance Rate**

SLA Met Tickets / (SLA Met Tickets + SLA Breached Tickets) × 100

**SLA Breach Rate**

SLA Breached Tickets / (SLA Met Tickets + SLA Breached Tickets) × 100

For the exploratory analysis, I excluded pending SLA tickets from the compliance and breach rate denominators because their final outcomes were not yet known.

This calculation logic will be checked against the existing KPI definitions before dashboard development.

## 10. Data Visualizations

I successfully generated eight analytical charts.

| Chart | Business Purpose |
|---|---|
| Tickets by Department | Understand departmental workload. |
| Tickets by Category | Identify common technical issues. |
| Priority Distribution | Understand ticket urgency distribution. |
| SLA Status Distribution | Evaluate SLA performance. |
| Monthly Ticket Trend | Identify changes in ticket volume over time. |
| SLA Breach Rate by Priority | Identify priority levels with higher breach rates. |
| Customer Satisfaction Distribution | Understand customer feedback. |
| Ticket Creation by Hour | Identify peak ticket creation hours. |

I saved the charts automatically in:

`screenshots/eda/`

I used a resolution of 300 DPI to generate high-quality visualizations.

```python
plt.savefig(
    CHART_DIR / "chart_name.png",
    dpi=300
)

plt.close()
```

### Generated Chart Files

- `01_tickets_by_department.png`
- `02_tickets_by_category.png`
- `03_priority_distribution.png`
- `04_sla_distribution.png`
- `05_monthly_ticket_trend.png`
- `06_sla_breach_by_priority.png`
- `07_customer_satisfaction.png`
- `08_hourly_ticket_volume.png`

These charts provide an initial understanding of the simulated service desk operations before developing the interactive Power BI dashboard.

## 11. Final Data Quality Validation

Before exporting the dataset, I implemented 15 automated validation checks.

The validation process included:

1. Expected record count.
2. Expected column count.
3. Duplicate records.
4. Duplicate ticket IDs.
5. Missing ticket IDs.
6. Missing creation dates.
7. Invalid response dates.
8. Invalid resolution dates.
9. Invalid date sequences.
10. Negative response times.
11. Negative resolution times.
12. Invalid SLA targets.
13. Invalid CSAT scores.
14. SLA flag inconsistencies.
15. Resolution flag inconsistencies.

I created a structured validation report that assigns either PASS or FAIL to each check.

```python
validation_report["Status"] = np.where(
    validation_report["Issue_Count"] == 0,
    "PASS",
    "FAIL"
)
```

I also implemented an exception-handling mechanism to prevent the export when validation checks fail.

```python
if failed_checks > 0:
    raise ValueError(
        "Data quality validation failed."
    )
```

This approach helped me understand how automated data quality controls can prevent incorrect datasets from entering downstream analytical systems.

## 12. Cleaned Dataset Export

After implementing the validation process, I exported the cleaned dataset and data quality report into the processed data folder.

```python
df_clean.to_csv(
    CLEANED_DATA_PATH,
    index=False,
    encoding="utf-8"
)
```

### Output Files

`data/processed/it_service_desk_tickets_cleaned.csv`

`data/processed/data_quality_report.csv`

I also implemented checks to reload the exported dataset and compare its dimensions and missing value counts with the cleaned DataFrame.

The original raw CSV file was preserved separately.

## 13. Commands Executed During Day 3

```powershell
python --version
python -m pip --version
git status
tree /F
python -m pip install pandas numpy matplotlib seaborn
python -c "import pandas, numpy, matplotlib, seaborn; print('All libraries installed successfully!')"
python python/data_cleaning.py
python python/exploratory_data_analysis.py
```

## 14. Challenges and Important Decisions

### Understanding Missing Values

Initially, the presence of thousands of missing values could appear to be a major data quality problem.

However, after examining the business context, I understood that unresolved tickets may naturally have missing resolution information and customer feedback.

I decided to preserve valid missing values instead of applying unnecessary imputation.

### Maintaining Data Integrity

I wanted to ensure that the original dataset remained unchanged.

To achieve this, I created a separate working DataFrame and exported the processed data into a different folder.

### Preparing Data for Business Analysis

The original dataset contained useful operational information, but additional features were required to simplify analytical calculations.

I created date-based features, binary flags, satisfaction categories and SLA variance calculations to make the dataset more suitable for business intelligence.

### Preventing Incorrect Data Export

I implemented automated validation checks and conditional export logic so that detected data quality issues could be investigated before the dataset was used for further analysis.

## 15. Skills and Learning Outcomes

Through today's practical implementation, I improved my understanding of:

- Python programming for data analytics.
- Pandas DataFrame operations.
- Data profiling and descriptive statistics.
- Missing value analysis.
- Data cleaning and standardization.
- Business-driven data quality validation.
- Date and time transformation.
- Feature engineering.
- Binary flag creation.
- Exploratory data analysis.
- Business KPI calculations.
- Matplotlib and Seaborn visualizations.
- CSV export and verification.
- Maintaining a structured analytical project.

The most important thing I learned today is that data cleaning is not simply about removing duplicates or filling missing values. It requires an understanding of the business process behind the data.

## 16. Updated Project Structure

```text
IT-Service-Desk-SLA-Analytics/
|
|-- data/
|   |-- raw/
|   |   `-- it_service_desk_tickets.csv
|   `-- processed/
|       |-- it_service_desk_tickets_cleaned.csv
|       `-- data_quality_report.csv
|
|-- documentation/
|   |-- Business_Requirements.md
|   |-- KPI_Definitions.md
|   |-- Stakeholder_Analysis.md
|   |-- Day_01_Environment_Setup.md
|   |-- Day_02_Business_Requirements_and_Dataset_Generation.md
|   `-- Day_03_Data_Cleaning_Transformation_and_EDA.md
|
|-- python/
|   |-- generate_dataset.py
|   |-- data_cleaning.py
|   `-- exploratory_data_analysis.py
|
|-- screenshots/
|   `-- eda/
|
|-- sql/
|-- powerbi/
|-- .gitignore
`-- README.md
```

## 17. Day 3 Deliverables

- Data cleaning and transformation Python script.
- Exploratory data analysis Python script.
- Seventeen additional analytical features.
- Eight analytical visualizations.
- Automated data quality validation logic.
- Cleaned dataset export.
- Data quality report export.
- Detailed Day 3 project documentation.

## 18. Personal Reflection

Today was an important milestone in my IT Service Desk & SLA Analytics project because I moved from dataset generation to practical data analysis.

I gained hands-on experience in understanding raw data, identifying potential quality issues, making business-driven cleaning decisions and preparing meaningful analytical features.

I also understood how Python can automate repetitive data preparation and validation tasks, making the analytical process more reliable and efficient.

This experience helped me connect theoretical data analytics concepts with practical implementation.

The next phase of my project will focus on using the prepared dataset for further database and business intelligence analysis.

---




### Troubleshooting the Missing Processed Dataset

During the final verification of my project deliverables, I encountered a `FileNotFoundException` while attempting to access the data quality report through PowerShell.

Initially, I noticed that the processed data folder was empty, even though the exploratory data analysis had successfully generated eight charts.

I investigated the issue by checking my `data_cleaning.py` script and searching for the final data quality validation and dataset export sections.

I discovered that the script ended after the feature engineering section and that the final validation and export code had not been added.

To resolve this issue, I added the missing code, saved the Python script and executed it again.

I also improved the validation process by saving the data quality report before checking whether the validation had failed. This ensures that validation results remain available for troubleshooting even when the cleaned dataset cannot be exported.

After executing the updated script, the dataset export completed successfully.

This experience helped me understand the importance of:

- Verifying actual output files rather than relying only on execution confirmations.
- Identifying the root cause of errors systematically.
- Reviewing script completeness before execution.
- Maintaining data quality reports for troubleshooting.
- Validating project deliverables before committing changes to GitHub.

This was a valuable practical debugging experience that improved my understanding of end-to-end data preparation workflows.

-----

**Day 3 Technical Tasks: Completed based on execution confirmation.**

**Final validation counts and GitHub commit: To be verified before closing Day 3.**