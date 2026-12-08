
import pandas as pd
from pathlib import Path
from faker import Faker
import random
from datetime import datetime, timedelta

# =====================================
# Simulation Configuration
# =====================================
fake = Faker()

Faker.seed(42)
random.seed(42)

simulation_date = datetime(2026, 12, 1, 23, 59, 59)

number_of_tickets = 10000

output_dir = (
    Path(__file__).resolve().parent.parent
    / "data" / "raw"
)

# =====================================
# Load Existing Enterprise Datasets
# =====================================
df_facilities = pd.read_csv(
    output_dir / "facilities.csv"
)

df_departments = pd.read_csv(
    output_dir / "departments.csv"
)

df_technicians = pd.read_csv(
    output_dir / "technicians.csv"
)

df_issue_types = pd.read_csv(
    output_dir / "issue_types.csv"
)

df_assets = pd.read_csv(
    output_dir / "assets.csv"
)

df_employees = pd.read_csv(
    output_dir / "employees.csv"
)   

df_employees["Hire_Date"] = pd.to_datetime(df_employees["Hire_Date"])
df_employees["Termination_Date"] = pd.to_datetime(df_employees["Termination_Date"])
df_assets["Purchase_Date"] = pd.to_datetime(df_assets["Purchase_Date"])
df_assets["Warranty_Expiration"] = pd.to_datetime(df_assets["Warranty_Expiration"])

# =====================================
# Issue-to-Asset Compatibility Rules
# =====================================
issue_asset_compatibility = {
    1: ["Laptop","Desktop","Industrial Computer"],
    2: ["Desktop"],
    3: ["Printer"],
    4: ["Barcode Scanner"],
    5: ["Industrial Computer"],
    6: ["Laptop","Desktop"],
    7: ["Laptop","Desktop","Tablet","Industrial Computer"],
    8: ["Laptop","Desktop"],
    9: ["Laptop","Desktop"],
    10: ["Laptop","Desktop","Industrial Computer"],
    13: ["Network Switch"],
    22: ["Laptop","Desktop","Industrial Computer"],
    24: ["Laptop","Desktop","Industrial Computer"],
    28: ["Server"]
}

asset_required_issues = df_issue_types[
    df_issue_types["Asset_Required"] == True
]
required_issue_ids = set(
    asset_required_issues["Issue_Type_ID"]
)
compatibility_issue_ids = set(
    issue_asset_compatibility.keys()
)

valid_asset_types = set(
    df_assets["Asset_Type"]
)

compatibility_asset_types = set()

for asset_types in issue_asset_compatibility.values():

    compatibility_asset_types.update(asset_types)

print("All compatibility asset types are valid:",
      compatibility_asset_types.issubset(
          valid_asset_types
      ))
print("\n")
print("All required issues have compatibility rules:",
      required_issue_ids == compatibility_issue_ids)

print("\n--- Enterprise Dataset Loading ---")

print("Facilities:", len(df_facilities))
print("Departments:", len(df_departments))
print("Technicians:", len(df_technicians))
print("Employees:", len(df_employees))
print("Assets:", len(df_assets))
print("Issue types:", len(df_issue_types))

print("\n--- Ticket Business Rules ---")

print("Issues requiring assets:",
      len(asset_required_issues))

print("Compatibility rules:",
      len(issue_asset_compatibility))

print("Planned ticket volume:",
      number_of_tickets)

# =====================================
# Ticket Generation Configuration
# =====================================
test_ticket_count = 100

ticket_start_date = simulation_date - timedelta(
    days=365
)
tickets = []

# =====================================
# Initialize Technician Workloads
# =====================================
technician_workloads = {}

for technician_id in df_technicians["Technician_ID"]:

    technician_workloads[technician_id] = 0

# =====================================
# Select Eligible Employee
# =====================================
def select_eligible_employee(ticket_date):

    ticket_day = pd.Timestamp(ticket_date).normalize()

    eligible_employees = df_employees[
        (df_employees["Hire_Date"] <= ticket_day)
        &
        (df_employees["Termination_Date"].isna()
         | (df_employees["Termination_Date"] >= ticket_day)
        )
    ]
    
    if eligible_employees.empty:
        return None

    selected_employee = eligible_employees.iloc[
        random.randrange(len(eligible_employees))
    ]
    return selected_employee

def get_employee_facility(employee):
    department_id = employee["Department_ID"]
    facility_id = df_departments.loc[df_departments["Department_ID"] == department_id,"Facility_ID"].iloc[0]
    return facility_id

