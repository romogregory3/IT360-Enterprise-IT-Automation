import pandas as pd
from pathlib import Path
from faker import Faker
import random
import math
from datetime import date
from dateutil.relativedelta import relativedelta
simulation_date = date(2026, 12, 1)
# Enterprise facilities
facilities = [
    {
        "Facility_ID": 1,
        "Facility_Name": "Corporate Headquarters",
        "City": "Calhoun",
        "State": "GA",
        "Facility_Type": "Corporate"
    },
    {
        "Facility_ID": 2,
        "Facility_Name": "Manufacturing Plant A",
        "City": "Dalton",
        "State": "GA",
        "Facility_Type": "Manufacturing"
    },
    {
        "Facility_ID": 3,
        "Facility_Name": "Manufacturing Plant B",
        "City": "Rome",
        "State": "GA",
        "Facility_Type": "Manufacturing"
    },
    {
        "Facility_ID": 4,
        "Facility_Name": "Distribution Center A",
        "City": "Chattanooga",
        "State": "TN",
        "Facility_Type": "Distribution"
    },
    {
        "Facility_ID": 5,
        "Facility_Name": "Distribution Center B",
        "City": "Atlanta",
        "State": "GA",
        "Facility_Type": "Distribution"
    }
]

# Convert the list into a Pandas DataFrame
df_facilities = pd.DataFrame(facilities)

# Define the output directory
output_dir = Path(__file__).resolve().parent.parent / "data" / "raw"
output_dir.mkdir(parents=True, exist_ok=True)

# Export the data to a CSV file
df_facilities.to_csv(
    output_dir / "facilities.csv",
    index=False
)

# Display the results
print(df_facilities)
print("Facilities dataset successfully generated!")
print("\n")

# =====================================
# Generate Departments Dataset
# =====================================
departments = [
    {
        "Department_ID": 1,
        "Department_Name": "Information Technology",
        "Facility_ID": 1
    },
    {
        "Department_ID": 2,
        "Department_Name": "Finance",
        "Facility_ID": 1
    },
    {
        "Department_ID": 3,
        "Department_Name": "Human Resources",
        "Facility_ID": 1
    },
    {
        "Department_ID": 4,
        "Department_Name": "Procurement",
        "Facility_ID": 1
    },
    {
        "Department_ID": 5,
        "Department_Name": "Manufacturing",
        "Facility_ID": 2
    },
    {
        "Department_ID": 6,
        "Department_Name": "Quality Assurance",
        "Facility_ID": 3
    },
    {
        "Department_ID": 7,
        "Department_Name": "Logistics",
        "Facility_ID": 4
    },
    {
        "Department_ID": 8,
        "Department_Name": "Warehouse Operations",
        "Facility_ID": 5
    }
]

# Convert the list into a DataFrame
df_departments = pd.DataFrame(departments)

# Export the dataset
df_departments.to_csv(
    output_dir / "departments.csv",
    index=False
)

# Display the results
print(df_departments)
print("Departments dataset successfully generated!")
print("\n")

# =====================================
# Generate Technicians Dataset
# =====================================
#Initialize Faker
fake = Faker()

# Ensure reproducible data generation
Faker.seed(42)
random.seed(42)

# Generate Technicians Dataset
technicians = []
for i in range(1,21):
    technicians.append({
        "Technician_ID": i,
        "Technician_Name": fake.name(),
        "Department_ID": 1,
        "Facility_ID": random.randint(1, 5)
    })

#Random Specialization
for t in technicians:
    t["Specialization"] = random.choice(["Hardware Support", "Software Support", 
                                         "Network Support", "ERP Support", "Cybersecurity",
                                         "Systems Admin"])

#Ramdom Years of Experience
for t in technicians:
    t["Years_of_Experience"] = random.randint(1, 15)

# =====================================
# Technician Capability Configuration
# =====================================
support_tiers = [1, 2, 3]

support_tier_weights = [40, 35, 25]

workload_capacity = {
    1: 8,
    2: 5,
    3: 3
}

# =====================================
# Enrich Technician Records
# =====================================
technician_rng = random.Random(43)

for technician in technicians:

    # Randomly select maximum support tier
    max_support_tier = technician_rng.choices(support_tiers, weights=support_tier_weights, k=1)[0]

    # Retrieve workload capacity
    max_concurrent_tickets = workload_capacity[max_support_tier]

    # Assign employment status
    employment_status = "Active"

    # Update technician record
    technician["Max_Support_Tier"] = max_support_tier

    technician["Max_Concurrent_Tickets"] = max_concurrent_tickets

    technician["Employment_Status"] = employment_status


