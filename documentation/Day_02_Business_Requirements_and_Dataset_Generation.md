
# Day 02 – Business Understanding, Requirement Analysis and Dataset Generation

## Project Information

- **Project Name:** IT Service Desk & SLA Analytics
- **Prepared By:** Chaitrali Suresh Pande
- **Date:** 01–02 January 2027
- **Project Type:** End-to-End Data Analytics Project
- **Development Environment:** Visual Studio Code
- **Programming Language:** Python
- **Version Control:** Git and GitHub

---

## 1. Introduction – How I Started Day 2

On Day 1, I focused on setting up the development environment, installing the necessary tools, organizing the project folder structure and connecting my local project with GitHub.

After completing the initial setup, I started Day 2 with the intention of understanding the actual business problem behind my project.

Instead of directly starting with Python coding, SQL queries or Power BI dashboards, I wanted to understand why this project was required, who would use it and what business problems it would help solve.

I approached this project as a Data Analyst working on a simulated IT Service Desk Analytics project.

My main focus for Day 2 was to build a strong foundation for the upcoming technical implementation.

---

## 2. Objectives of Day 2

The objectives I wanted to achieve today were:

- Understand how an IT service desk operates.
- Understand the business problem.
- Prepare a Business Requirements Document.
- Identify the stakeholders and their expectations.
- Define important business KPIs.
- Install the required Python libraries.
- Understand the purpose of each library.
- Generate a realistic synthetic dataset using Python.
- Perform initial data profiling.
- Identify missing values and duplicate records.
- Understand SLA calculations.
- Validate the generated data against business rules.
- Document my learning journey.

---

## 3. Reopening the Project in Visual Studio Code

I started by opening the project that I had created on Day 1.

I opened the following project folder in VS Code:

```text
C:\Users\hp\IT-Service-Desk-SLA-Analytics
```

I used the integrated PowerShell terminal in VS Code to execute commands, create documentation files, install Python packages and run Python scripts.

This allowed me to manage the entire project from a single development environment.

### Why am I using VS Code?

VS Code allows me to work with Python, SQL, Markdown documentation and Git within the same application.

It helps me organize project files, identify coding errors, execute programs and maintain version control.

---

## 4. Understanding the IT Service Desk Business Scenario

Before preparing the dataset, I first tried to understand how an IT service desk works.

Imagine an organization with thousands of employees working across different departments.

Employees may face problems such as:

- Laptop or hardware issues.
- Internet connectivity problems.
- Software installation issues.
- Password reset requests.
- Application access problems.
- Email-related issues.
- System performance issues.

Whenever an employee faces a technical problem, they raise a support ticket.

The ticket is assigned to a support agent who investigates the issue and tries to resolve it within a specified time.

However, when an organization receives thousands of tickets, manually tracking every ticket becomes difficult.

Management needs a centralized reporting system to understand whether the IT support team is performing efficiently.

This is where data analytics becomes useful.

Through this project, I want to develop an analytics solution that converts service desk ticket data into meaningful business insights.

---

## 5. Understanding the Business Problem

I identified several business questions that the organization might want to answer.

For example:

- How many support tickets are generated?
- How many tickets are resolved?
- How many tickets are still unresolved?
- Which department raises the most tickets?
- Which technical issues occur frequently?
- How quickly do support agents respond?
- How long does it take to resolve a ticket?
- Are tickets being resolved within SLA targets?
- Which agents are handling more tickets?
- Why are certain tickets reopened?
- Are employees satisfied with the support they receive?

These questions helped me understand that the dashboard should not simply display numbers.

It should help stakeholders identify operational problems and make better decisions.

---

## 6. Creating the Business Requirements Document (BRD)

After understanding the business problem, my first practical activity was to create a Business Requirements Document.

A BRD is a document that explains what the business needs and what the project is expected to achieve.

### Command Used

```powershell
New-Item documentation/Business_Requirements.md -ItemType File
```

### Understanding the Command

- New-Item: Creates a new file or folder.
- documentation/: Specifies the destination folder.
- Business_Requirements.md: Specifies the file name.
- -ItemType File: Indicates that a file should be created.

The .md extension represents a Markdown file.

Markdown is a lightweight formatting language that allows me to create structured documentation using headings, tables, lists and code blocks.

It is particularly useful for maintaining project documentation on GitHub.

### What I Documented in the BRD

The document covers the business problem, project objectives, project scope, functional requirements, non-functional requirements, reporting expectations and success criteria.

### Why Did I Create the BRD?

In a real-world project, a Data Analyst cannot simply start developing a dashboard without understanding the business requirements.

For example, management may be interested in SLA performance, while support agents may be more interested in their assigned tickets.

Without understanding these requirements, the final dashboard may not solve the actual business problem.

Creating the BRD helped me establish a clear direction for the project.

### Document Created

[Business Requirements Document](Business_Requirements.md)

---

## 7. Understanding Stakeholders

After defining the business requirements, I wanted to understand who would actually use the analytics solution.

A stakeholder is a person or group that has an interest in the project or is affected by its outcome.

Different stakeholders have different expectations from the same dataset.

### Command Used

```powershell
New-Item documentation/Stakeholder_Analysis.md -ItemType File
```

### Representative Stakeholders Identified

| Stakeholder | What They Want to Understand |
|---|---|
| IT Service Desk Manager | Overall ticket volume and team performance |
| Support Agents | Assigned tickets and resolution performance |
| SLA Manager | SLA compliance and breached tickets |
| Department Managers | Technical issues affecting their departments |
| Senior Management | Overall operational efficiency |
| Data Analyst | Data patterns, trends and business insights |