# =====================================
# Retrieve Eligible Equipment
# =====================================
def get_eligible_assets(employee, ticket_date):

    employee_id = employee["Employee_ID"]

    department_id = employee["Department_ID"]

    facility_id = get_employee_facility(employee)

    available_assets = df_assets[
        (df_assets["Facility_ID"] == facility_id)
        &
        (df_assets["Purchase_Date"] <= ticket_date)
        &
        (df_assets["Asset_Status"] == "In Service")
    ]   

    individual_condition = (
        (available_assets["Assignment_Type"] == "Individual")
        & (available_assets["Employee_ID"] == employee_id)
    )

    shared_condition = (
        (available_assets["Assignment_Type"] == "Shared")
        & (available_assets["Department_ID"] == department_id)
    )

    infrastructure_condition = (
        available_assets["Assignment_Type"] == "Infrastructure"
    )

    eligible_assets = available_assets[
        individual_condition
        |
        shared_condition
        |
        infrastructure_condition
    ]

    return eligible_assets

# =====================================
# Select Compatible Issue
# =====================================
def select_compatible_issue(employee, eligible_assets):

    available_asset_types = set(
        eligible_assets["Asset_Type"]
    )

    eligible_issue_ids = []

    for index, issue in df_issue_types.iterrows():

        issue_id = issue["Issue_Type_ID"]

        if not issue["Asset_Required"]:

            eligible_issue_ids.append(issue_id)

        elif employee["Employment_Status"] == "Active":

            compatible_types = set(
                issue_asset_compatibility[issue_id]
            )

            # Check whether the two sets intersect
            if available_asset_types & compatible_types:
                eligible_issue_ids.append(issue_id)
            # If compatible equipment exists,
            # append the issue ID

    eligible_issues = df_issue_types[
        df_issue_types["Issue_Type_ID"].isin(
            eligible_issue_ids
        )
    ]

    if eligible_issues.empty:
        return None

    selected_issue = eligible_issues.iloc[
        random.randrange(len(eligible_issues))
    ]
    return selected_issue

# =====================================
# Select Compatible Asset
# =====================================
def select_compatible_asset(issue, eligible_assets):

    if not issue["Asset_Required"]:
        return None

    issue_id = issue["Issue_Type_ID"]

    compatible_types = issue_asset_compatibility[
        issue_id
    ]

    # Filter eligible_assets by compatible_types
    compatible_assets = eligible_assets[
        eligible_assets["Asset_Type"].isin(compatible_types)
    ]

    if compatible_assets.empty:
        return None

    selected_asset = compatible_assets.iloc[
        random.randrange(len(compatible_assets))
    ]

    return selected_asset["Asset_ID"]

# =====================================
# Ticket Priority Matrix
# =====================================
priority_matrix = {
    ("Low", "Low"): "P4",
    ("Low", "Medium"): "P3",
    ("Low", "High"): "P3",
    ("Low", "Critical"): "P2",

    ("Medium", "Low"): "P3",
    ("Medium", "Medium"): "P3",
    ("Medium", "High"): "P2",
    ("Medium", "Critical"): "P2",

    ("High", "Low"): "P3",
    ("High", "Medium"): "P2",
    ("High", "High"): "P2",
    ("High", "Critical"): "P1",
    
    ("Critical", "Low"): "P2",
    ("Critical", "Medium"): "P2",
    ("Critical", "High"): "P1",
    ("Critical", "Critical"): "P1"
}

# =====================================
# Business Impact Configuration
# =====================================
impact_levels = [
    "Low",
    "Medium",
    "High",
    "Critical"
]

impact_weights = {
    "Individual": [100, 0, 0, 0],
    "General": [65, 25, 9, 1],
    "Infrastructure": [5, 20, 50, 25],
    "Security": [5, 15, 40, 40]
}

def determine_business_impact(issue):

    issue_id = issue["Issue_Type_ID"]

    if issue_id in [2, 6, 9, 16, 26, 27]:
        profile = "Individual"

    elif issue_id in [13,15,28,30]:
        profile = "Infrastructure"

    elif issue_id in [23,25]:
        profile = "Security"

    else: profile = "General"

    business_impact = random.choices(
        impact_levels,
        weights=impact_weights[profile],
        k=1
    )[0]

    return business_impact

# =====================================
# Urgency Configuration
# =====================================
urgency_levels = [
    "Low",
    "Medium",
    "High",
    "Critical"
]

urgency_weights = {
    "Low": [50, 35, 14, 1],
    "Medium": [20, 50, 25, 5],
    "High": [5, 25, 50, 20],
    "Critical": [0, 5, 35, 60]
}

