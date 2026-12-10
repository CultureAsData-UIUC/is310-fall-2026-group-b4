
import json
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate project files
folder = Path(__file__).parent

json_file = folder / "basketball_data.json"
csv_file = folder / "source_tracker.csv"

# Load data
with open(json_file, "r", encoding="utf-8") as file:
    json_data = json.load(file)

json_df = pd.DataFrame(json_data)
csv_df = pd.read_csv(csv_file, skipinitialspace=True)

print("\n========== WNBA DATA AUDIT ==========")

# 1. Record counts
print("\n1. RECORD COUNTS")
print("JSON records:", len(json_df))
print("CSV records:", len(csv_df))

# 2. Duplicate checks
print("\n2. DUPLICATE CHECKS")
print("Duplicate JSON IDs:", json_df["source_id"].duplicated().sum())
print("Duplicate CSV IDs:", csv_df["source_id"].duplicated().sum())
print("Duplicate CSV URLs:", csv_df["source_url"].duplicated().sum())

# 3. Compare source IDs
json_ids = set(json_df["source_id"].dropna())
csv_ids = set(csv_df["source_id"].dropna())

print("\n3. SOURCE ID COMPARISON")
print("IDs missing from CSV:", sorted(json_ids - csv_ids))
print("IDs missing from JSON:", sorted(csv_ids - json_ids))

# 4. Compare titles and URLs
comparison = json_df.merge(
    csv_df,
    on="source_id",
    how="outer",
    suffixes=("_json", "_csv"),
    indicator=True
)

print("\n4. TITLE AND URL COMPARISON")
for column in ["source_title", "source_url"]:
    differences = comparison[
        comparison[f"{column}_json"] != comparison[f"{column}_csv"]
    ]
    print(f"{column} mismatches:", len(differences))

# 5. Missing values
print("\n5. MISSING VALUES IN CSV")
print(csv_df.isnull().sum())

# 6. Sources by category
print("\n6. SOURCES BY CATEGORY")
category_counts = csv_df["issue_category"].value_counts()
print(category_counts)

# 7. Sources by confirmed event year
print("\n7. SOURCES BY YEAR")

csv_df["event_year"] = pd.to_datetime(
    csv_df["event_date"], errors="coerce"
).dt.year

year_counts = csv_df["event_year"].value_counts().sort_index()
print(year_counts)

print(
    "Sources with unconfirmed event dates:",
    csv_df["event_year"].isna().sum()
)

# 8. Create category chart
plt.figure(figsize=(10, 6))
category_counts.plot(kind="bar")
plt.title("WNBA Sources by Issue Category")
plt.xlabel("Issue Category")
plt.ylabel("Number of Sources")
plt.xticks(rotation=35, ha="right")
plt.tight_layout()
plt.savefig(folder / "sources_by_category.png")
plt.close()

# 9. Create year chart
plt.figure(figsize=(8, 5))
year_counts.plot(kind="bar")
plt.title("WNBA Sources by Confirmed Event Year")
plt.xlabel("Year")
plt.ylabel("Number of Sources")
plt.tight_layout()
plt.savefig(folder / "sources_by_year.png")
plt.close()

print("\nAudit complete!")
print("Charts saved in your project folder.")
