import sys
import json
import time
from pathlib import Path
from datetime import datetime

# Allow imports from the backend folder

BASE_FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_FOLDER / "backend"))

from groq_ai import explain_planet, MODEL_NAME

INPUT_FILE = BASE_FOLDER / "evaluation" / "generated_explanations.json"
OUTPUT_FILE = BASE_FOLDER / "evaluation" / "groq_explanations.json"

# Use NASA data from the original evaluation

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    original_results = json.load(file)

planets = [result["nasa_data"] for result in original_results]

if len(planets) != 10 or len({p["pl_name"] for p in planets}) != 10:
    raise ValueError("Expected 10 unique planets from the original evaluation.")

# Load previously saved Groq results

if OUTPUT_FILE.exists():
    with open(OUTPUT_FILE, "r", encoding="utf-8") as file:
        results = json.load(file)
else:
    results = []


# Group results by planet name

saved_results = {
    result["planet_name"]: result
    for result in results
}

print(f"Model: {MODEL_NAME}")
print(f"Evaluating {len(planets)} planets.\n")

for index, planet in enumerate(planets, start=1):
    name = planet["pl_name"]


    # Skip completed explanations

    if name in saved_results and saved_results[name]["status"] == "success":
        print(f"[{index}/{len(planets)}] {name}: Already completed")
        continue

    print(f"[{index}/{len(planets)}] Generating explanation for {name}...")

    result = {
        "planet_name": name,
        "model": MODEL_NAME,
        "generated_at": datetime.now().isoformat(),
        "nasa_data": planet
    }

    quota_exceeded = False

    try:
        result["explanation"] = explain_planet(planet)
        result["status"] = "success"

        print("Success\n")

    except Exception as error:
        result["explanation"] = None
        result["status"] = "failed"
        result["error"] = str(error)

        print(f"Failed: {error}\n")

        if "429" in str(error) or "rate_limit" in str(error).lower():
            quota_exceeded = True

    # Update the saved result
    saved_results[name] = result

    results = [
        saved_results[p["pl_name"]]
        for p in planets
        if p["pl_name"] in saved_results
    ]


    # Save progress after each explanation

    temp_file = OUTPUT_FILE.with_suffix(".tmp")

    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    temp_file.replace(OUTPUT_FILE)


    # Stop if the API rate limit is reached
    if quota_exceeded:
        print("API rate limit reached. Progress saved.")
        print("Run this script again later.")
        break


    # Wait between API requests

    if index < len(planets):
        time.sleep(5)


# Count successful, failed and pending explanations

successful = sum(
    result["status"] == "success"
    for result in saved_results.values()
)

failed = sum(
    result["status"] == "failed"
    for result in saved_results.values()
)

pending = len(planets) - successful - failed

print("\nEvaluation summary:")
print(f"Successful: {successful}/{len(planets)}")
print(f"Failed: {failed}")
print(f"Pending: {pending}")
print(f"Results saved to: {OUTPUT_FILE}")