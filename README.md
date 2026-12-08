
# IT360 – Enterprise IT Service Intelligence & Automation Platform

![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Python](https://img.shields.io/badge/Python-Programming-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-purple)

## Project Overview

IT360 is an ongoing enterprise IT management and automation
project designed to simulate IT service operations across a
multi-facility manufacturing organization.

The project integrates enterprise data generation, IT asset
management, automated ticket prioritization, technician
assignment, workload management, and service-level agreement
(SLA) monitoring.

The objective is to demonstrate how information systems,
business rules, data analytics, and automation can improve
IT service delivery and support operational decision-making.

## Project Objectives

- Simulate a realistic enterprise IT environment.
- Automate IT support ticket prioritization.
- Match support tickets with qualified technicians.
- Manage technician workload and resource availability.
- Identify staffing shortages and operational bottlenecks.
- Monitor service-level agreement deadlines.
- Develop actionable IT operational insights.
- Build a foundation for enterprise database integration
  and interactive reporting.

## Enterprise Simulation

The simulated organization currently includes:

| Dataset | Records |
|---|---:|
| Facilities | 5 |
| Departments | 8 |
| Employees | 1,000 |
| IT Technicians | 20 |
| IT Assets | 865 |
| IT Issue Types | 30 |
| Support Tickets | 100 (initial testing) |

The enterprise environment includes corporate offices,
manufacturing plants, and distribution centers.

## Current Features

### Enterprise Data Generation

- Reproducible synthetic data generation using Python and Faker.
- Relational datasets with unique identifiers.
- Employee, department, and facility relationships.
- Business rule and data integrity validation.

### IT Asset Management

- Individual employee equipment allocation.
- Shared departmental equipment allocation.
- Facility-level infrastructure allocation.
- Spare inventory generation.
- Equipment manufacturers and models.
- Purchase costs and warranty expiration dates.
- Asset eligibility and ownership validation.

### Automated Ticket Prioritization

Support ticket priorities are automatically calculated
using business impact and urgency.

The priority engine supports four classifications:

| Priority | Classification |
|---|---|
| P1 | Critical |
| P2 | High |
| P3 | Medium |
| P4 | Low |

Technical complexity is evaluated separately from
business priority.

### Automated Technician Assignment

Technician selection is based on:

- Facility location.
- Employment status.
- Technical specialization.
- Required support tier.
- Maximum concurrent workload.
- Current technician workload.

The assignment engine prefers the lowest qualified
support tier to preserve advanced technical resources.

### Priority-Based Ticket Queue

- Higher-priority tickets receive assignment preference.
- Tickets with equal priority are ordered by submission time.
- Unqualified technicians cannot receive tickets.
- Technician workload limits are enforced.
- Unassigned tickets remain queued.
- Assignment failure reasons are recorded.

### SLA Monitoring

Resolution deadlines are calculated according to
ticket priority.

| Priority | Resolution Target |
|---|---:|
| P1 | 4 hours |
| P2 | 8 hours |
| P3 | 24 hours |
| P4 | 72 hours |

The current prototype identifies unresolved tickets
that have exceeded their SLA deadlines.

## Initial Simulation Results

An initial test involving 100 support tickets produced
the following results:

| Metric | Result |
|---|---:|
| Total Support Tickets | 100 |
| Successfully Assigned | 32 |
| Queued Tickets | 68 |
| Total Technician Capacity | 111 |
| Unused Technician Capacity | 79 |
| Workload Utilization | 28.8% |

### Assignment Failure Analysis

| Reason | Tickets |
|---|---:|
| No Matching Specialization | 36 |
| Insufficient Support Tier | 18 |
| Capacity Reached | 14 |

### Key Business Insights

- 79.4% of queued tickets were associated with
  specialization or support capability limitations.
- Manufacturing Plant A accounted for 70.6% of
  the initial ticket backlog.
- All five critical-priority tickets remained queued.
- Available technician capacity did not necessarily
  translate into qualified support availability.

These findings demonstrate how staffing allocation,
technical capabilities, and organizational constraints
can influence IT service delivery.

The initial results represent a single-point-in-time
backlog simulation rather than historical service
desk performance.

## Technologies

### Currently Implemented

- Python
- Pandas
- Faker
- Python Dateutil
- Git
- CSV Data Integration
- Visual Studio Code

### Planned Technologies

- Microsoft SQL Server
- T-SQL
- Streamlit
- Pytest

## System Workflow

```mermaid
flowchart TD
    A[Enterprise Data Generation] --> B[IT Asset Management]
    A --> C[Technician Configuration]
    B --> D[Support Ticket Generation]
    E[IT Issue Catalog] --> D
    D --> F[Business Impact and Urgency]
    F --> G[Priority Calculation]
    G --> H[Priority-Based Waiting Queue]
    C --> I[Technician Assignment Engine]
    H --> I
    I --> J{Qualified Technician Available?}
    J -->|Yes| K[Assign Technician]
    J -->|No| L[Keep Ticket Queued]
    K --> M[Workload Management]
    K --> N[SLA Monitoring]
    L --> N
    M --> O[Operational Data Export]
    N --> O
```

## Project Structure

```text
IT360-Enterprise-IT-Automation/
|
|-- data/
|   |-- raw/
|       |-- facilities.csv
|       |-- departments.csv
|       |-- employees.csv
|       |-- technicians.csv
|       |-- assets.csv
|       |-- issue_types.csv
|       |-- tickets.csv
|       |-- technician_workloads.csv
|
|-- src/
|   |-- generate_data.py
|   |-- generate_issue_types.py
|   |-- generate_tickets.py
|
|-- .gitignore
|-- requirements.txt
|-- README.md
```

## Installation and Usage

### Create a virtual environment

```powershell
python -m venv .venv
```

### Activate the virtual environment (Windows)

```powershell
.venv\Scripts\Activate.ps1
```

### Install project dependencies

```powershell
pip install -r requirements.txt
```

### Generate enterprise datasets

```powershell
python src/generate_data.py
```

### Generate IT issue types

```powershell
python src/generate_issue_types.py
```

### Generate and process support tickets

```powershell
python src/generate_tickets.py
```

Generated datasets are stored in the data/raw directory.

## Development Roadmap

### Phase 1 – Enterprise Data and Automation Prototype

- [x] Enterprise data generation
- [x] Employee and facility relationships
- [x] IT asset management
- [x] IT issue catalog
- [x] Initial support ticket generation
- [x] Automated priority calculation
- [x] Technician capability configuration
- [x] Automated technician assignment
- [x] Priority-based ticket queue
- [x] Basic SLA monitoring
- [ ] Chronological ticket lifecycle simulation
- [ ] Automated escalation
- [ ] Scale simulation to 10,000 support tickets

### Phase 2 – Database Integration

- [ ] SQL Server relational database
- [ ] Primary and foreign key constraints
- [ ] Python ETL processes
- [ ] SQL reporting queries

### Phase 3 – Automation Engine

- [ ] Modular business logic
- [ ] Dynamic workload management
- [ ] Automated ticket resolution workflows
- [ ] Staffing optimization analysis

### Phase 4 – Interactive Application

- [ ] Streamlit application
- [ ] Service desk performance dashboard
- [ ] IT asset management dashboard
- [ ] Technician workload analytics
- [ ] SLA performance reporting

### Phase 5 – Testing and Documentation

- [ ] Automated unit testing
- [ ] Integration testing
- [ ] Performance optimization
- [ ] Technical documentation

## Project Status

This project is actively under development. The current
version provides a functional Python-based prototype for
enterprise IT data generation, ticket prioritization,
technician assignment, queue management, and basic SLA
monitoring.

Future development will focus on chronological ticket
processing, database integration, automated escalation,
and interactive operational reporting.

## Disclaimer

All enterprise records, employees, technicians, assets,
financial information, and support tickets are synthetic
and were created for educational and portfolio purposes.

This project does not contain proprietary company data.

## Author

Gregory Romo

- B.B.A. in Management Information Systems – Magna Cum Laude
- A.A.S. in Computer Networking and Service Technology
- 3+ years of experience supporting IT operations

Professional interests include IT automation, business
systems, data analytics, enterprise technology, and
business process improvement.
a