These stakeholder roles are part of the simulated business scenario.

### Real-World Example

Suppose the IT Service Desk Manager notices that a large number of network-related tickets are being breached.

The manager can use the dashboard to investigate the affected departments, ticket priorities and support team workload.

This information can help the manager decide whether additional resources or process improvements are required.

### What I Learned

A single dashboard may be used by multiple stakeholders, but their requirements may be different.

Understanding the target audience is an important part of dashboard development.

### Document Created

[Stakeholder Analysis Document](Stakeholder_Analysis.md)

---

## 8. Defining Key Performance Indicators (KPIs)

Once I understood the business requirements and stakeholders, the next step was to identify what should be measured.

KPI stands for Key Performance Indicator.

A KPI is a measurable value that helps an organization understand how effectively it is achieving its objectives.

### Command Used

```powershell
New-Item documentation/KPI_Definitions.md -ItemType File
```

### Important KPIs Identified

| KPI | Meaning |
|---|---|
| Total Tickets | Total number of support tickets |
| Resolved Tickets | Number of tickets that have been resolved |
| Unresolved Tickets | Number of tickets that are still outstanding |
| SLA Compliance | Percentage of eligible tickets meeting SLA targets |
| SLA Breach Rate | Percentage of eligible tickets exceeding SLA targets |
| Average Response Time | Average time taken to respond to tickets |
| Average Resolution Time | Average time taken to resolve tickets |
| Reopened Ticket Rate | Percentage of tickets that have been reopened |
| CSAT Score | Customer satisfaction measurement |
| Agent Performance | Measures related to support agent efficiency |

### Understanding KPIs Through an Example

Suppose an organization receives 100 tickets.

Out of these, 80 tickets are resolved within the SLA target and 20 tickets exceed the target.

If all 100 tickets are eligible for SLA measurement:

SLA Compliance = (80 / 100) × 100 = 80%

SLA Breach Rate = (20 / 100) × 100 = 20%

This helps management understand how effectively the support team is meeting its commitments.

The actual project calculations will follow the eligibility rules defined in the KPI document.

### Why Define KPIs Before Generating Data?

Defining KPIs helped me understand which columns were required in the dataset.

For example:

- To calculate resolution time, I need creation and resolution timestamps.
- To calculate SLA compliance, I need resolution time and SLA target hours.
- To measure customer satisfaction, I need CSAT scores.
- To analyze agent performance, I need assigned agent information.

This helped me design a dataset based on business requirements rather than generating random columns without a purpose.

### Document Created

[KPI Definitions Document](KPI_Definitions.md)

---

## 9. Deciding the Dataset Source

After completing the business documentation, I needed a dataset for the project.

Real organizational service desk data may contain confidential information such as employee names, internal technical issues and operational details.

Therefore, I decided to generate a synthetic dataset using Python.

### What Is Synthetic Data?

Synthetic data is artificially generated data that is designed to represent realistic business scenarios.

It does not require access to actual organizational records.

For example, instead of using real employee names, I can generate artificial employee names using a Python library.

Similarly, I can generate ticket priorities, departments, timestamps and SLA statuses.

### Why Did I Choose Synthetic Data?

- To avoid using confidential organizational information.
- To generate a large number of records.
- To simulate different business scenarios.
- To control the dataset structure.
- To practice realistic data analysis.
- To make the dataset generation process repeatable.

I decided to work with 50,000 ticket records so that I could practice analyzing a reasonably large dataset instead of working with only a few manually created Excel records.

---

## 10. Checking the Python Environment

Before writing the dataset generation script, I checked whether the required Python libraries were available.

### Command Used

```powershell
python -m pip list
```

### Understanding the Command

- python: Executes Python.
- -m: Runs a Python module.
- pip: Python package management tool.
- list: Displays installed packages.

This command helped me inspect the packages available in the active Python environment.

I then checked the specific libraries required for my project.

```powershell
python -m pip show pandas numpy faker
```

### Problem Encountered

I received the following warning:

```text
WARNING: Package(s) not found: faker, numpy, pandas
```

This indicated that the required packages were not installed in the Python environment being used.

Instead of ignoring the warning, I installed the missing libraries.

---

## 11. Installing Required Python Libraries

### Installation Command

```powershell
python -m pip install pandas numpy faker
```

### What Is pip?

pip is a package management tool used to install and manage external Python libraries.

Python provides many built-in features, but external libraries help developers perform specialized tasks without writing everything from scratch.

For this project, I installed three external libraries:

- Pandas
- NumPy
- Faker

### Why Did I Install These Libraries?

Pandas helps me work with tabular data.

NumPy helps me perform numerical calculations, generate values and apply conditional logic.

Faker helps me generate realistic artificial information.

Together, these libraries allow me to automate the creation and analysis of thousands of ticket records.

---

## 12. Understanding Each Python Library

### 12.1 Pandas

Pandas is a Python library used for data manipulation, data cleaning and data analysis.

It allows me to work with structured data in the form of rows and columns.

I can think of a Pandas DataFrame as a programmable table similar to an Excel worksheet.

### Import Statement

```python
import pandas as pd
```

Here, pd is an alias for Pandas.

Instead of writing pandas repeatedly, I can simply use pd.

### Simple Example