def determine_urgency(business_impact):

    weights = urgency_weights[business_impact]

    urgency = random.choices(
        urgency_levels,
        weights=weights,
        k=1
    )[0]

    return urgency

# =====================================
# Automated Technician Selection
# =====================================
def select_technician(issue, facility_id, technician_workloads):

    required_specialization = issue[
        "Required_Specialization"
    ]

    required_tier = issue[
        "Required_Support_Tier"
    ]

    local_technicians = df_technicians[
        (df_technicians["Facility_ID"] == facility_id)
        &
        (df_technicians["Employment_Status"] == "Active")
    ]
    if local_technicians.empty:
        return None, "No Local Technician"

    matching_technicians = local_technicians[
        local_technicians["Specialization"] == required_specialization
    ]
    if matching_technicians.empty:
        return None, "No Matching Specialization"

    qualified_technicians = matching_technicians[
        matching_technicians["Max_Support_Tier"] >= required_tier
    ].copy()
    if qualified_technicians.empty:
        return None, "Insufficient Support Tier"

    qualified_technicians["Current_Workload"] = (
        qualified_technicians["Technician_ID"]
        .map(technician_workloads)
        .fillna(0)
    )

    available_technicians = qualified_technicians[
        qualified_technicians["Current_Workload"] 
        < 
        qualified_technicians["Max_Concurrent_Tickets"]
    ]

    if available_technicians.empty:
        return None, "Capacity Reached"

    ranked_technicians = available_technicians.sort_values(
        by=[
            "Max_Support_Tier",
            "Current_Workload",
            "Technician_ID"
        ],
        ascending=[True, True, True]
    )

    selected_technician = ranked_technicians.iloc[0]

    return selected_technician["Technician_ID"], "Assigned"
test_issue = df_issue_types.loc[
    df_issue_types["Issue_Type_ID"] == 26
].iloc[0]

test_facility_id = 3

technician_id, assignment_result = select_technician(
    test_issue,
    test_facility_id,
    technician_workloads
)

# =====================================
# Ticket Queue Configuration
# =====================================
priority_rank = {
    "P1": 1,
    "P2": 2,
    "P3": 3,
    "P4": 4
}

# =====================================
# Build Priority-Based Waiting Queue
# =====================================
def get_waiting_queue(tickets, current_time):

    waiting_tickets = []

    for ticket in tickets:

        if (
            ticket["Status"] == "Queued"
            and ticket["Created_At"] <= current_time
        ):

            waiting_tickets.append(ticket)

    ranked_queue = sorted(
        waiting_tickets,
        key=lambda ticket: (
            priority_rank[ticket["Priority"]],
            ticket["Created_At"],
            ticket["Ticket_ID"]
        )
    )
    return ranked_queue

# =====================================
# Process Waiting Ticket Queue
# =====================================
def process_waiting_queue(
    tickets,
    current_time,
    technician_workloads
):

    waiting_queue = get_waiting_queue(
        tickets,
        current_time
    )

    for ticket in waiting_queue:

        issue_id = ticket["Issue_Type_ID"]

        # Retrieve the issue record
        issue = df_issue_types.loc[
            df_issue_types["Issue_Type_ID"] == issue_id
        ].iloc[0]

        # Attempt technician assignment
        technician_id, assignment_result = select_technician(
            issue,
            ticket["Facility_ID"],
            technician_workloads
        )

        # Record assignment outcome
        ticket["Assignment_Result"] = assignment_result

        if technician_id is not None:

            ticket["Technician_ID"] = technician_id
            ticket["Status"] = "Assigned"
            ticket["Assigned_At"] = current_time
            technician_workloads[technician_id] += 1

    return technician_workloads

# =====================================
# Calculate Ticket Priority
# =====================================
def calculate_priority(business_impact, urgency):

    priority = priority_matrix[(business_impact, urgency)]

    return priority

# =====================================
# SLA Configuration
# =====================================

sla_hours = {
    "P1": 4,
    "P2": 8,
    "P3": 24,
    "P4": 72
}

def calculate_sla_deadline(ticket_date, priority):

    hours = sla_hours[priority]

    deadline = ticket_date + timedelta(hours=hours)

    return deadline


