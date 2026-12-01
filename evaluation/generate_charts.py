import csv
from pathlib import Path
import matplotlib.pyplot as plt

FOLDER = Path(__file__).resolve().parent

# Read evaluation results
with open(FOLDER / "evaluation_results.csv",
          encoding="utf-8") as file:
    results = list(csv.DictReader(file))

# Chart 1: Scores by planet
planets = [row["Planet"] for row in results]
scores = [int(row["Total"]) for row in results]

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(planets, scores, color="#8274C9")

ax.set_title("AI Evaluation Scores by Planet")
ax.set_xlabel("Score out of 8")
ax.set_xlim(0, 9)
ax.set_xticks(range(9))
ax.invert_yaxis()
ax.bar_label(bars, padding=4)

plt.tight_layout()
plt.savefig(FOLDER / "planet_scores.png", dpi=300)
plt.close()

# Chart 2: Performance by criterion
criteria = [
    "Introduction",
    "Size",
    "Orbital Period",
    "Equilibrium Temperature",
    "Stellar Flux",
    "Habitability",
    "Scientific Grounding",
    "Clarity"
]

percentages = [
    sum(int(row[criterion]) for row in results)
    / len(results) * 100
    for criterion in criteria
]

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.barh(criteria, percentages, color="#8274C9")

ax.set_title("AI Performance by Evaluation Criterion")
ax.set_xlabel("Percentage (%)")
ax.set_xlim(0, 115)
ax.set_xticks(range(0, 101, 20))
ax.invert_yaxis()

ax.bar_label(
    bars,
    labels=[f"{value:.0f}%" for value in percentages],
    padding=4
)

plt.tight_layout()
plt.savefig(FOLDER / "criteria_scores.png", dpi=300)
plt.close()

print("Both evaluation charts created successfully.")