
# Key Performance Indicator (KPI) Definitions

## 1. Project Information

- **Project Name:** IT Service Desk & SLA Analytics
- **Prepared By:** Chaitrali Suresh Pande
- **Date:** 01 January 2027
- **Project Type:** End-to-End Data Analytics

## 2. Purpose of KPI Documentation

The purpose of this document is to define the key performance
indicators required to measure IT Service Desk performance.

These KPIs will help us understand ticket volume, SLA compliance,
support team efficiency, customer satisfaction, and operational
performance.

## 3. KPI Definitions

### KPI 01: Total Tickets

- **Definition:** Total number of unique support tickets received.
- **Formula:** Count of distinct Ticket IDs.
- **Required Column:** Ticket_ID
- **Example:** If 1,000 tickets are received, Total Tickets = 1,000.
- **Business Use:** Understand the overall workload.

### KPI 02: Open Tickets

- **Definition:** Number of tickets currently having Open status.
- **Formula:** Count of tickets where Status = Open.
- **Required Columns:** Ticket_ID, Status
- **Business Use:** Monitor active support requests.

### KPI 03: Closed Tickets

- **Definition:** Number of tickets successfully closed.
- **Formula:** Count of tickets where Status = Closed.
- **Required Columns:** Ticket_ID, Status
- **Business Use:** Track completed support requests.

### KPI 04: Pending Tickets

- **Definition:** Number of tickets waiting for further action.
- **Formula:** Count of tickets where Status = Pending.
- **Required Columns:** Ticket_ID, Status
- **Business Use:** Identify delays and pending activities.

### KPI 05: SLA Compliance Percentage

- **Definition:** Percentage of evaluated tickets meeting SLA targets.
- **Formula:** (SLA Met Tickets / SLA Evaluated Tickets) * 100
- **Required Columns:** Ticket_ID, SLA_Status
- **Example:** (900 / 1000) * 100 = 90%
- **Business Use:** Measure adherence to service agreements.

### KPI 06: SLA Breach Percentage

- **Definition:** Percentage of evaluated tickets exceeding SLA targets.
- **Formula:** (SLA Breached Tickets / SLA Evaluated Tickets) * 100
- **Required Columns:** Ticket_ID, SLA_Status
- **Example:** (100 / 1000) * 100 = 10%
- **Business Use:** Identify service delivery failures.

### KPI 07: Average Resolution Time

- **Definition:** Average time required to resolve a ticket.
- **Formula:** Total Resolution Hours / Resolved Ticket Count
- **Required Columns:** Created_Date, Resolved_Date
- **Example:** 100 resolution hours / 20 tickets = 5 hours.
- **Business Use:** Measure support team efficiency.

### KPI 08: Average Response Time

- **Definition:** Average time between ticket creation and first response.
- **Formula:** Total First Response Hours / Responded Ticket Count
- **Required Columns:** Created_Date, First_Response_Date
- **Business Use:** Measure how quickly customers receive support.

### KPI 09: Ticket Resolution Rate

- **Definition:** Percentage of received tickets that have been resolved.
- **Formula:** (Resolved Tickets / Total Received Tickets) * 100
- **Example:** (800 / 1000) * 100 = 80%
- **Required Columns:** Ticket_ID, Status
- **Business Use:** Measure ticket completion performance.

### KPI 10: Ticket Backlog

- **Definition:** Number of unresolved tickets at a specific time.
- **Formula:** Count of tickets not yet resolved at the reporting cutoff.
- **Required Columns:** Ticket_ID, Created_Date, Resolved_Date
- **Business Use:** Identify accumulated support workload.

### KPI 11: Agent Performance

- **Definition:** Performance of individual support agents.
- **Measurements:**
  - Tickets assigned.
  - Tickets resolved.
  - Average resolution time.
  - SLA compliance percentage.
- **Required Columns:** Agent_ID, Ticket_ID, Status,
  Resolution_Time, SLA_Status
- **Business Use:** Evaluate team efficiency and workload distribution.

### KPI 12: First Contact Resolution Percentage (FCR)

- **Definition:** Percentage of eligible tickets resolved during
  the first customer interaction.
- **Formula:** (First Contact Resolved Tickets / Eligible Tickets) * 100
- **Required Columns:** Ticket_ID, First_Contact_Resolution
- **Business Use:** Measure support effectiveness.

### KPI 13: Reopened Tickets

- **Definition:** Number of unique tickets reopened after resolution.
- **Formula:** Count of distinct tickets where Reopen_Count > 0.
- **Required Columns:** Ticket_ID, Reopen_Count
- **Business Use:** Identify potential resolution quality issues.

### KPI 14: Customer Satisfaction Score (CSAT)

- **Definition:** Percentage of customers satisfied with the support.
- **Formula:** (Positive Survey Responses / Valid Survey Responses) * 100
- **Required Columns:** Ticket_ID, Satisfaction_Rating
- **Example:** (85 / 100) * 100 = 85%
- **Business Use:** Measure customer satisfaction.

## 4. KPI Reporting Requirements

The dashboard should support analysis based on:

- Ticket creation date.
- Ticket priority.
- Ticket category.
- Ticket status.
- Support agent.
- Support team.
- SLA status.
- Department.
- Monthly and yearly trends.

## 5. Proposed Power BI Visualizations

| KPI | Recommended Visualization |
|---|---|
| Total Tickets | KPI Card |
| Open Tickets | KPI Card |
| Closed Tickets | KPI Card |
| Pending Tickets | KPI Card |
| SLA Compliance | Gauge Chart |
| SLA Breaches | Bar Chart |
| Average Resolution Time | KPI Card |
| Average Response Time | KPI Card |
| Monthly Ticket Trends | Line Chart |
| Agent Performance | Matrix |
| Ticket Categories | Bar Chart |
| Priority Distribution | Donut Chart |
| Customer Satisfaction | KPI Card |
| Ticket Backlog | Line Chart |

## 6. Data Validation Rules

- Ticket IDs should be unique at the ticket level.
- Mandatory columns should be checked for missing values.
- Resolution dates should not precede creation dates.
- Response dates should not precede creation dates.
- Ticket statuses should follow consistent naming conventions.
- SLA calculations should exclude non-eligible tickets.
- Missing satisfaction ratings should not be treated as zero.
- Division by zero should be handled safely.
- KPI calculations should be validated before dashboard development.

## 7. Technologies Planned for KPI Calculation

### Python

Used for data cleaning, preprocessing, validation,
and calculating derived columns.

### SQL Server

Used for storing structured data, querying records,
performing aggregations, and validating KPI calculations.

### Power BI

Used for creating interactive dashboards and visualizations.

### DAX (Data Analysis Expressions)

Used for creating dynamic measures and calculating KPIs
inside Power BI.

## 8. Personal Learning

Today, I learned how business requirements can be converted
into measurable performance indicators.

I understood that creating a dashboard is not simply about
displaying charts. Every KPI should have a clear business
purpose, a calculation formula, and reliable source data.

This activity helped me understand how data analysts connect
technical calculations with real-world business requirements.

## 9. Assumptions and Limitations

- KPI definitions are proposed for a simulated portfolio project.
- Column names are expected names and may change after dataset collection.
- SLA targets and business hours are not finalized.
- Response and resolution SLA may require separate calculations.
- Resolution rate uses tickets from the same received-ticket cohort.
- Historical backlog may require ticket status history.
- CSAT rating thresholds will depend on the survey scale.
- KPIs without sufficient source data will not be reported.
- Final SQL queries and DAX measures will be developed after
  dataset collection and validation.

---

**Document Status:** Initial Draft

**Next Activity:** Dataset Collection
