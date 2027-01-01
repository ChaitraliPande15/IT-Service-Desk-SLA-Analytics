
# IT Service Desk & SLA Analytics
# Day 02 - Synthetic Dataset Generation

import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
from pathlib import Path

# --------------------------------------------------
# 1. Initialize configuration
# --------------------------------------------------

fake = Faker("en_IN")

Faker.seed(42)
np.random.seed(42)

TOTAL_TICKETS = 50000

START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2026, 12, 31, 23, 59, 59)

# --------------------------------------------------
# 2. Define business data
# --------------------------------------------------

departments = [
    "IT",
    "Human Resources",
    "Finance",
    "Operations",
    "Sales",
    "Marketing",
    "Customer Support",
    "Administration"
]

categories = [
    "Hardware",
    "Software",
    "Network",
    "Access Management",
    "Email",
    "Application Support",
    "Security",
    "Database"
]

priorities = ["P1", "P2", "P3", "P4"]

priority_probabilities = [0.05, 0.15, 0.50, 0.30]

statuses = [
    "Resolved",
    "Closed",
    "Open",
    "In Progress",
    "Pending"
]

status_probabilities = [
    0.45, 0.40, 0.05, 0.07, 0.03
]

# Resolution SLA targets in hours

sla_targets = {
    "P1": 4,
    "P2": 8,
    "P3": 24,
    "P4": 48
}

# Generate reusable fictional employees and agents

employees = [fake.name() for _ in range(2000)]

agents = [fake.name() for _ in range(50)]

tickets = []

# --------------------------------------------------
# 3. Generate ticket records
# --------------------------------------------------

for i in range(1, TOTAL_TICKETS + 1):

    ticket_id = f"INC{i:06d}"

    created_date = fake.date_time_between(
        start_date=START_DATE,
        end_date=END_DATE
    )

    employee = np.random.choice(employees)

    department = np.random.choice(departments)

    category = np.random.choice(categories)

    priority = np.random.choice(
        priorities,
        p=priority_probabilities
    )

    status = np.random.choice(
        statuses,
        p=status_probabilities
    )

    agent = np.random.choice(agents)

    sla_target = sla_targets[priority]

    # Generate first response time

    response_minutes = int(
        np.random.randint(5, 121)
    )

    first_response_date = (
        created_date
        + timedelta(minutes=response_minutes)
    )

    if first_response_date > END_DATE:
        first_response_date = None
        response_minutes = None

    # Generate resolution information

    resolved_date = None
    resolution_hours = None
    csat_score = None
    reopened = "No"

    if status in ["Resolved", "Closed"]:

        resolution_hours = round(
            float(
                np.random.uniform(
                    sla_target * 0.15,
                    sla_target * 1.5
                )
            ),
            2
        )

        if response_minutes is not None:

            resolution_hours = max(
                resolution_hours,
                round(response_minutes / 60, 2) + 0.01
            )

            resolved_date = (
                created_date
                + timedelta(hours=resolution_hours)
            )

        # Prevent future resolution dates

        if (
            resolved_date is None
            or resolved_date > END_DATE
        ):

            status = "In Progress"
            resolved_date = None
            resolution_hours = None

        else:

            reopened = np.random.choice(
                ["Yes", "No"],
                p=[0.08, 0.92]
            )

            if resolution_hours <= sla_target:

                csat_score = int(
                    np.random.choice(
                        [1, 2, 3, 4, 5],
                        p=[0.02, 0.03, 0.10, 0.35, 0.50]
                    )
                )

            else:

                csat_score = int(
                    np.random.choice(
                        [1, 2, 3, 4, 5],
                        p=[0.20, 0.30, 0.30, 0.15, 0.05]
                    )
                )

    # Calculate SLA status

    if resolution_hours is not None:

        sla_status = (
            "Met"
            if resolution_hours <= sla_target
            else "Breached"
        )

    else:

        elapsed_hours = (
            END_DATE - created_date
        ).total_seconds() / 3600

        sla_status = (
            "Breached"
            if elapsed_hours > sla_target
            else "Pending"
        )

    # Store each ticket

    tickets.append({
        "Ticket_ID": ticket_id,
        "Created_Date": created_date,
        "Employee_Name": employee,
        "Department": department,
        "Category": category,
        "Priority": priority,
        "Status": status,
        "Assigned_Agent": agent,
        "First_Response_Date": first_response_date,
        "Resolved_Date": resolved_date,
        "Response_Time_Minutes": response_minutes,
        "Resolution_Time_Hours": resolution_hours,
        "SLA_Target_Hours": sla_target,
        "SLA_Status": sla_status,
        "Reopened": reopened,
        "CSAT_Score": csat_score
    })

# --------------------------------------------------
# 4. Convert records into a DataFrame
# --------------------------------------------------

df = pd.DataFrame(tickets)

# --------------------------------------------------
# 5. Export dataset to CSV
# --------------------------------------------------

project_root = Path(__file__).resolve().parent.parent

output_folder = project_root / "data" / "raw"

output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "it_service_desk_tickets.csv"

df.to_csv(output_file, index=False)

# --------------------------------------------------
# 6. Display dataset information
# --------------------------------------------------

print("\nDataset generated successfully!")
print("-" * 50)

print(f"Total Records: {len(df)}")
print(f"Total Columns: {len(df.columns)}")
print(f"File Location: {output_file}")

print("\nFirst 5 Records:")
print(df.head())

print("\nTicket Priority Distribution:")
print(df["Priority"].value_counts())

print("\nTicket Status Distribution:")
print(df["Status"].value_counts())

print("\nSLA Status Distribution:")
print(df["SLA_Status"].value_counts())

