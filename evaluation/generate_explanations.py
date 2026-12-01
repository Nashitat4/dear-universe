import sys
import json
import time
from pathlib import Path
from datetime import datetime

# Allow imports from the backend folder
BASE_FOLDER = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_FOLDER / "backend"))

from data_processing import get_planets
from gemini_ai import explain_planet, MODEL_NAME

OUTPUT_FILE = BASE_FOLDER / "evaluation" / "preprocessed_explanations.json"

# Load previously saved results
if OUTPUT_FILE.exists():
    with open(OUTPUT_FILE, "r", encoding="utf-8") as file:
        results = json.load(file)
else:
    results = []

# Use the same NASA data from the original evaluation
INPUT_FILE = BASE_FOLDER / "evaluation" / "generated_explanations.json"

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    original_results = json.load(file)

planets = [result["nasa_data"] for result in original_results]

if len(planets) != 10 or len({p["pl_name"] for p in planets}) != 10:
    raise ValueError("Expected 10 unique planets.")

# Organize existing results by planet name
saved_results = {
    result["planet_name"]: result
    for result in results
}

print(f"Evaluating {len(planets)} planets.\n")

for index, planet in enumerate(planets, start=1):
    name = planet["pl_name"]

    # Skip previously successful explanations
    if name in saved_results:
        if saved_results[name]["status"] == "success":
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

        # Stop if the API quota has been reached
        if "429" in str(error) or "RESOURCE_EXHAUSTED" in str(error):
            quota_exceeded = True

    # Update the result for this planet
    saved_results[name] = result

    # Save all existing results without losing previous progress
    results = [
        saved_results[p["pl_name"]]
        for p in planets
        if p["pl_name"] in saved_results
    ]

    # Save safely using a temporary file
    temp_file = OUTPUT_FILE.with_suffix(".tmp")

    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, ensure_ascii=False)

    temp_file.replace(OUTPUT_FILE)

    if quota_exceeded:
        print("API quota reached. Progress saved.")
        print("Run this script again after the quota resets.")
        break

    # Reduce the chance of API rate limit errors
    if index < len(planets):
        time.sleep(5)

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