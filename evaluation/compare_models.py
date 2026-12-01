import csv
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

FOLDER = Path(__file__).resolve().parent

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

# Evaluation files
experiments = {
    "Original Gemini": "evaluation_results.csv",
    "Improved Gemini": "preprocessed_evaluation_results.csv",
    "GPT-OSS 120B": "groq_evaluation_results.csv"
}

colors = ["#8274C9", "#4FA3A5", "#E6A157"]

# Load completed evaluation results
results = {}

for name, filename in experiments.items():
    with open(FOLDER / filename, encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    results[name] = {
        row["Planet"]: row
        for row in rows
        if all(row.get(c, "").strip() in ("0", "1")
               for c in criteria)
    }

# Compare only planets evaluated in all three experiments
common_planets = [
    planet for planet in results["Original Gemini"]
    if all(planet in data for data in results.values())
]

if not common_planets:
    raise ValueError("No matching evaluated planets found.")

count = len(common_planets)

status = "Final" if count == 10 else "Preliminary"

print(f"{status} comparison using {count}/10 matching planets.\n")


# Chart 1: Overall evaluation scores
names = list(experiments.keys())

averages = [
    sum(
        sum(int(results[name][planet][c]) for c in criteria)
        for planet in common_planets
    ) / (count * 8) * 100
    for name in names
]

fig, ax = plt.subplots(figsize=(9, 6))

bars = ax.bar(names, averages, color=colors, width=0.55)

ax.set_title(
    f"{status} AI Evaluation Comparison ({count} Planets)"
)
ax.set_ylabel("Evaluation Score (%)")
ax.set_ylim(0, 115)
ax.set_yticks(range(0, 101, 20))

ax.bar_label(
    bars,
    labels=[f"{value:.2f}%" for value in averages],
    padding=5
)

plt.tight_layout()
plt.savefig(FOLDER / "model_comparison.png", dpi=300)
plt.close()


# Chart 2: Performance by evaluation criterion
positions = np.arange(len(criteria))
width = 0.25

fig, ax = plt.subplots(figsize=(12, 7))

for index, name in enumerate(names):

    percentages = [
        sum(
            int(results[name][planet][criterion])
            for planet in common_planets
        ) / count * 100
        for criterion in criteria
    ]

    ax.barh(
        positions + (index - 1) * width,
        percentages,
        height=width,
        label=name,
        color=colors[index]
    )

ax.set_yticks(positions)
ax.set_yticklabels(criteria)
ax.set_xlabel("Percentage (%)")
ax.set_xlim(0, 110)
ax.set_title(
    f"{status} Performance by Criterion ({count} Planets)"
)
ax.invert_yaxis()

ax.legend(
    loc="upper center",
    bbox_to_anchor=(0.5, -0.12),
    ncol=3
)

plt.tight_layout()
plt.savefig(FOLDER / "criteria_comparison.png", dpi=300)
plt.close()


# Chart 3: Individual planet scores
positions = np.arange(count)

fig, ax = plt.subplots(figsize=(12, 8))

for index, name in enumerate(names):

    scores = [
        sum(int(results[name][planet][c]) for c in criteria)
        for planet in common_planets
    ]

    ax.barh(
        positions + (index - 1) * width,
        scores,
        height=width,
        label=name,
        color=colors[index]
    )

ax.set_yticks(positions)
ax.set_yticklabels(common_planets)
ax.set_xlabel("Score out of 8")
ax.set_xlim(0, 9)
ax.set_xticks(range(9))
ax.set_title(f"{status} Scores by Planet")
ax.invert_yaxis()

ax.legend(
    loc="upper center",
    bbox_to_anchor=(0.5, -0.12),
    ncol=3
)

plt.tight_layout()
plt.savefig(FOLDER / "planet_comparison.png", dpi=300)
plt.close()


# Print evaluation summary
print("Evaluation Summary:")

for name, average in zip(names, averages):
    print(f"{name}: {average:.2f}%")

print("\nAll three comparison charts created successfully.")