```python
import pandas as pd

data = {
    "Ticket_ID": ["T001", "T002", "T003"],
    "Status": ["Resolved", "Open", "Pending"]
}

df = pd.DataFrame(data)

print(df)
```

### Output

```text
  Ticket_ID    Status
0      T001  Resolved
1      T002      Open
2      T003   Pending
```

### How Pandas Helps in My Project

- Creates the ticket dataset.
- Converts generated records into a DataFrame.
- Exports data into CSV format.
- Reads CSV files.
- Counts records and columns.
- Identifies missing values.
- Detects duplicate records.
- Calculates ticket distributions.
- Supports business rule validation.

Pandas will also be one of the main libraries used during the upcoming data cleaning phase.

---

### 12.2 NumPy

NumPy stands for Numerical Python.

It is used for numerical calculations, arrays, random value generation and efficient conditional operations.

### Import Statement

```python
import numpy as np
```

Here, np is an alias for NumPy.

### Simple Example

```python
import numpy as np

resolution_times = np.array([2, 4, 6, 8])

print(np.mean(resolution_times))
```

### Output

```text
5.0
```

This calculates the average resolution time.

### Conditional Logic Example

```python
import numpy as np

resolution_hours = np.array([2, 10, 4])
sla_target = np.array([4, 8, 4])

sla_status = np.where(
    resolution_hours <= sla_target,
    "Met",
    "Breached"
)

print(sla_status)
```

### Output

```text
['Met' 'Breached' 'Met']
```

### How NumPy Helps in My Project

- Generates numerical values.
- Supports randomized dataset creation.
- Applies SLA business rules.
- Performs calculations efficiently.
- Helps validate large numbers of records.

Instead of manually checking thousands of tickets, NumPy allows me to apply the same condition to multiple records efficiently.

---

### 12.3 Faker

Faker is a Python library used to generate realistic artificial data.

### Import Statement

```python
from faker import Faker
```

### Simple Example

```python
from faker import Faker

fake = Faker()

print(fake.name())
```

### Example Output

```text
Michael Johnson
```

The generated name may be different each time.

### How Faker Helps in My Project

Faker allows me to create artificial employee and support agent information without using real organizational records.

Manually creating thousands of names would be time-consuming.

Using Faker makes this process automated and scalable.

---

### 12.4 datetime

datetime is a built-in Python module used to work with dates and times.

### Import Statement

```python
from datetime import datetime
```

### Example

```python
from datetime import datetime

ticket_created = datetime(2027, 1, 1, 10, 30)

print(ticket_created)
```

### Output

```text
2027-01-01 10:30:00
```

### How It Helps in My Project

It allows me to represent ticket creation, response and resolution timestamps.

---

### 12.5 timedelta

timedelta is a class available within Python's datetime module.

It represents a duration or difference between dates and times.

### Example

```python
from datetime import datetime, timedelta

created_date = datetime(2027, 1, 1, 10, 0)

resolved_date = created_date + timedelta(hours=5)

print(resolved_date)
```

### Output

```text
2027-01-01 15:00:00
```

### How It Helps in My Project

- Adds response time to ticket creation time.
- Generates resolution timestamps.
- Represents SLA durations.
- Helps calculate time differences.

---

### 12.6 pathlib

pathlib is a built-in Python module used to manage file and folder paths.

### Import Statement

```python
from pathlib import Path
```

### Example

```python
from pathlib import Path

output_folder = Path("data/raw")

output_folder.mkdir(
    parents=True,
    exist_ok=True
)
```

This creates the required folder if it does not already exist.

### Understanding the Parameters

- parents=True: Creates missing parent directories.
- exist_ok=True: Avoids an error if the directory already exists.

### How It Helps in My Project

It helps manage the location where the generated CSV file will be stored.

Unlike Pandas, NumPy and Faker, datetime and pathlib are built into Python and do not require separate installation.

---

## 13. Verifying Library Installation

After installing the packages, I wanted to confirm that Python could access them.

### Command Used

```powershell
python -m pip show pandas numpy faker
```

This command displays package information such as the package name, version, installation location and dependencies.

I also performed an import test.

```powershell
python -c "import pandas; import numpy; from faker import Faker; print('All required libraries installed successfully')"
```

### Output

```text
All required libraries installed successfully
```

### What I Learned

Installing a package does not automatically guarantee that the correct Python environment is using it.

Therefore, performing an import test is a useful way to confirm that the libraries are accessible.

---

## 14. Creating the Dataset Generation Python File

After verifying the required libraries, I created a separate Python file for dataset generation.

### Command Used

```powershell
New-Item python/generate_dataset.py -ItemType File
```

### File Created

```text
python/generate_dataset.py
```

I kept the Python script inside the python folder to maintain an organized project structure.

This makes the project easier to understand and maintain.

---

## 15. Understanding the Dataset Generation Script

I started the script by importing the required libraries.

```python
import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
from pathlib import Path
```

The script was designed to simulate the lifecycle of an IT service desk ticket.

### Dataset Generation Workflow

The process follows these major activities:

1. Initialize the configuration.
2. Generate unique ticket IDs.
3. Generate artificial employee information.
4. Assign departments.
5. Assign ticket categories.
6. Assign ticket priorities.
7. Assign ticket statuses.
8. Assign support agents.
9. Generate ticket creation timestamps.
10. Generate first response timestamps.
11. Generate resolution timestamps.
12. Calculate response and resolution durations.
13. Assign SLA target hours.
14. Determine SLA status.
15. Generate reopened ticket information.
16. Generate customer satisfaction scores.
17. Convert the generated records into a DataFrame.
18. Export the dataset into a CSV file.

