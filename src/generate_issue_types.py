import pandas as pd
from pathlib import Path

# =====================================
# Generate IT Issue Types Dataset
# =====================================
issue_types = [
    (1, "Computer won't power on", "Hardware",
     "Hardware Support", 2, 60, True),
    (2, "Monitor not displaying", "Hardware",
     "Hardware Support", 1, 20, True),
    (3, "Printer paper jam", "Hardware",
     "Hardware Support", 1, 15, True),
    (4, "Barcode scanner connectivity", "Hardware",
     "Hardware Support", 1, 30, True),
    (5, "Industrial computer failure", "Hardware",
     "Hardware Support", 2, 120, True),
    (6, "Software installation request", "Software",
     "Software Support", 1, 30, True),
    (7, "Application crashing", "Software",
     "Software Support", 2, 60, True),
    (8, "Windows update failure", "Software",
     "Software Support", 2, 60, True),
    (9, "Microsoft Office activation", "Software",
     "Software Support", 1, 30, True),
    (10, "Operating system failure", "Software",
     "Software Support", 2, 120, True),
    (11, "Wi-Fi connectivity issue", "Network",
     "Network Support", 1, 30, False),
    (12, "VPN connection failure", "Network",
     "Network Support", 2, 45, False),
    (13, "Network switch failure", "Network",
     "Network Support", 3, 120, True),
    (14, "Slow network connection", "Network",
     "Network Support", 2, 60, False),
    (15, "Facility network outage", "Network",
     "Network Support", 3, 180, False),
    (16, "SAP access request", "ERP",
     "ERP Support", 1, 30, False),
    (17, "Purchase order processing error", "ERP",
     "ERP Support", 2, 60, False),
    (18, "Inventory transaction error", "ERP",
     "ERP Support", 2, 60, False),
    (19, "Invoice processing error", "ERP",
     "ERP Support", 2, 90, False),
    (20, "SAP configuration error", "ERP",
     "ERP Support", 3, 180, False),
    (21, "Suspicious email report", "Security",
     "Cybersecurity", 1, 20, False),
    (22, "Suspected malware infection", "Security",
     "Cybersecurity", 2, 90, True),
    (23, "Unauthorized account access", "Security",
     "Cybersecurity", 3, 120, False),
    (24, "Endpoint security failure", "Security",
     "Cybersecurity", 2, 60, True),
    (25, "Suspected data breach", "Security",
     "Cybersecurity", 3, 240, False),
    (26, "Password reset", "Infrastructure",
     "Systems Admin", 1, 15, False),
    (27, "Account locked", "Infrastructure",
     "Systems Admin", 1, 15, False),
    (28, "Server failure", "Infrastructure",
     "Systems Admin", 3, 180, True),
    (29, "File permission request","Infrastructure",
     "Systems Admin", 2, 30, False),
    (30, "Backup failure", "Infrastructure",
     "Systems Admin", 3, 120, False)
]
columns = [
    "Issue_Type_ID",
    "Issue_Name",
    "Category",
    "Required_Specialization",
    "Required_Support_Tier",
    "Estimated_Resolution_Minutes",
    "Asset_Required"
]

df_issue_types = pd.DataFrame(
    issue_types,
    columns=columns
)
print(df_issue_types)

output_dir = (
    Path(__file__).resolve().parent.parent
    / "data" / "raw"
)

df_technicians = pd.read_csv(
    output_dir / "technicians.csv"
)

# =====================================
# IT Issue Types Dataset Validation
# =====================================
print("\n--- Issue Types Validation ---")

print("Total issue types:", len(df_issue_types))

print("Unique issue type IDs:",
      df_issue_types["Issue_Type_ID"].is_unique)

print("Unique issue names:",
      df_issue_types["Issue_Name"].is_unique)

print("Valid support tiers:",
      df_issue_types["Required_Support_Tier"]
      .isin([1, 2, 3]).all())

print("Valid resolution estimates:",
      (df_issue_types["Estimated_Resolution_Minutes"]
       > 0).all())

missing_specializations = set(
    df_issue_types["Required_Specialization"]
) - set(
    df_technicians["Specialization"]
)

print("All specializations have technicians:",
      not missing_specializations)

if missing_specializations:
    print("Missing specializations:",
          missing_specializations)
else:
    print("All required specializations are available.")

print("Complete issue catalog:",
      len(df_issue_types) == 30)

df_issue_types.to_csv(
    output_dir / "issue_types.csv",
    index=False
)

print("\nIssue types dataset successfully generated!")