df_technicians = pd.DataFrame(technicians)
df_technicians.to_csv(output_dir / "technicians.csv", index=False)
print(df_technicians)

print("\n--- Technician Facility Coverage ---")
technician_coverage = pd.crosstab(
    df_technicians["Facility_ID"],
    df_technicians["Specialization"]
)
print(technician_coverage)
print("Technicians dataset generated!")
print("\n")

# =====================================
# Technician Capability Validation
# =====================================
print("\n--- Technician Capability Validation ---")

print("Total technicians:",
      len(df_technicians))

print("Unique technician IDs:",
      df_technicians["Technician_ID"].is_unique)

print("Valid facility IDs:",
      df_technicians["Facility_ID"].isin(
          df_facilities["Facility_ID"]
      ).all())

print("Valid support capabilities:",
      df_technicians["Max_Support_Tier"].isin(
          support_tiers
      ).all())

print("Valid workload capacities:",
      (df_technicians["Max_Concurrent_Tickets"]
       > 0).all())

print("Correct workload capacities:",
      (
          df_technicians["Max_Support_Tier"].map(
              workload_capacity
          )
          ==
          df_technicians["Max_Concurrent_Tickets"]
      ).all())

print("Valid employment statuses:",
      df_technicians["Employment_Status"].isin(
          ["Active", "Inactive"]
      ).all())

print("\nTechnician Support Tier Distribution:")

print(df_technicians["Max_Support_Tier"].value_counts())

print("\nTotal Concurrent Ticket Capacity:")

print(df_technicians["Max_Concurrent_Tickets"].sum())

print("\nTicket Capacity by Facility:")

print(df_technicians.groupby(
    "Facility_ID"
)["Max_Concurrent_Tickets"].sum())


print("\n--- Technician Facility Coverage ---")
technician_coverage = pd.crosstab(
    df_technicians["Facility_ID"],
    df_technicians["Specialization"]
)
print(technician_coverage.to_string())


# =====================================
# Generate Employees Dataset
# =====================================
employees = []
department_ids = [1, 2, 3, 4, 5, 6, 7, 8]
department_weights = [7, 4, 3, 3, 50, 8, 10, 15]

for i in range(1, 1001):
    first_name = fake.first_name()
    last_name = fake.last_name()
    hire_date = fake.date_between(
        start_date=simulation_date - relativedelta(years=20),
    end_date=simulation_date
    )
    employment_status = random.choices(["Active", "Inactive"], weights=[95, 5], k=1)[0]
    if employment_status == "Inactive":
        termination_date = fake.date_between(
            start_date=hire_date,
            end_date=simulation_date
        )
    else:
        termination_date = None

    employees.append({
        "Employee_ID": i,
        "First_Name": first_name,
        "Last_Name": last_name,
        "Employee_Email": f"{first_name}.{last_name}{i}@example.com".lower(),
        "Department_ID": random.choices(department_ids, weights=department_weights, k=1)[0],
        "Hire_Date": hire_date,
        "Termination_Date": termination_date,
        "Employment_Status": employment_status
    })
df_employees = pd.DataFrame(employees)
df_employees.to_csv(output_dir / "employees.csv", index=False)
print(df_employees["Department_ID"].value_counts())
print("\n")
print(df_employees.head(10)) 
print("Employees dataset generated!")


# =====================================
# Employee Dataset Validation
# =====================================
print("\n--- Employee Data Validation ---")

print("Total employees:", len(df_employees))

print("Unique employee IDs:",
      df_employees["Employee_ID"].is_unique)

print("Unique email addresses:",
      df_employees["Employee_Email"].is_unique)

print("\nDepartment Distribution:")
print(df_employees["Department_ID"].value_counts())
print("Valid department IDs:",
      df_employees["Department_ID"].isin(
          df_departments["Department_ID"]
      ).all())
print("\nEmployment Status Distribution:")
print(df_employees["Employment_Status"].value_counts())

active_employees = df_employees[
    df_employees["Employment_Status"] == "Active"
]
print("Active employees have no termination date:",
active_employees["Termination_Date"].isna().all())

inactive_employees = df_employees[
    df_employees["Employment_Status"] == "Inactive"
]
print("Inactive employees have termination dates:",
      inactive_employees["Termination_Date"].notna().all())