print("\nDataset Generation Completed!")

# IT Service Desk & SLA Analytics
# Day 02 - Synthetic Dataset Generation

import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
from pathlib import Path

# --------------------------------------------------
# 1. Initialize configuration
# --------------------------------------------------

fake = Faker("en_IN")

Faker.seed(42)
np.random.seed(42)

TOTAL_TICKETS = 50000

START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2026, 12, 31, 23, 59, 59)

# --------------------------------------------------
# 2. Define business data
# --------------------------------------------------

departments = [
    "IT",
    "Human Resources",
    "Finance",
    "Operations",
    "Sales",
    "Marketing",
    "Customer Support",
    "Administration"
]

categories = [
    "Hardware",
    "Software",
    "Network",
    "Access Management",
    "Email",
    "Application Support",
    "Security",
    "Database"
]

priorities = ["P1", "P2", "P3", "P4"]

priority_probabilities = [0.05, 0.15, 0.50, 0.30]

statuses = [
    "Resolved",
    "Closed",
    "Open",
    "In Progress",
    "Pending"
]

status_probabilities = [
    0.45, 0.40, 0.05, 0.07, 0.03
]

# Resolution SLA targets in hours

sla_targets = {
    "P1": 4,
    "P2": 8,
    "P3": 24,
    "P4": 48
}

# Generate reusable fictional employees and agents

employees = [fake.name() for _ in range(2000)]

agents = [fake.name() for _ in range(50)]

tickets = []

# --------------------------------------------------
# 3. Generate ticket records
# --------------------------------------------------

for i in range(1, TOTAL_TICKETS + 1):

    ticket_id = f"INC{i:06d}"

    created_date = fake.date_time_between(
        start_date=START_DATE,
        end_date=END_DATE
    )

    employee = np.random.choice(employees)

    department = np.random.choice(departments)

    category = np.random.choice(categories)

    priority = np.random.choice(
        priorities,
        p=priority_probabilities
    )

    status = np.random.choice(
        statuses,
        p=status_probabilities
    )

    agent = np.random.choice(agents)

    sla_target = sla_targets[priority]

    # Generate first response time

    response_minutes = int(
        np.random.randint(5, 121)
    )

    first_response_date = (
        created_date
        + timedelta(minutes=response_minutes)
    )

    if first_response_date > END_DATE:
        first_response_date = None
        response_minutes = None

    # Generate resolution information

    resolved_date = None
    resolution_hours = None
    csat_score = None
    reopened = "No"

    if status in ["Resolved", "Closed"]:

        resolution_hours = round(
            float(
                np.random.uniform(
                    sla_target * 0.15,
                    sla_target * 1.5
                )
            ),
            2
        )

        if response_minutes is not None:

            resolution_hours = max(
                resolution_hours,
                round(response_minutes / 60, 2) + 0.01
            )

            resolved_date = (
                created_date
                + timedelta(hours=resolution_hours)
            )

        # Prevent future resolution dates

        if (
            resolved_date is None
            or resolved_date > END_DATE
        ):

            status = "In Progress"
            resolved_date = None
            resolution_hours = None

        else:

            reopened = np.random.choice(
                ["Yes", "No"],
                p=[0.08, 0.92]
            )

            if resolution_hours <= sla_target:

                csat_score = int(
                    np.random.choice(
                        [1, 2, 3, 4, 5],
                        p=[0.02, 0.03, 0.10, 0.35, 0.50]
                    )
                )

            else:

                csat_score = int(
                    np.random.choice(
                        [1, 2, 3, 4, 5],
                        p=[0.20, 0.30, 0.30, 0.15, 0.05]
                    )
                )

    # Calculate SLA status

    if resolution_hours is not None:

        sla_status = (
            "Met"
            if resolution_hours <= sla_target
            else "Breached"
        )

    else:

        elapsed_hours = (
            END_DATE - created_date
        ).total_seconds() / 3600

        sla_status = (
            "Breached"
            if elapsed_hours > sla_target
            else "Pending"
        )

    # Store each ticket

    tickets.append({
        "Ticket_ID": ticket_id,
        "Created_Date": created_date,
        "Employee_Name": employee,
        "Department": department,
        "Category": category,
        "Priority": priority,
        "Status": status,
        "Assigned_Agent": agent,
        "First_Response_Date": first_response_date,
        "Resolved_Date": resolved_date,
        "Response_Time_Minutes": response_minutes,
        "Resolution_Time_Hours": resolution_hours,
        "SLA_Target_Hours": sla_target,
        "SLA_Status": sla_status,
        "Reopened": reopened,
        "CSAT_Score": csat_score
    })

# --------------------------------------------------
# 4. Convert records into a DataFrame
# --------------------------------------------------

df = pd.DataFrame(tickets)

# --------------------------------------------------
# 5. Export dataset to CSV
# --------------------------------------------------

project_root = Path(__file__).resolve().parent.parent

output_folder = project_root / "data" / "raw"

output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "it_service_desk_tickets.csv"

df.to_csv(output_file, index=False)

# --------------------------------------------------
# 6. Display dataset information
# --------------------------------------------------

print("\nDataset generated successfully!")
print("-" * 50)

print(f"Total Records: {len(df)}")
print(f"Total Columns: {len(df.columns)}")
print(f"File Location: {output_file}")

print("\nFirst 5 Records:")
print(df.head())

print("\nTicket Priority Distribution:")
print(df["Priority"].value_counts())

print("\nTicket Status Distribution:")
print(df["Status"].value_counts())

print("\nSLA Status Distribution:")
print(df["SLA_Status"].value_counts())

print("\nDataset Generation Completed!")
