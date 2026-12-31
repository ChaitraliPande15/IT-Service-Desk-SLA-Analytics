
# Day 01 – Environment Setup and Project Initialization

**Date:** 31 December 2026  
**Project:** IT Service Desk & SLA Analytics  
**Status:** Completed

---

## 1. Objective of the Day

Today, I started my end-to-end data analytics project
focused on IT Service Desk performance, incident
management, SLA compliance and operational efficiency.

My main objective was to set up the required technical
environment, establish connectivity between different
tools, organize the project structure and configure
GitHub for version control and documentation.

## 2. Software and Tools Setup

### Python 3.13

I installed Python to perform data cleaning, data
transformation, exploratory data analysis and automation.

Python will help me process raw datasets before loading
the cleaned data into SQL Server.

Command to verify Python:

```bash
py -3.13 --version
```

### SQL Server

I set up SQL Server to store, manage and analyze the
structured IT service desk data.

It will be used for:

- Creating databases and tables.
- Storing cleaned ticket data.
- Performing SQL-based business analysis.
- Calculating operational metrics.
- Providing data to Power BI.

### SQL Server Management Studio (SSMS)

SSMS provides a graphical interface for working with
SQL Server.

I will use it to write SQL queries, manage databases,
create tables and validate the data.

Server configuration:

- Server Name: localhost
- Authentication: Windows Authentication
- Test Database: master

### Power BI Desktop

I installed Power BI Desktop to create interactive
dashboards and business reports.

It will help me visualize ticket trends, SLA compliance,
resolution time, team performance and other important
business metrics.

### Visual Studio Code

I configured VS Code as the main development environment
for this project.

I will use it to manage Python scripts, SQL files,
documentation and Git operations.

### Git

Git was installed for version control.

It will help me track changes, maintain different versions
of project files and manage the development process.

Verification command:

```bash
git --version
```

### GitHub

I created a public GitHub repository to maintain the
project code, documentation and development progress.

Repository:

https://github.com/ChaitraliPande15/IT-Service-Desk-SLA-Analytics

This repository will also serve as my professional
data analytics portfolio.

---

## 3. Python Libraries Installation

I installed the required Python libraries for data
processing, analysis, visualization and database
connectivity.

Installation command:

```bash
py -3.13 -m pip install pandas numpy matplotlib seaborn openpyxl sqlalchemy pyodbc ipykernel
```

### Libraries and Their Purpose

| Library | Purpose | Project Usage |
|---------|---------|---------------|
| pandas | Data manipulation and analysis | Cleaning ticket data, handling missing values and filtering records |
| numpy | Numerical calculations | Performing mathematical and statistical operations |
| matplotlib | Data visualization | Creating charts during exploratory data analysis |
| seaborn | Statistical visualization | Understanding data distributions, patterns and relationships |
| openpyxl | Excel file processing | Reading and writing Excel datasets |
| sqlalchemy | Database interaction | Managing database connections and loading data into SQL Server |
| pyodbc | ODBC database connectivity | Connecting Python directly to SQL Server |
| ipykernel | Jupyter notebook execution | Running Python notebooks inside VS Code |

### Library Verification

After installation, I verified that all the required
libraries could be imported successfully.

```bash
py -3.13 -c "import pandas, numpy, matplotlib, seaborn, openpyxl, sqlalchemy, pyodbc, ipykernel; print('All libraries installed successfully')"
```

Output:

```text
All libraries installed successfully
```

This confirmed that the Python libraries were installed
correctly and were ready to use.

---

## 4. ODBC Driver Verification

To connect Python with SQL Server, an ODBC driver
is required.

I checked the available ODBC drivers using:

```bash
py -3.13 -c "import pyodbc; print(pyodbc.drivers())"
```

Available drivers:

- SQL Server
- ODBC Driver 17 for SQL Server
- ODBC Driver 18 for SQL Server

I selected ODBC Driver 18 for SQL Server for the
database connectivity test.

---

## 5. Python to SQL Server Connectivity

I tested whether Python could successfully communicate
with my local SQL Server instance.

Python connectivity code:

```python
import pyodbc

connection = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=master;"
    "Trusted_Connection=yes;"
    "Encrypt=yes;"
    "TrustServerCertificate=yes;",
    timeout=10
)

print("SQL Server connected successfully")

connection.close()
```

Output:

```text
SQL Server connected successfully
```

### Understanding the Connection Parameters

| Parameter | Purpose |
|-----------|---------|
| DRIVER | Specifies the ODBC driver |
| SERVER | Specifies the SQL Server instance |
| DATABASE | Specifies the target database |
| Trusted_Connection | Uses Windows Authentication |
| Encrypt | Enables connection encryption |
| TrustServerCertificate | Allows the local server certificate without certificate validation |
| timeout | Sets the connection timeout |

The connection was successful, which means I can use
Python to communicate with SQL Server.

The master database was used only for connectivity
testing. A separate database will be created for the
actual project.

TrustServerCertificate is enabled for local development.
A properly validated server certificate should be used
in production environments.

---

## 6. Power BI to SQL Server Connectivity

I also tested the connection between Power BI Desktop
and SQL Server.

Steps followed:

1. Opened Power BI Desktop.
2. Selected SQL Server as the data source.
3. Entered localhost as the server name.
4. Entered master as the test database.
5. Selected Windows Authentication.
6. Connected using my current Windows credentials.
7. Verified that the Navigator displayed database tables.

