import pandas as pd
from collections import Counter
import ast

# Load dataset
df = pd.read_csv("gsearch_jobs.csv")

# Extract all skills
all_skills = []

for item in df["description_tokens"]:
    try:
        skills_list = ast.literal_eval(item)  # convert string to list
        all_skills.extend(skills_list)
    except:
        continue

# Clean skill names
cleaned_skills = []

for skill in all_skills:
    skill = skill.lower().strip()

    if skill == "power_bi":
        skill = "Power BI"
    elif skill == "sql":
        skill = "SQL"
    elif skill == "excel":
        skill = "Excel"
    elif skill == "python":
        skill = "Python"
    elif skill == "tableau":
        skill = "Tableau"
    elif skill == "r":
        skill = "R"
    elif skill == "sas":
        skill = "SAS"
    elif skill == "powerpoint":
        skill = "PowerPoint"
    elif skill == "word":
        skill = "Word"
    elif skill == "azure":
        skill = "Azure"

    cleaned_skills.append(skill)

# Count skills
skill_count = Counter(cleaned_skills)

# Get top 10 skills
top_skills = skill_count.most_common(10)

# Print results
print("\nTop 10 Skills (Cleaned):\n")

for skill, count in top_skills:
    print(f"{skill}: {count}")

# Save to 
# CSV (for Power BI later)
top_df = pd.DataFrame(top_skills, columns=["Skill", "Count"])
top_df.to_csv("top_skills.csv", index=False)

print("\nSaved as top_skills.csv")
# ================= LOCATION ANALYSIS (CLEANED) =================

# Clean location values
df["location"] = df["location"].astype(str).str.strip()

# Normalize common duplicates
df["location"] = df["location"].replace({
    "Anywhere ": "Anywhere",
    " Anywhere": "Anywhere",
    "United States ": "United States",
    " United States": "United States"
})

# Count top locations
location_count = df["location"].value_counts().head(10)

print("\nTop 10 Hiring Locations (Cleaned):\n")

for loc, count in location_count.items():
    print(f"{loc}: {count}")

# Save for dashboard
location_df = location_count.reset_index()
location_df.columns = ["Location", "Count"]

location_df.to_csv("top_locations.csv", index=False)

print("\nSaved as top_locations.csv")