# =====================================
# Generate Test Support Tickets
# =====================================
for i in range(1, test_ticket_count + 1):

    ticket_date = fake.date_time_between(
        start_date=ticket_start_date,
        end_date=simulation_date
    )

    employee = select_eligible_employee(ticket_date)

    if employee is None:
        continue

    facility_id = get_employee_facility(employee)

    eligible_assets = get_eligible_assets(
        employee,
        ticket_date
    )

    issue = select_compatible_issue(
        employee,
        eligible_assets
    )

    if issue is None:
        continue

    asset_id = select_compatible_asset(
        issue,
        eligible_assets
    )

    if issue["Asset_Required"] and asset_id is None:
        continue

    business_impact = determine_business_impact(issue)
    urgency = determine_urgency(business_impact)
    priority = calculate_priority(business_impact, urgency)
    sla_deadline = calculate_sla_deadline(ticket_date, priority)

    ticket_id = len(tickets) + 1
    tickets.append({
        "Ticket_ID": ticket_id,
        "Ticket_Number": f"INC-{ticket_id:07d}",
        "Employee_ID": employee["Employee_ID"],
        "Facility_ID": facility_id,
        "Issue_Type_ID": issue["Issue_Type_ID"],
        "Asset_ID": asset_id,
        "Ticket_Description": issue["Issue_Name"],
        "Created_At": ticket_date,
        "Business_Impact": business_impact,
        "Urgency": urgency,
        "Priority": priority,
        "Technician_ID": None,
        "Status": "Queued",
        "Assigned_At": None,
        "Assignment_Result": "Pending",
        "SLA_Deadline": sla_deadline
    })

# =====================================
# Execute Test Queue
# =====================================
current_time = simulation_date

technician_workloads = {
    technician_id: 0
    for technician_id in df_technicians["Technician_ID"]
}

technician_workloads = process_waiting_queue(
    tickets,
    current_time,
    technician_workloads
)

df_tickets = pd.DataFrame(tickets)
df_tickets["Asset_ID"] = (
    df_tickets["Asset_ID"].astype("Int64")
)
df_tickets["Technician_ID"] = (
    df_tickets["Technician_ID"].astype("Int64")
)
df_assets["Employee_ID"] = (
    df_assets["Employee_ID"].astype("Int64")
)
df_assets["Department_ID"] = (
    df_assets["Department_ID"].astype("Int64")
)
df_tickets["Assigned_At"] = pd.to_datetime(
    df_tickets["Assigned_At"]
)
df_tickets["SLA_Deadline"] = pd.to_datetime(
    df_tickets["SLA_Deadline"]
)

df_tickets["SLA_Breached"] = (
    (df_tickets["SLA_Deadline"] < simulation_date)
    &
    (df_tickets["Status"] != "Resolved")
)

print(df_tickets.head(10))

print("\nTotal test tickets:", len(df_tickets))


print("\n--- Test Ticket Validation ---")

print("Total test tickets:",
      len(df_tickets))

print("Correct ticket quantity:",
      len(df_tickets) == test_ticket_count)

print("Unique ticket IDs:",
      df_tickets["Ticket_ID"].is_unique)

print("Unique ticket numbers:",
      df_tickets["Ticket_Number"].is_unique)

print("Valid employee IDs:",
      df_tickets["Employee_ID"].isin(
          df_employees["Employee_ID"]
      ).all())

print("Valid facility IDs:",
      df_tickets["Facility_ID"].isin(
          df_facilities["Facility_ID"]
      ).all())

print("Valid issue type IDs:",
      df_tickets["Issue_Type_ID"].isin(
          df_issue_types["Issue_Type_ID"]
      ).all())

print("Valid asset IDs:",
      df_tickets["Asset_ID"].dropna().isin(
          df_assets["Asset_ID"]
      ).all())

print("Valid ticket dates:",
      df_tickets["Created_At"].between(
          ticket_start_date,
          simulation_date
      ).all())

print("\nIssue Type Distribution:")
print(df_tickets["Issue_Type_ID"].value_counts())
print("\nAsset Distribution:")
print(df_tickets["Asset_ID"].value_counts())

print("\n--- SLA Validation ---")

print("All tickets have SLA deadlines:",
      df_tickets["SLA_Deadline"].notna().all())

print("Valid SLA deadlines:",
      (
          df_tickets["SLA_Deadline"] >
          df_tickets["Created_At"]
      ).all())

print("Correct SLA duration:",
      (
          df_tickets["SLA_Deadline"] -
          df_tickets["Created_At"]
          ==
          pd.to_timedelta(
              df_tickets["Priority"].map(sla_hours),
              unit="h"
          )
      ).all())

print("\nSLA Breaches:",
      df_tickets["SLA_Breached"].sum())

print("\nSLA Breaches by Priority:")