### Why Generate Ticket IDs?

Every ticket should have a unique identifier.

This allows me to identify individual records, detect duplicates and potentially connect the ticket dataset with other tables in the future.

### Why Generate Departments?

Department information allows me to identify which business areas experience more IT-related problems.

### Why Generate Ticket Categories?

Ticket categories help me identify frequently occurring technical issues.

### Why Generate Ticket Priorities?

Not all technical problems have the same urgency.

Priority information helps simulate different levels of business impact and service expectations.

### Why Generate Ticket Statuses?

Ticket statuses help distinguish between resolved tickets and tickets that are still being processed.

### Why Generate Timestamps?

Timestamps are required to calculate response time, resolution time and SLA performance.

### Why Generate CSAT Scores?

CSAT stands for Customer Satisfaction.

It helps measure how satisfied employees are with the support they receive.

### Complete Source Code

The complete dataset generation script is maintained separately to avoid duplicating the source code in multiple files.

[View Complete Dataset Generation Script](../python/generate_dataset.py)

---

## 16. Understanding SLA Business Logic

SLA stands for Service Level Agreement.

In this project, the SLA target represents the allowed time for resolving a support ticket.

For example, suppose a ticket has an SLA target of 8 hours.

If the support agent resolves it within 5 hours, the SLA is Met.

If the support agent takes 12 hours, the SLA is Breached.

If the ticket is unresolved but has not yet exceeded its deadline, its SLA status is Pending.

### Example

| Ticket | Resolution Time | SLA Target | SLA Status |
|---|---:|---:|---|
| T001 | 5 hours | 8 hours | Met |
| T002 | 12 hours | 8 hours | Breached |
| T003 | 4 hours | 4 hours | Met |

This business logic is important because SLA performance is one of the main objectives of the project.

---

## 17. Executing the Dataset Generation Script

After preparing the Python script, I executed it.

### Command Used

```powershell
python python/generate_dataset.py
```

### Understanding the Command

- python: Starts the Python interpreter.
- python/generate_dataset.py: Specifies the script to execute.

### Execution Result

```text
Dataset Generation Completed!
```

The script successfully generated the synthetic dataset.

This was an important achievement because I was able to automate the creation of 50,000 ticket records using Python instead of manually preparing the records.

---

## 18. Challenge Faced – Python Interpreter Mismatch

While working on the Python script, I noticed yellow warning lines below the imported libraries in VS Code.

The script was executing successfully, but VS Code was displaying import-related warnings.

I observed that VS Code was initially using Python 3.15.3, while the installed packages were available in Python 3.11.

### What Was the Problem?

Multiple Python versions were available on my system.

The Python interpreter selected in VS Code was different from the environment where the required libraries were installed.

### How I Resolved It

1. Opened the VS Code Command Palette using Ctrl + Shift + P.
2. Searched for Python: Select Interpreter.
3. Selected Python 3.11 (64-bit).
4. Allowed VS Code to refresh its package information.
5. Verified that the import warnings disappeared.

### Final Result

The Python script executed successfully, and VS Code displayed zero problems after the interpreter was corrected.

### What I Learned

Whenever Python libraries appear to be missing, I should verify both the installation and the selected Python interpreter.

Useful troubleshooting commands include:

```powershell
python --version
```

```powershell
python -m pip --version
```

```powershell
python -c "import sys; print(sys.executable)"
```

These are useful commands for identifying the active Python environment.

This troubleshooting experience helped me understand that environment configuration is an important part of software development and data analytics.

---

## 19. Verifying the Generated CSV File

After generating the dataset, I checked whether the CSV file was actually created.

### Command Used

```powershell
Get-ChildItem data/raw
```

Get-ChildItem is a PowerShell command used to display files and folders inside a specified directory.

### Generated File

```text
data/raw/it_service_desk_tickets.csv
```

### File Information

| Property | Value |
|---|---|
| File Name | it_service_desk_tickets.csv |
| File Type | CSV |
| Dataset Type | Synthetic |
| File Size | 7,647,171 bytes |
| Approximate Size | 7.65 MB |
| Storage Location | data/raw/ |

### Why Store It in the Raw Folder?

The raw folder is used to preserve the original generated dataset.

During data cleaning, I will create a separate processed dataset instead of directly modifying the original data.

This is a useful data management practice because it allows me to compare the original and transformed datasets.

---

## 20. Understanding the Dataset Structure

The generated dataset contains 16 columns.

| Column | Purpose |
|---|---|
| Ticket_ID | Uniquely identifies each ticket |
| Created_Date | Stores ticket creation date and time |
| Employee_Name | Stores synthetic employee information |
| Department | Identifies the employee's department |
| Category | Identifies the type of technical issue |
| Priority | Represents ticket urgency |
| Status | Represents the current ticket status |
| Assigned_Agent | Identifies the assigned support agent |
| First_Response_Date | Stores the first response timestamp |
| Resolved_Date | Stores the resolution timestamp |
| Response_Time_Minutes | Measures first response duration |
| Resolution_Time_Hours | Measures ticket resolution duration |
| SLA_Target_Hours | Represents the allowed resolution time |
| SLA_Status | Indicates Met, Breached or Pending |
| Reopened | Indicates whether a ticket was reopened |
| CSAT_Score | Represents customer satisfaction |