The connection was successful.

I did not import any system tables because this step
was performed only to verify connectivity.

---

## 7. Project Folder Structure

I created a structured project directory to keep
all project files organized.

Commands executed in Command Prompt:

```cmd
cd /d "%USERPROFILE%"

mkdir IT-Service-Desk-SLA-Analytics

cd IT-Service-Desk-SLA-Analytics

mkdir data python sql powerbi documentation screenshots

mkdir data\raw data\processed

code .
```

Project structure:

```text
IT-Service-Desk-SLA-Analytics/
|
|-- data/
|   |-- raw/
|   |-- processed/
|
|-- python/
|-- sql/
|-- powerbi/
|-- documentation/
|-- screenshots/
|-- README.md
|-- .gitignore
```

### Purpose of Each Folder

| Folder | Purpose |
|--------|---------|
| data/raw | Stores original datasets |
| data/processed | Stores cleaned and transformed datasets |
| python | Stores Python scripts and notebooks |
| sql | Stores database scripts and SQL queries |
| powerbi | Stores Power BI report files |
| documentation | Stores project documentation and daily reports |
| screenshots | Stores project output and dashboard screenshots |

This structure will help me maintain the project
in an organized and professional manner.

---

## 8. Git and GitHub Configuration

I initialized a local Git repository and connected
it to my GitHub repository.

Commands executed:

```bash
git init
```

Purpose: Initializes Git version control inside
the project directory.

```bash
git remote add origin https://github.com/ChaitraliPande15/IT-Service-Desk-SLA-Analytics.git
```

Purpose: Connects the local repository to GitHub.

```bash
git remote -v
```

Purpose: Verifies the configured remote repository.

### README.md

I created a README.md file containing the project
overview, business objectives and technology stack.

This file introduces the project to anyone visiting
the GitHub repository.

### .gitignore

I created a .gitignore file to prevent unnecessary,
temporary and sensitive files from being uploaded
to GitHub.

Examples of ignored files:

```text
__pycache__/
.venv/
.env
*.bak
*.mdf
*.ldf
data/raw/*
```

### First Git Commit and Push

I added the initial project documentation to Git
and created my first commit.

```bash
git status

git add .gitignore README.md

git commit -m "Initial project setup and documentation"

git push -u origin main
```

I completed GitHub authentication using Git Credential
Manager and successfully pushed the initial files.

After refreshing GitHub, I verified that README.md
and .gitignore were available in the repository.

---

## 9. Challenges Faced and Solutions

### Python PATH Warning

During library installation, Python displayed warnings
about some script directories not being included in PATH.

I verified the installation using the Python launcher
and confirmed that all required libraries worked.

### Command Prompt Error

I accidentally entered the ODBC driver output as a
command in Command Prompt.

I understood that the displayed driver list was an
output, not a command that needed to be executed.

### VS Code Restricted Mode

VS Code initially opened the project in Restricted Mode.

Since I created the project folder myself, I marked
the workspace as trusted to enable development features.

### GitHub Authentication

During the first Git push, Git requested browser-based
authentication.

I completed the authorization through Git Credential
Manager and verified that the files were successfully
uploaded to GitHub.

### Empty Folders on GitHub

I noticed that the project folders were not visible
on GitHub.

I learned that Git does not track empty directories.
These folders will appear when files are added,
committed and pushed.

---

## 10. Planned Project Workflow

The technical workflow for this project will be:

Raw Dataset
    |
    v
Python - Data Cleaning and Transformation
    |
    v
SQL Server - Data Storage and Business Analysis
    |
    v
Power BI - Data Modelling and DAX
    |
    v
Interactive Dashboards and Business Insights

GitHub will be used throughout the project for version
control, documentation and portfolio presentation.

---

## 11. Key Learning Outcomes

Today, I learned:

- How to set up a data analytics development environment.
- How to install and verify Python libraries.
- How to connect Python with SQL Server using pyodbc.
- How to connect Power BI with SQL Server.
- How to organize an end-to-end analytics project.
- How to initialize and configure a Git repository.
- How to create README.md and .gitignore files.
- How to commit and push project files to GitHub.
- How to troubleshoot basic installation and
  authentication issues.

---

## 12. Day 1 Completion Status

- [x] Python installation
- [x] Python libraries installation and verification
- [x] SQL Server and SSMS setup
- [x] ODBC driver verification
- [x] Python to SQL Server connectivity
- [x] Power BI installation
- [x] Power BI to SQL Server connectivity
- [x] VS Code workspace setup
- [x] Project folder structure
- [x] Git installation and configuration
- [x] GitHub repository creation
- [x] README.md creation
- [x] .gitignore creation
- [x] First Git commit and push

**Day 1 Technical Setup: 100% Completed**

## 13. Personal Reflection

Today was the foundation of my data analytics project.
Instead of directly starting with dashboard development,
I focused on understanding how different tools work
together in an end-to-end analytics workflow.

I successfully established connectivity between Python,
SQL Server and Power BI and created a GitHub repository
to maintain my project progress.

This helped me understand the importance of environment
setup, project organization, version control and
documentation in real-world analytics projects.

I am now ready to move towards understanding business
requirements and collecting the dataset.

---

**Next Day:** Business Requirements and Dataset Collection

**Project Status:** In Progress