print()
print("Valid termination dates:",
      (
          inactive_employees["Termination_Date"] >=
          inactive_employees["Hire_Date"]
      ).all())

# =====================================
# Generate IT Assets Dataset
# =====================================
# Department equipment eligibility
department_equipment = {
    1: ["Laptop", "Desktop", "Tablet", "Printer"],
    2: ["Laptop", "Desktop", "Printer"],
    3: ["Laptop", "Desktop", "Printer"],
    4: ["Laptop", "Desktop", "Tablet", "Printer"],
    5: ["Desktop", "Tablet", "Barcode Scanner",
        "Industrial Computer", "Printer"],
    6: ["Laptop", "Desktop", "Tablet",
        "Barcode Scanner", "Industrial Computer", "Printer"],
    7: ["Laptop", "Desktop", "Tablet",
        "Barcode Scanner", "Printer"],
    8: ["Desktop", "Tablet", "Barcode Scanner", "Printer"]
}

assets = []

# Employees eligible for individual computers
eligible_employees = active_employees[
    ~active_employees["Department_ID"].isin([5, 8])
]

selected_employees = eligible_employees.copy()

print("Eligible employees:", len(eligible_employees))


for i in range(1, len(selected_employees) + 1):

    asset_tag = f"IT360-{i:06d}"

    serial_number = fake.bothify(
        text="??-########"
    ).upper()

    # Select an eligible employee
    selected_employee = selected_employees.iloc[i - 1]

    # Retrieve Employee_ID
    employee_id = selected_employee["Employee_ID"]
    
    # Retrieve Department_ID
    department_id = selected_employee["Department_ID"]

    # Retrieve Facility_ID
    facility_id = df_departments.loc[
    df_departments["Department_ID"] == department_id,
    "Facility_ID"
    ].iloc[0]

    # Select an eligible personal computer
    asset_type = random.choice(["Laptop", "Desktop"])
    
    assets.append({
        "Asset_ID": i,
        "Asset_Tag": asset_tag,
        "Serial_Number": serial_number,
        "Asset_Type": asset_type,
        "Employee_ID": employee_id,
        "Department_ID": department_id,
        "Facility_ID": facility_id,
        "Assignment_Type": "Individual",
        "Asset_Status": "In Service"
    })


# =====================================
# Generate Shared IT Assets
# =====================================
department_counts = active_employees[
    "Department_ID"
].value_counts()


def generate_shared_assets(
    department_id,
    asset_type,
    employees_per_device
):
    if department_id not in department_equipment:
        raise ValueError("Invalid department ID")
    if employees_per_device <= 0:
        raise ValueError("Employees per device must be > 0")
        
    # Validate equipment eligibility
    if asset_type not in department_equipment[department_id]:
        raise ValueError(
            "Equipment is not eligible for this department"
        )

    # Retrieve the number of active employees
    employee_count = department_counts.get(
        department_id, 0
    )

    # Calculate equipment requirements
    required_assets = math.ceil(
        employee_count / employees_per_device
    )

    # Retrieve facility ID
    facility_id = df_departments.loc[
        df_departments["Department_ID"] == department_id,
        "Facility_ID"
    ].iloc[0]

    for i in range(required_assets):

        asset_id = len(assets) + 1

        # Generate asset tag
        asset_tag = f"IT360-{asset_id:06d}"

        # Generate serial number
        serial_number = fake.bothify(
            text="??-########"
        ).upper()

        assets.append({
            "Asset_ID": asset_id,
            "Asset_Tag": asset_tag,
            "Serial_Number": serial_number,
            "Asset_Type": asset_type,
            "Employee_ID": None,
            "Department_ID": department_id,
            "Facility_ID": facility_id,
            "Assignment_Type": "Shared",
            "Asset_Status": "In Service"
        })

    return required_assets


# Manufacturing
industrial_computers = generate_shared_assets(
    5, "Industrial Computer", 5
)

generate_shared_assets(5, "Desktop", 10)
generate_shared_assets(5, "Tablet", 20)

# Warehouse Operations
generate_shared_assets(8, "Barcode Scanner", 3)
generate_shared_assets(8, "Desktop", 10)
generate_shared_assets(8, "Printer", 20)

# Quality Assurance
generate_shared_assets(6, "Tablet", 5)

# Logistics
generate_shared_assets(7, "Barcode Scanner", 5)