Each column was included to support one or more business requirements.

---

## 21. Verifying the Number of Records and Columns

Generating a dataset is not enough.

I also need to confirm that the generated file contains the expected number of records and columns.

### Command Used

```powershell
python -c "import pandas as pd; df = pd.read_csv('data/raw/it_service_desk_tickets.csv'); print('Total Records:', df.shape[0]); print('Total Columns:', df.shape[1]); print('Column Names:', df.columns.tolist())"
```

### Understanding the Code

```python
df = pd.read_csv(
    "data/raw/it_service_desk_tickets.csv"
)
```

This reads the CSV file and stores its contents in a Pandas DataFrame.

```python
df.shape[0]
```

Returns the number of rows.

```python
df.shape[1]
```

Returns the number of columns.

```python
df.columns.tolist()
```

Returns the column names as a Python list.

### Actual Output

```text
Total Records: 50000
Total Columns: 16
```

### Conclusion

The dataset contained exactly 50,000 records and 16 columns.

The initial dataset structure verification was successful.

---

## 22. Performing Initial Data Profiling

Data profiling is the process of examining a dataset to understand its structure, content and quality.

Before cleaning the dataset, I wanted to understand what kind of data I was working with.

I performed the following checks:

- Data type inspection.
- Missing value analysis.
- Duplicate record analysis.
- Unique ticket ID verification.
- SLA status distribution.
- Business rule validation.

These activities helped me identify what additional work would be required during data preprocessing.

---

## 23. Checking Column Data Types

I inspected the data types of the generated dataset.

### Command Used

```powershell
python -c "import pandas as pd; df = pd.read_csv('data/raw/it_service_desk_tickets.csv'); print(df.dtypes)"
```

### What Is df.dtypes?

It displays the data type associated with each DataFrame column.

### Observed Data Types

| Column | Data Type |
|---|---|
| Category | str |
| Priority | str |
| Status | str |
| Assigned_Agent | str |
| First_Response_Date | str |
| Resolved_Date | str |
| Response_Time_Minutes | float64 |
| Resolution_Time_Hours | float64 |
| SLA_Target_Hours | int64 |
| SLA_Status | str |
| Reopened | str |
| CSAT_Score | float64 |

### Understanding the Data Types

- str: Represents textual information.
- int64: Represents integer values.
- float64: Represents numerical values that can contain decimals.

### Important Observation

The date columns were being interpreted as strings.

Although the values represent dates, CSV files do not preserve explicit datetime data types.

This means I will need to convert these columns into proper datetime formats during data cleaning.

### What I Learned

Incorrect data types can affect calculations, filtering, sorting and dashboard development.

Checking data types is an important activity before starting data transformation.

---

## 24. Performing Missing Value Analysis

The next activity was to identify missing values.

### Command Used

```powershell
python -c "import pandas as pd; df = pd.read_csv('data/raw/it_service_desk_tickets.csv'); print(df.isnull().sum())"
```

### Understanding the Code

```python
df.isnull()
```

Checks whether each value is missing.

It returns True for missing values and False for available values.

```python
df.isnull().sum()
```

Counts the missing values in each column.

### Actual Results

| Column | Missing Values |
|---|---:|
| First_Response_Date | 2 |
| Response_Time_Minutes | 2 |
| Resolved_Date | 7,667 |
| Resolution_Time_Hours | 7,667 |
| CSAT_Score | 7,667 |

### My Initial Observation

At first, seeing thousands of missing values might suggest that the dataset has quality problems.

However, after considering the business scenario, I understood that missing values can also represent meaningful business situations.

For example, if a ticket has not been resolved, it may not have a resolution timestamp or resolution duration.

Similarly, an employee may not provide a satisfaction score for an unresolved ticket.

The two missing response timestamps may represent tickets that have not yet received a response.

These interpretations still need row-level verification.

### Why Did I Not Remove Missing Values?

Removing all records with missing values could remove important information about unresolved tickets.

This would affect the backlog analysis and SLA reporting.

Therefore, I preserved the missing values and decided to investigate them further during the data cleaning phase.

### What I Learned

Missing values are not always errors.

A Data Analyst must understand the business context before deciding whether to remove, replace or retain missing data.

---

## 25. Checking Duplicate Records

Duplicate records can result in incorrect ticket counts and inaccurate KPI calculations.

Therefore, I checked both complete duplicate rows and duplicate ticket IDs.

### Command Used

```powershell
python -c "import pandas as pd; df = pd.read_csv('data/raw/it_service_desk_tickets.csv'); print('Duplicate Rows:', df.duplicated().sum()); print('Duplicate Ticket IDs:', df['Ticket_ID'].duplicated().sum()); print('Unique Ticket IDs:', df['Ticket_ID'].nunique())"
```

### Understanding the Code

```python
df.duplicated().sum()
```

Counts duplicate rows.

```python
df["Ticket_ID"].duplicated().sum()
```

Checks whether the same ticket ID appears multiple times.

```python
df["Ticket_ID"].nunique()
```

Counts unique ticket IDs.

### Actual Output

```text
Duplicate Rows: 0
Duplicate Ticket IDs: 0
Unique Ticket IDs: 50000
```

### Conclusion

All 50,000 ticket IDs were unique.

There were no duplicate rows or duplicate ticket IDs.

This confirmed that the generated dataset passed the duplicate record check.

### Real-World Importance

Suppose a ticket appears twice in a dataset.

