import json
from pathlib import Path

FOLDER = Path(__file__).resolve().parent

files = [
    "generated_explanations.json",
    "preprocessed_explanations.json",
    "groq_explanations.json"
]

# Load NASA data from each experiment

datasets = {}

for filename in files:
    with open(FOLDER / filename, "r", encoding="utf-8") as file:
        results = json.load(file)

    datasets[filename] = {
        result["planet_name"]: result["nasa_data"]
        for result in results
    }

    print(f"{filename}: {len(results)} explanations")


# Use the original dataset for comparison

original = datasets[files[0]]



# Check if all experiments used the same NASA data

for filename in files[1:]:
    if datasets[filename] == original:
        print(f"PASS: {filename} uses identical NASA data.")
    else:
        print(f"FAIL: {filename} contains different NASA data.")