# Corporate departments
for department_id in [1, 2, 3, 4]:
    generate_shared_assets(
        department_id, "Printer", 15
    )

manufacturing_count = department_counts.get(5, 0)

# =====================================
# Generate Infrastructure Assets
# =====================================

infrastructure_requirements = {
    "Corporate": {
        "Server": 6,
        "Network Switch": 10,
        "Router": 2,
        "Wireless Access Point": 12,
        "Firewall": 2,
        "UPS": 6
    },

    "Manufacturing": {
        "Server": 3,
        "Network Switch": 15,
        "Router": 2,
        "Wireless Access Point": 20,
        "Firewall": 2,
        "UPS": 4
    },

    "Distribution": {
        "Server": 2,
        "Network Switch": 8,
        "Router": 2,
        "Wireless Access Point": 15,
        "Firewall": 2,
        "UPS": 3
    }
}

def generate_infrastructure_assets(
    facility_id,
    asset_type,
    quantity
):

    for i in range(quantity):

        asset_id = len(assets) + 1

        # Generate asset tag
        asset_tag = f"IT360-{asset_id:06d}"
        # Generate serial number
        serial_number = fake.bothify(
        text="??-########"
         ).upper()
        
        assets.append({
            "Asset_ID": asset_id,
            "Asset_Tag": asset_tag,
            "Serial_Number": serial_number,
            "Asset_Type": asset_type,
            "Employee_ID": None,
            "Department_ID": None,
            "Facility_ID": facility_id,
            "Assignment_Type": "Infrastructure",
            "Asset_Status": "In Service"
        })

    return quantity


for index, facility in df_facilities.iterrows():

    facility_id = facility["Facility_ID"]
    facility_type = facility["Facility_Type"]

    equipment = infrastructure_requirements[facility_type]

    for asset_type, quantity in equipment.items():

        generate_infrastructure_assets(
            facility_id,
            asset_type,
            quantity
        )

# =====================================
# Generate Unassigned Spare Inventory
# =====================================
spare_inventory_rates = {
    "Laptop": 0.10,
    "Desktop": 0.10,
    "Industrial Computer": 0.05,
    "Barcode Scanner": 0.10,
    "Tablet": 0.10,
    "Printer": 0.05,
    "Network Switch": 0.05,
    "Wireless Access Point": 0.05
}

# Create a snapshot of deployed equipment
df_deployed_assets = pd.DataFrame(assets)

deployed_counts = df_deployed_assets.groupby(
    ["Facility_ID", "Asset_Type"]
).size()


# Reusable spare inventory function
def generate_spare_assets(
    facility_id,
    asset_type,
    quantity
):

    for i in range(quantity):

        asset_id = len(assets) + 1

        asset_tag = f"IT360-{asset_id:06d}"

        serial_number = fake.bothify(
            text="??-########"
        ).upper()

        assets.append({
            "Asset_ID": asset_id,
            "Asset_Tag": asset_tag,
            "Serial_Number": serial_number,
            "Asset_Type": asset_type,
            "Employee_ID": None,
            "Department_ID": None,
            "Facility_ID": facility_id,
            "Assignment_Type": "Unassigned",
            "Asset_Status": "Available"
        })

    return quantity


# Calculate and generate spare equipment
expected_spares = 0

for (facility_id, asset_type), quantity in deployed_counts.items():

    if asset_type in spare_inventory_rates:

        spare_rate = spare_inventory_rates[asset_type]

        required_spares = math.ceil(
            quantity * spare_rate
        )

        generate_spare_assets(
            facility_id,
            asset_type,
            required_spares
        )

        expected_spares += required_spares