A dashboard may count it as two tickets instead of one.

This could affect ticket volume, SLA compliance and agent performance calculations.

Checking duplicates helps prevent such reporting errors.

---

## 26. Analyzing SLA Status Distribution

After checking the basic data quality, I wanted to understand how the tickets were distributed across different SLA statuses.

### Command Used

```powershell
python -c "import pandas as pd; df = pd.read_csv('data/raw/it_service_desk_tickets.csv'); print('SLA Status Distribution:'); print(df['SLA_Status'].value_counts()); print('SLA Status Percentage:'); print(df['SLA_Status'].value_counts(normalize=True)*100)"
```

### Understanding the Code

```python
df["SLA_Status"].value_counts()
```

Counts how many tickets belong to each SLA status.

```python
df["SLA_Status"].value_counts(normalize=True)
```

Calculates the proportion of each SLA status.

Multiplying the result by 100 converts the proportions into percentages.

### Actual Output

| SLA Status | Ticket Count | Percentage |
|---|---:|---:|
| Met | 26,770 | 53.540% |
| Breached | 23,171 | 46.342% |
| Pending | 59 | 0.118% |
| Total | 50,000 | 100% |

### My Interpretation

The generated dataset contains a large number of SLA-breached tickets.

This gives me an opportunity to investigate possible reasons for delays during the upcoming analysis.

For example, I can analyze whether SLA breaches are associated with particular departments, categories, priorities or support agents.

However, these results belong to a synthetic dataset and should not be interpreted as actual organizational performance.

The percentages above represent the distribution across all 50,000 tickets, not necessarily the final SLA compliance KPI.

---

## 27. Understanding Business Rule Validation

After checking the SLA distribution, I wanted to verify whether the generated SLA statuses were logically correct.

Instead of directly trusting the values generated by the Python script, I independently recalculated the expected SLA status.

This process is known as Business Rule Validation.

It helps verify whether the data follows the rules defined by the business.

For this activity, I divided the dataset into two groups:

- Tickets containing a resolution time.
- Tickets without a resolution time.

These two groups require different validation rules.

---

## 28. Validating Resolved Ticket SLA Status

For resolved tickets, the SLA status depends on the actual resolution duration and the allowed SLA target.

### Business Rule

If:

Resolution Time <= SLA Target

Then:

SLA Status = Met

Otherwise:

SLA Status = Breached

### Python Validation Code

```python
import pandas as pd
import numpy as np

df = pd.read_csv(
    "data/raw/it_service_desk_tickets.csv"
)

resolved = df[
    df["Resolution_Time_Hours"].notna()
].copy()

resolved["Expected_SLA"] = np.where(
    resolved["Resolution_Time_Hours"]
    <= resolved["SLA_Target_Hours"],
    "Met",
    "Breached"
)

print("Resolved Tickets:", len(resolved))

print(
    "Correct SLA Records:",
    (
        resolved["SLA_Status"]
        == resolved["Expected_SLA"]
    ).sum()
)

print(
    "Incorrect SLA Records:",
    (
        resolved["SLA_Status"]
        != resolved["Expected_SLA"]
    ).sum()
)
```

### Understanding the Code Step by Step

First, I loaded the generated CSV file using Pandas.

Next, I selected records where Resolution_Time_Hours was available.

```python
df["Resolution_Time_Hours"].notna()
```

This identifies records containing a resolution duration.

I used copy() to create a separate DataFrame for validation without directly modifying the original dataset.

Then, I used NumPy's where() function to calculate the expected SLA status.

The function checks the condition for every selected record.

If the condition is True, it returns Met.

Otherwise, it returns Breached.

Finally, I compared the calculated status with the original SLA_Status column.

### Actual Output

```text
Resolved Tickets: 42333
Correct SLA Records: 42333
Incorrect SLA Records: 0
```

### Validation Result

| Metric | Result |
|---|---:|
| Total Records Validated | 42,333 |
| Correct SLA Records | 42,333 |
| Incorrect SLA Records | 0 |
| Rule Matching Accuracy | 100% |

### What I Learned

Data validation is not limited to checking missing values and duplicates.

It also involves checking whether calculated values follow the business rules.

All 42,333 records containing resolution times matched the independently calculated SLA status.

This increased my confidence in the dataset generation logic for resolved tickets.

---

## 29. Checking Unresolved Ticket SLA Status

The next activity was to inspect tickets that did not have a resolution time.

An unresolved ticket cannot be considered successfully resolved within its SLA target.

Depending on its deadline, it may be classified as Breached or Pending.

### Python Validation Code

```python
import pandas as pd

df = pd.read_csv(
    "data/raw/it_service_desk_tickets.csv"
)

unresolved = df[
    df["Resolution_Time_Hours"].isna()
]

print(
    "Total Unresolved Tickets:",
    len(unresolved)
)

print("Unresolved SLA Distribution:")

print(
    unresolved["SLA_Status"].value_counts()
)

print(
    "Incorrect Met Status:",
    (unresolved["SLA_Status"] == "Met").sum()
)
```

### Understanding the Code

```python
df["Resolution_Time_Hours"].isna()
```

Identifies records where the resolution duration is missing.

```python
unresolved["SLA_Status"].value_counts()
```

Displays the SLA status distribution for these records.

```python
(unresolved["SLA_Status"] == "Met").sum()
```

Counts unresolved tickets that are incorrectly marked as Met.

### Actual Output

