
import pandas as pd
from pathlib import Path

# Locate the comparison dataset folder
project_folder = Path(__file__).parent
data_folder = project_folder

# Load the 2023, 2024, and 2025 files
files = [
    data_folder / "player_season_stats_2023.csv",
    data_folder / "player_season_stats_2024.csv",
    data_folder / "player_season_stats_2025.csv"
]

datasets = []

for file in files:
    if not file.exists():
        raise FileNotFoundError(f"Missing file: {file}")

    df = pd.read_csv(file)
    datasets.append(df)
    print(f"\nLoaded: {file.name}")
    print(f"Records: {len(df)}")

# Combine all three seasons
combined = pd.concat(datasets, ignore_index=True)

# Save combined dataset
combined.to_csv(
    data_folder / "wnba_player_season_stats_2023_2025.csv",
    index=False
)

print("\n--- DATASET OVERVIEW ---")
print("Total records:", len(combined))
print("Total columns:", len(combined.columns))
print("Columns:", combined.columns.tolist())

# Examine season distribution
if "season" in combined.columns:
    print("\n--- RECORDS BY SEASON ---")
    print(combined["season"].value_counts().sort_index())

# Examine unique players and teams
if "athlete_id" in combined.columns:
    print("\nUnique players:", combined["athlete_id"].nunique())

if "team_id" in combined.columns:
    print("Unique teams:", combined["team_id"].nunique())

# Examine statistical categories
if "category" in combined.columns:
    print("\n--- STATISTICAL CATEGORIES ---")
    print(combined["category"].value_counts())

# Check missing values
print("\n--- MISSING VALUES ---")
print(combined.isnull().sum().sort_values(ascending=False))

# Check duplicate rows
print("\nDuplicate rows:", combined.duplicated().sum())

print("\nComparison dataset audit complete!")