# =====================================
# IT Asset Equipment Catalog
# =====================================
equipment_catalog = {
    "Laptop": [
        {
            "Manufacturer": "Dell",
            "Model": "Latitude 5450",
            "Purchase_Cost": 1200,
            "Warranty_Years": 3
        },
        {
            "Manufacturer": "Lenovo",
            "Model": "ThinkPad T14",
            "Purchase_Cost": 1300,
            "Warranty_Years": 3
        }
    ],

    "Desktop": [
        {
            "Manufacturer": "Dell",
            "Model": "OptiPlex 7020",
            "Purchase_Cost": 850,
            "Warranty_Years": 3
        },
        {
            "Manufacturer": "HP",
            "Model": "EliteDesk 800 G6",
            "Purchase_Cost": 900,
            "Warranty_Years": 3
        }
    ],

    "Industrial Computer": [
        {
            "Manufacturer": "Advantech",
            "Model": "Industrial PC",
            "Purchase_Cost": 2500,
            "Warranty_Years": 3
        }
    ],

    "Barcode Scanner": [
        {
            "Manufacturer": "Zebra",
            "Model": "DS3608",
            "Purchase_Cost": 650,
            "Warranty_Years": 1
        }
    ],

    "Tablet": [
        {
            "Manufacturer": "Samsung",
            "Model": "Galaxy Tab Active 4 Pro",
            "Purchase_Cost": 750,
            "Warranty_Years": 1
        }
    ],  

    "Printer": [
        {
            "Manufacturer": "HP",
            "Model": "LaserJet Pro",
            "Purchase_Cost": 450,
            "Warranty_Years": 1
        }
    ], 

    "Server": [
        {
            "Manufacturer": "Dell",
            "Model": "PowerEdge R750",
            "Purchase_Cost": 8500,
            "Warranty_Years": 3
        }
    ], 

    "Network Switch": [
        {
            "Manufacturer": "Cisco",
            "Model": "Catalyst 9200",
            "Purchase_Cost": 3500,
            "Warranty_Years": 3
        }
    ],

    "Router": [
        {
            "Manufacturer": "Cisco",
            "Model": "ISR 4331",
            "Purchase_Cost": 2800,
            "Warranty_Years": 3
        }
    ],

    "Wireless Access Point": [
        {
            "Manufacturer": "Cisco",
            "Model": "Catalyst 9115",
            "Purchase_Cost": 850,
            "Warranty_Years": 3
        }
    ],

    "Firewall": [
        {
            "Manufacturer": "Fortinet",
            "Model": "FortiGate 100F",
            "Purchase_Cost": 4000,
            "Warranty_Years": 3
        }
    ],

    "UPS": [
        {
            "Manufacturer": "APC",
            "Model": "Smart-UPS 1500",
            "Purchase_Cost": 900,
            "Warranty_Years": 1
        }
    ]
}

# =====================================
# Enrich IT Asset Records
# =====================================

def enrich_assets():
    for asset in assets:
        asset_type = asset["Asset_Type"]
        selected_product = random.choice(
            equipment_catalog[asset_type]
        )
        purchase_date = fake.date_between(
        start_date=simulation_date - relativedelta(years=5),
        end_date=simulation_date
        )
        warranty_years = selected_product["Warranty_Years"]
        warranty_expiration = purchase_date + relativedelta(
        years=warranty_years
        )
        asset.update(selected_product)
        asset["Purchase_Date"] = purchase_date
        asset["Warranty_Expiration"] = warranty_expiration
enrich_assets()

# =====================================
# Convert All Assets to DataFrame
# =====================================

df_assets = pd.DataFrame(assets)

# Preserve integer IDs with missing values
df_assets["Employee_ID"] = df_assets["Employee_ID"].astype("Int64")
df_assets["Department_ID"] = df_assets["Department_ID"].astype("Int64")

# Separate asset assignment types
individual_assets = df_assets[
    df_assets["Assignment_Type"] == "Individual"
]

shared_assets = df_assets[
    df_assets["Assignment_Type"] == "Shared"
]

infrastructure_assets = df_assets[
    df_assets["Assignment_Type"] == "Infrastructure"
]

unassigned_assets = df_assets[
    df_assets["Assignment_Type"] == "Unassigned"
]


# =====================================
# General Asset Validation
# =====================================

print("\n--- General Asset Validation ---")

print("Total assets:", len(df_assets))

print("Unique asset IDs:",
      df_assets["Asset_ID"].is_unique)

print("Unique asset tags:",
      df_assets["Asset_Tag"].is_unique)

print("Unique serial numbers:",
      df_assets["Serial_Number"].is_unique)

print("Valid facility IDs:",
      df_assets["Facility_ID"].isin(
          df_facilities["Facility_ID"]
      ).all())

print("All assets classified:",
      len(df_assets) == (
          len(individual_assets) +
          len(shared_assets) +
          len(infrastructure_assets) +
          len(unassigned_assets)
      ))

print("\n--- Asset Financial Validation ---")

print("All assets have manufacturers:",
      df_assets["Manufacturer"].notna().all())

print("All assets have models:",
      df_assets["Model"].notna().all())

print("Valid purchase costs:",
      (df_assets["Purchase_Cost"] > 0).all())

print("Valid purchase dates:",
      (df_assets["Purchase_Date"] <= simulation_date).all())