```text
Total Unresolved Tickets: 7667

Unresolved SLA Distribution:
Breached    7608
Pending       59

Incorrect Met Status: 0
```

### Validation Result

| Metric | Result |
|---|---:|
| Total Unresolved Tickets | 7,667 |
| Classified as Breached | 7,608 |
| Classified as Pending | 59 |
| Incorrect Met Status | 0 |

### My Interpretation

None of the unresolved tickets were classified as Met.

This confirmed that the generated SLA statuses passed the unresolved ticket consistency check.

However, independently confirming whether each unresolved ticket is correctly classified as Breached or Pending requires comparing its SLA deadline against the dataset generation reference date.

I will perform that additional validation during the data cleaning phase.

---

## 30. Overall Dataset Reconciliation

I reconciled the major record counts to confirm that the dataset totals were consistent.

### Ticket Count Reconciliation

```text
Resolved Tickets:      42,333
Unresolved Tickets:     7,667
--------------------------------
Total Tickets:         50,000
```

### SLA Count Reconciliation

```text
SLA Met:               26,770
SLA Breached:          23,171
SLA Pending:               59
--------------------------------
Total Tickets:         50,000
```

Both calculations account for all 50,000 records.

This is an important validation practice because mismatched totals can indicate missing records, incorrect filters or calculation problems.

---

## 31. Overall Data Quality Summary

| Validation Activity | Actual Result | Status |
|---|---|---|
| Dataset Generation | 50,000 records | Passed |
| Column Verification | 16 columns | Passed |
| Unique Ticket IDs | 50,000 | Passed |
| Duplicate Rows | 0 | Passed |
| Duplicate Ticket IDs | 0 | Passed |
| Data Type Inspection | Performed | Completed |
| Missing Value Analysis | Performed | Completed |
| SLA Distribution | 50,000 records accounted for | Passed |
| Resolved SLA Validation | 42,333 matching records | Passed |
| Unresolved SLA Status Check | 0 incorrect Met statuses | Passed |
| Unresolved SLA Deadline Validation | Not yet performed | Pending |

The initial dataset validation was successful.

However, this does not mean that every aspect of the dataset has been fully validated or cleaned.

Further data quality checks will be performed in the next phase.

---

## 32. Python Functions and Concepts Learned

| Function or Concept | Purpose |
|---|---|
| import | Imports a Python module or library |
| pd.DataFrame() | Creates a structured DataFrame |
| pd.read_csv() | Reads a CSV file |
| df.to_csv() | Exports a DataFrame to CSV |
| df.shape | Returns dataset dimensions |
| df.columns | Returns column names |
| df.dtypes | Displays column data types |
| df.head() | Displays initial records |
| df.isnull() | Identifies missing values |
| df.isna() | Identifies missing values |
| df.notna() | Identifies available values |
| df.duplicated() | Identifies duplicate records |
| df.nunique() | Counts unique values |
| value_counts() | Counts occurrences of values |
| normalize=True | Calculates relative frequencies |
| df.copy() | Creates a separate DataFrame copy |
| np.where() | Applies conditional logic |
| np.array() | Creates a NumPy array |
| np.mean() | Calculates the mean |
| Faker() | Initializes a synthetic data generator |
| datetime() | Creates a date and time value |
| timedelta() | Represents a time duration |
| Path() | Represents a file or directory path |
| mkdir() | Creates directories |
| sum() | Calculates a total |
| len() | Counts items |
| print() | Displays output |

Some of these functions were used directly in today's validation activities, while others were explored through explanatory examples.

---

## 33. PowerShell Commands Used Today

| Command | Purpose |
|---|---|
| New-Item | Creates files or folders |
| Get-ChildItem | Displays files and folders |
| python -m pip list | Displays installed Python packages |
| python -m pip show | Displays package information |
| python -m pip install | Installs Python packages |
| python -c | Executes Python code directly from the terminal |
| python python/generate_dataset.py | Executes the dataset generation script |

Using the terminal helped me understand how development tasks can be performed efficiently without relying entirely on graphical interfaces.

---

## 34. Challenges Faced During Day 2

### Challenge 1: Missing Python Libraries

Initially, the required Python packages were not available.

I resolved this by installing Pandas, NumPy and Faker using pip.

I then verified the installation by importing the libraries.

### Challenge 2: Incorrect Python Interpreter

VS Code displayed import warnings because the selected interpreter was different from the environment containing the installed libraries.

I resolved this by selecting Python 3.11.

### Challenge 3: Understanding Missing Values

The dataset contained thousands of missing values in certain columns.

Instead of immediately deleting these records, I considered their business meaning.

This helped me understand that missing values can represent unresolved or incomplete business activities.

### Challenge 4: Verifying SLA Calculations

I needed to confirm that the generated SLA statuses followed the defined business rules.

I independently recalculated the expected SLA status for records with resolution times.

I also checked whether unresolved tickets were incorrectly marked as Met.

These checks helped me understand the importance of validating calculated business metrics.

---

## 35. How Today's Activities Relate to Real-World Projects

Today's activities helped me understand that Data Analysts perform more than just dashboard development.

A real-world analytics project may involve:

- Understanding business requirements.
- Communicating with stakeholders.
- Defining performance indicators.
- Identifying data sources.
- Understanding data structures.
- Performing data quality checks.
- Validating business rules.
- Documenting findings.
- Preparing data for analysis.
- Developing reports and dashboards.

Through this simulated project, I practiced several of these activities before starting the actual dashboard development.