print(df_tickets.groupby(
    "Priority"
)["SLA_Breached"].sum())

# =====================================
# Ticket Priority Validation
# =====================================
print("\n--- Ticket Priority Validation ---")

print("Complete priority matrix:",
      set(priority_matrix.keys()) == {
          (impact, urgency)
          for impact in impact_levels
          for urgency in urgency_levels
      })

print("Valid business impact:",
      df_tickets["Business_Impact"].isin(
          impact_levels
      ).all())

print("Valid urgency:",
      df_tickets["Urgency"].isin(
          urgency_levels
      ).all())

print("Valid priority:",
      df_tickets["Priority"].isin(
          ["P1", "P2", "P3", "P4"]
      ).all())

print("No missing priority values:",
      df_tickets["Priority"].notna().all())

expected_priorities = []
for index, ticket in df_tickets.iterrows():

    expected_priority = priority_matrix[
        (
            ticket["Business_Impact"],
            ticket["Urgency"]
        )
    ]

    expected_priorities.append(expected_priority)

print("All priorities calculated correctly:",
      df_tickets["Priority"].tolist() ==
      expected_priorities)

print("\nBusiness Impact Distribution:")

print(df_tickets["Business_Impact"].value_counts())

print("\nUrgency Distribution:")

print(df_tickets["Urgency"].value_counts())

print("\nPriority Distribution:")

print(df_tickets["Priority"].value_counts().sort_index())

# =====================================
# Ticket Assignment Validation
# =====================================
assigned_tickets = df_tickets[
    df_tickets["Status"] == "Assigned"
]

queued_tickets = df_tickets[
    df_tickets["Status"] == "Queued"
]

print("\n--- Ticket Assignment Validation ---")

print("Total tickets:", len(df_tickets))

print("Assigned tickets:", len(assigned_tickets))

print("Queued tickets:", len(queued_tickets))

print("All tickets accounted for:",
      len(assigned_tickets) + len(queued_tickets)
      == len(df_tickets))

print("Assigned tickets have technicians:",
      assigned_tickets["Technician_ID"].notna().all())

print("Queued tickets have no technicians:",
      queued_tickets["Technician_ID"].isna().all())

print("Valid technician IDs:",
      assigned_tickets["Technician_ID"].isin(
          df_technicians["Technician_ID"]
      ).all())

print("Assigned tickets have assignment dates:",
      assigned_tickets["Assigned_At"].notna().all())

print("Queued tickets have no assignment dates:",
      queued_tickets["Assigned_At"].isna().all())

print("Valid assignment dates:",
      (
          assigned_tickets["Assigned_At"]
          >= assigned_tickets["Created_At"]
      ).all())

print("Assignment dates within simulation:",
      (assigned_tickets["Assigned_At"]
       <= simulation_date).all())

print("No pending assignment results:",
      (df_tickets["Assignment_Result"]
       != "Pending").all())

# =====================================
# Technician Workload Validation
# =====================================
df_workloads = df_technicians[
    [
        "Technician_ID",
        "Facility_ID",
        "Max_Support_Tier",
        "Max_Concurrent_Tickets"
    ]
].copy()

df_workloads["Current_Workload"] = (
    df_workloads["Technician_ID"]
    .map(technician_workloads)
    .fillna(0)
)

df_workloads["Available_Capacity"] = (
    df_workloads["Max_Concurrent_Tickets"]
    -
    df_workloads["Current_Workload"]
)

print("\n--- Technician Workload Validation ---")

print("No technician exceeds capacity:",
      (
          df_workloads["Current_Workload"]
          <= df_workloads["Max_Concurrent_Tickets"]
      ).all())

print("Total workload matches assigned tickets:",
      df_workloads["Current_Workload"].sum()
      == len(assigned_tickets))

print("\nTechnician Workload Distribution:")

print(df_workloads.to_string(index=False))

##############################################################
print("\nTicket Status Distribution:")
print(df_tickets["Status"].value_counts())

print("\nAssignment Result Distribution:")
print(df_tickets["Assignment_Result"].value_counts())

print("\nQueued Tickets by Priority:")
print(queued_tickets["Priority"].value_counts().sort_index())

print("\nQueued Tickets by Facility:")
print(queued_tickets["Facility_ID"].value_counts())

# =====================================
# Export Ticket and Workload Datasets
# =====================================

df_tickets.to_csv(
    output_dir / "tickets.csv",
    index=False
)

df_workloads.to_csv(
    output_dir / "technician_workloads.csv",
    index=False
)

print("\nTicket and workload datasets exported successfully!")