print("Valid warranty dates:",
      (
          df_assets["Warranty_Expiration"] >
          df_assets["Purchase_Date"]
      ).all())

print("Total IT asset acquisition cost:",
      f'${df_assets["Purchase_Cost"].sum():,.2f}')

# =====================================
# Individual Asset Validation
# =====================================

print("\n--- Individual Asset Validation ---")

print("Total individual assets:",
      len(individual_assets))

print("Assigned to active employees:",
      individual_assets["Employee_ID"].isin(
          active_employees["Employee_ID"]
      ).all())

print("Assigned to eligible departments:",
      (~individual_assets["Department_ID"]
       .isin([5, 8])).all())

print("One primary computer per employee:",
      individual_assets["Employee_ID"].is_unique)

print("All eligible employees received a computer:",
      set(individual_assets["Employee_ID"]) ==
      set(eligible_employees["Employee_ID"]))


# =====================================
# Shared Asset Validation
# =====================================

print("\n--- Shared Asset Validation ---")

print("Total shared assets:",
      len(shared_assets))

print("Shared assets exist:",
      not shared_assets.empty)

print("Shared assets have no assigned employee:",
      shared_assets["Employee_ID"].isna().all())

print("Shared assets have valid departments:",
      shared_assets["Department_ID"].isin(
          df_departments["Department_ID"]
      ).all())

print("Active manufacturing employees:",
      manufacturing_count)

print("Expected industrial computers:",
      industrial_computers)

print("Correct number of industrial computers:",
      len(shared_assets[
          (shared_assets["Asset_Type"] ==
           "Industrial Computer") &
          (shared_assets["Department_ID"] == 5)
      ]) == industrial_computers)


# =====================================
# Infrastructure Asset Validation
# =====================================

print("\n--- Infrastructure Asset Validation ---")

print("Total infrastructure assets:",
      len(infrastructure_assets))

print("Infrastructure assets have no employee:",
      infrastructure_assets["Employee_ID"].isna().all())

print("Infrastructure assets have no department:",
      infrastructure_assets["Department_ID"].isna().all())

print("Infrastructure assets have valid facilities:",
      infrastructure_assets["Facility_ID"].isin(
          df_facilities["Facility_ID"]
      ).all())

# Dynamically calculate expected infrastructure
expected_infrastructure = sum(
    sum(infrastructure_requirements[facility_type].values())
    for facility_type in df_facilities["Facility_Type"]
)

print("Expected infrastructure assets:",
      expected_infrastructure)

print("Correct infrastructure quantity:",
      len(infrastructure_assets) ==
      expected_infrastructure)


# =====================================
# Spare Inventory Validation
# =====================================

print("\n--- Spare Inventory Validation ---")

print("Total spare assets:",
      len(unassigned_assets))

print("Spare assets have no assigned employee:",
      unassigned_assets["Employee_ID"].isna().all())

print("Spare assets have no assigned department:",
      unassigned_assets["Department_ID"].isna().all())

print("Spare assets have valid facilities:",
      unassigned_assets["Facility_ID"].isin(
          df_facilities["Facility_ID"]
      ).all())

print("Spare assets are available:",
      (unassigned_assets["Asset_Status"] ==
       "Available").all())

print("Expected spare inventory:",
      expected_spares)

print("Correct spare inventory quantity:",
      len(unassigned_assets) == expected_spares)


# =====================================
# Display Final Asset Results
# =====================================
print("\n--- Final Asset Inventory ---")

print("Asset Assignment Distribution:")
print(df_assets["Assignment_Type"].value_counts())

print("\nAsset Type Distribution:")
print(df_assets["Asset_Type"].value_counts())

print("\nShared Equipment by Department:")
print(shared_assets.groupby(
    ["Department_ID", "Asset_Type"]
).size())

print("\nInfrastructure Equipment by Facility:")
print(infrastructure_assets.groupby(
    ["Facility_ID", "Asset_Type"]
).size())

print("\nSpare Inventory by Facility:")
print(unassigned_assets.groupby(
    ["Facility_ID", "Asset_Type"]
).size())

print("\nIT Equipment Cost by Facility:")

print(df_assets.groupby(
    "Facility_ID"
)["Purchase_Cost"].sum())

# =====================================
# Export IT Assets Dataset
# =====================================
df_assets.to_csv(
    output_dir / "assets.csv",
    index=False
)

print("\nAssets dataset successfully generated!")