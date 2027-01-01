# Business Requirements Document (BRD)

## 1. Project Information

- **Project Name:** IT Service Desk & SLA Analytics
- **Prepared By:** Chaitrali Suresh Pande
- **Date:** 01 January 2027
- **Project Type:** End-to-End Data Analytics
- **Version:** 1.0
- **Status:** Draft

## 2. Business Background

IT service desks play an important role in helping employees
and customers resolve technical issues.

Organizations receive a large number of support tickets
related to applications, networks, hardware, software,
account access, and other technical problems.

Managing and analyzing these tickets manually can be
time-consuming and may make it difficult to identify
service delays and operational problems.

This project aims to develop a centralized analytics
solution to monitor and improve IT service desk performance.

## 3. Business Problem

The organization needs better visibility into:

- Total support tickets received.
- Open, pending, and resolved tickets.
- SLA compliance and SLA breaches.
- Ticket response and resolution times.
- Recurring technical issues.
- Support team performance.
- Ticket volume and priority trends.

Without a centralized reporting solution, management may
find it difficult to identify problems and make timely,
data-driven decisions.

## 4. Project Objectives

The main objectives of this project are:

- Understand IT service desk operations.
- Analyze incident and support ticket data.
- Monitor SLA compliance.
- Identify delayed ticket resolutions.
- Identify recurring incidents.
- Evaluate support team performance.
- Develop an interactive Power BI dashboard.
- Provide meaningful business insights.
- Support operational improvements.

## 5. Business Requirements

| ID | Requirement | Business Purpose |
|---|---|---|
| BR01 | Monitor total tickets | Understand overall workload |
| BR02 | Track open and resolved tickets | Monitor pending work |
| BR03 | Monitor SLA compliance | Measure service quality |
| BR04 | Analyze SLA breaches | Identify service delays |
| BR05 | Analyze resolution time | Measure operational efficiency |
| BR06 | Analyze response time | Measure support responsiveness |
| BR07 | Identify recurring incidents | Reduce repeated problems |
| BR08 | Analyze support team performance | Identify improvement areas |
| BR09 | Analyze ticket priorities | Understand incident severity |
| BR10 | Analyze monthly ticket trends | Support future planning |

## 6. Project Scope

### In Scope

- Dataset collection and understanding.
- Data cleaning using Python.
- Data transformation and validation.
- Data storage in SQL Server.
- SQL-based business analysis.
- Power BI data modeling.
- DAX calculations.
- Interactive dashboard development.
- Business insights and recommendations.
- Project documentation using GitHub.

### Out of Scope

- Live ticket creation and management.
- Direct integration with production ticketing systems.
- Automatic incident resolution.
- Real-time production monitoring.
- Machine learning-based ticket prediction.

## 7. Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Data cleaning and transformation |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| SQL Server | Data storage and management |
| SSMS | SQL query development and execution |
| Power BI | Data visualization and reporting |
| DAX | Business calculations and KPIs |
| VS Code | Code development and documentation |
| Git | Version control |
| GitHub | Project hosting and documentation |

## 8. Expected Business Outcomes

The proposed analytics solution will help stakeholders:

- Understand overall service desk performance.
- Identify frequently occurring technical problems.
- Monitor service quality through SLA metrics.
- Understand ticket workload distribution.
- Identify potential operational bottlenecks.
- Make informed decisions based on data.

## 9. Expected Project Deliverables

- Raw dataset.
- Cleaned and transformed dataset.
- Data dictionary.
- Python scripts.
- SQL database and analytical queries.
- Power BI dashboard.
- Business insights and recommendations.
- Daily learning reports.
- Complete GitHub project repository.

## 10. Assumptions and Constraints

- The project is developed for learning and portfolio purposes.
- Business requirements represent a proposed organization scenario.
- Dataset availability will determine the final analysis scope.
- SLA targets must be validated or explicitly defined.
- Missing or inconsistent data may affect some calculations.
- Sensitive customer and employee information must not be published.

## 11. Success Criteria

The project will be considered successful when:

- The dataset is cleaned and validated.
- Data is successfully loaded into SQL Server.
- Business requirements are mapped to available data.
- KPI calculations are tested and validated.
- An interactive Power BI dashboard is developed.
- Meaningful business insights are documented.
- Project files and documentation are maintained on GitHub.

---

**Document Status:** Initial Draft

**Next Activity:** Stakeholder Identification and KPI Definition
