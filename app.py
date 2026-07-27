import os
import json

from parser import read_resume
from scorer import calculate_score
from ranker import rank_candidates

jd_skills = [
    "Python",
    "SQL",
    "Django",
    "Git",
    "Communication"
]

folder = "resumes"

results = []

for file in os.listdir(folder):
    file_path = os.path.join(folder, file)
    
    # ADD: Check if it's a file, not a directory
    if not os.path.isfile(file_path):
        continue
    
    text = read_resume(file_path)
    
    # ADD: Check if text is not None before processing
    if text is None:
        continue

    score = calculate_score(jd_skills, text)

    name = text.split("\n")[0].replace("Name:", "").strip()

    results.append({
        "Name": name,
        "Resume": file,
        "Score": score
    })

ranked = rank_candidates(results)

print("\n===== Resume Screening Agent =====\n")

for candidate in ranked:
    print(candidate)

# REMOVE: Duplicate import json line from inside the with block
with open("output.json", "w") as file:
    json.dump(ranked, file, indent=4)

print("\nResults saved in output.json")