---

## 36. Skills Developed Today

### Business Analysis Skills

- Business problem understanding.
- Business requirements documentation.
- Stakeholder identification.
- KPI definition.
- Business rule interpretation.
- Business rule validation.

### Data Analytics Skills

- Dataset understanding.
- Data profiling.
- Missing value analysis.
- Duplicate record analysis.
- Data reconciliation.
- Initial data quality assessment.
- SLA distribution analysis.

### Technical Skills

- Python programming.
- Pandas.
- NumPy.
- Faker.
- CSV file handling.
- Synthetic data generation.
- Conditional operations.
- Python package management.
- Python interpreter configuration.
- PowerShell commands.

### Professional Skills

- Technical documentation.
- Problem-solving.
- Analytical thinking.
- Troubleshooting.
- Project organization.
- Structured learning.

---

## 37. Updated Project Folder Structure

```text
IT-Service-Desk-SLA-Analytics/
│
├── data/
│   ├── raw/
│   │   └── it_service_desk_tickets.csv
│   └── processed/
│
├── documentation/
│   ├── Business_Requirements.md
│   ├── Stakeholder_Analysis.md
│   ├── KPI_Definitions.md
│   ├── Day_01_Environment_Setup.md
│   └── Day_02_Business_Requirements_and_Dataset_Generation.md
│
├── python/
│   └── generate_dataset.py
│
├── sql/
├── powerbi/
├── screenshots/
├── .gitignore
└── README.md
```

This structure represents the main project files and folders available locally.

Generated data and local environment settings may be excluded from GitHub depending on the .gitignore configuration.

---

## 38. Personal Learning Reflection

Day 2 was an important learning experience for me because I started connecting technical concepts with actual business requirements.

Previously, I understood data analysis mainly as working with datasets, writing queries and creating visualizations.

Through today's activities, I understood that a successful analytics project starts much earlier.

It begins with understanding why the project is required, who will use it and what decisions the final solution should support.

Preparing the Business Requirements Document helped me understand the importance of defining clear project objectives.

Stakeholder analysis helped me understand that different people may have different expectations from the same dashboard.

Defining KPIs helped me understand how business questions can be converted into measurable values.

I also gained practical experience in using Python libraries to generate a large dataset.

Instead of manually creating thousands of records, I was able to generate 50,000 synthetic service desk tickets using Python.

While working with the dataset, I faced a Python interpreter-related issue. Resolving it helped me understand how Python environments and package installations work together.

Another important learning was understanding missing values.

I realized that missing values should not always be treated as errors. Sometimes, they represent genuine business situations that need to be preserved for accurate analysis.

The SLA validation activity helped me understand why Data Analysts should not blindly trust calculated values.

By independently recalculating the expected SLA status, I was able to verify the business logic for 42,333 records.

I also checked the status consistency of the remaining 7,667 unresolved tickets.

Overall, Day 2 helped me develop a better understanding of how Business Analysis, Python Programming and Data Analytics work together in an end-to-end project.

I am now better prepared to move toward data cleaning, transformation, SQL analysis and Power BI dashboard development.

---

## 39. Day 2 Achievements

- Created three business documentation files.
- Understood the simulated IT service desk business scenario.
- Identified representative stakeholders.
- Defined important business KPIs.
- Installed and verified three external Python libraries.
- Resolved Python interpreter-related warnings.
- Created a Python dataset generation script.
- Generated 50,000 synthetic ticket records.
- Created a dataset containing 16 columns.
- Verified 50,000 unique ticket IDs.
- Confirmed zero duplicate rows.
- Confirmed zero duplicate ticket IDs.
- Inspected column data types.
- Performed missing value analysis.
- Analyzed SLA status distribution.
- Validated SLA logic for 42,333 records.
- Checked SLA status consistency for 7,667 unresolved tickets.
- Prepared detailed daily learning documentation.

---

## 40. Plan for Day 3

The next phase of the project will focus on Data Cleaning and Data Preprocessing.

I will work on:

- Detailed data quality assessment.
- Converting string dates into datetime formats.
- Checking missing value consistency.
- Validating ticket lifecycle timestamps.
- Checking numerical value ranges.
- Validating unresolved ticket SLA deadlines.
- Checking categorical values.
- Performing necessary data transformations.
- Creating a cleaned dataset.
- Saving the processed dataset separately.
- Preparing the data for SQL and Power BI analysis.

I will begin Day 3 only after completing and verifying the remaining Day 2 activities.

---

## 41. Day 2 Completion Status

| Activity | Status |
|---|---|
| Business Understanding | Completed |
| Business Requirements Document | Completed |
| Stakeholder Analysis | Completed |
| KPI Definitions | Completed |
| Python Library Installation | Completed |
| Python Environment Troubleshooting | Completed |
| Synthetic Dataset Generation | Completed |
| Dataset Structure Verification | Completed |
| Initial Data Profiling | Completed |
| Missing Value Analysis | Completed |
| Duplicate Record Analysis | Completed |
| SLA Distribution Analysis | Completed |
| Resolved SLA Validation | Completed |
| Unresolved SLA Status Check | Completed |
| Daily Diary Documentation | Prepared |
| GitHub Commit and Push | Pending |

**Day 1 Status:** Completed

**Day 2 Status:** Awaiting final documentation and GitHub verification

**Overall Project Status:** In Progress

**Next Day:** Data Cleaning and Data Preprocessing

---
