import json
import csv
from pathlib import Path

BASE_FOLDER = Path(__file__).resolve().parent

INPUT_FILE = BASE_FOLDER / "generated_explanations.json"
OUTPUT_FILE = BASE_FOLDER / "verified_measurements.csv"


# Load the original NASA data

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    results = json.load(file)

rows = []

for result in results:
    planet = result["nasa_data"]

    radius = planet["pl_rade"]
    temperature = planet["pl_eqt"]
    orbital_period = planet["pl_orbper"]
    stellar_flux = planet["pl_insol"]
    distance = planet["sy_dist"]


    # Calculate and store planet measurements

    rows.append({
        "Planet": planet["pl_name"],
        "Radius (Earth radii)": radius,
        "Radius difference (%)": round((radius - 1) * 100, 2),
        "Temperature (K)": temperature,
        "Temperature (C)": round(temperature - 273.15, 2),
        "Orbital period (days)": orbital_period,
        "Orbital period (years)": round(orbital_period / 365.25, 4),
        "Stellar flux": stellar_flux,
        "Stellar flux (%)": round(stellar_flux * 100, 2),
        "Distance (parsecs)": distance,
        "Distance (light-years)": round(distance * 3.26156, 2)
    })



# Save the calculated measurements to a CSV file

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Calculated measurements for {len(rows)} planets.")
print(f"Results saved to: {OUTPUT_FILE}")