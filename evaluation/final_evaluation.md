# Final AI Evaluation

## Evaluation Objective

The purpose of this evaluation was to determine how accurately AI models explain scientific exoplanet data and whether improved prompting and Python-based scientific calculations can improve the quality of their explanations.

## Experimental Setup

Three experimental conditions were evaluated:

1. Original Gemini 2.5 Flash
2. Gemini 2.5 Flash with improved prompting and scientific preprocessing
3. GPT-OSS 120B with improved prompting and scientific preprocessing

Each experiment used the same 10 exoplanets and NASA measurements. A total of 30 AI explanations were generated.

## Evaluation Method

A rubric-based evaluation was used to assess each explanation. Each criterion received either 1 point if the requirement was met or 0 points if it was not met.

| Criterion | Description |
|---|---|
| Introduction | Provides an accurate introduction to the planet. |
| Size | Correctly explains the planet's size compared to Earth. |
| Orbital Period | Correctly explains the length of the planet's year. |
| Equilibrium Temperature | Correctly explains the estimated temperature and its meaning. |
| Stellar Flux | Correctly explains the energy received from the host star. |
| Habitability | Discusses potential habitability without making unsupported conclusions. |
| Scientific Grounding | Uses the supplied NASA data and valid scientific calculations. |
| Clarity | Presents information in simple and understandable language. |

Each explanation could receive a maximum of 8 points. Each experimental condition could receive a maximum of 80 points.

The explanations were assessed through an AI-assisted rubric-based review. Python was used to calculate reference measurements, verify the datasets, calculate evaluation scores and generate charts.

## Data Verification

The verify_dataset.py script confirmed that all three experiments used identical NASA measurements for the same 10 planets.

The verify_measurements.py script independently calculated numerical reference values, including:

- Radius differences compared to Earth
- Kelvin to Celsius conversions
- Orbital periods in Earth years
- Stellar flux percentages
- Parsecs to light-years conversions

These reference values were saved in verified_measurements.csv and used to check numerical statements in the AI explanations.

The verification scripts support the evaluation but do not automatically grade the generated explanations.

## Evaluation Results

| Experiment | Score | Percentage |
|---|---:|---:|
| Original Gemini | 66/80 | 82.50% |
| Improved Gemini | 77/80 | 96.25% |
| GPT-OSS 120B | 63/80 | 78.75% |

The improved Gemini approach achieved the highest overall rubric score, with an improvement of 13.75 percentage points compared to the original Gemini approach.

![Overall Model Comparison](model_comparison.png)

## Performance by Criterion

![Performance by Criterion](criteria_comparison.png)

The improved Gemini approach received higher scores in scientific grounding and habitability compared to the original Gemini approach.

GPT-OSS performed better in the habitability category under the assigned rubric, although its overall score was lower.

## Performance by Planet

![Performance by Planet](planet_comparison.png)

The largest improvements between the original and improved Gemini explanations were observed for HD 189733 b and Kepler-16 b. Both improved from 5 out of 8 points to 8 out of 8 points.

## Examples of Identified Errors

### Kepler-16 b: Incorrect Distance

The original Gemini explanation stated that Kepler-16 b was approximately 75 light-years away.

The NASA dataset provided a distance of 75.0852 parsecs, which is approximately 244.89 light-years.

The improved Gemini explanation correctly stated approximately 245 light-years.

### HD 189733 b: Unsupported Scientific Assumption

The original Gemini explanation stated that the planet orbited much closer to its host star than Earth orbits the Sun.

However, orbital distance was not included in the supplied dataset. The improved explanation avoided this unsupported assumption.

### 55 Cnc e: Incorrect Stellar Flux Conversion

GPT-OSS stated that the planet received approximately 2.66 million percent of Earth's stellar energy.

The correct percentage calculated using Python was 265,783.22%.

This demonstrates that AI models can introduce mathematical errors even when provided with correct scientific measurements.

## Evaluation Limitations

The evaluation was limited to 10 exoplanets and one successful explanation per planet under each experimental condition.

Some criteria, particularly habitability and clarity, involve subjective judgment. The scores were assigned with AI assistance and were not independently validated by an astronomy expert.

Improved prompting and scientific preprocessing were introduced together, so their individual effects were not measured separately.

Some explanations also converted distances into light-years despite instructions to preserve parsecs. Correct conversions were not treated as scientific errors, but they demonstrate limitations in following prompt instructions.

The reported percentages represent rubric-based evaluation scores rather than absolute scientific accuracy.

## Conclusion

The results suggest that combining improved prompting with Python-based scientific preprocessing can improve the quality of AI-generated exoplanet explanations.

However, AI-generated scientific information still requires verification. Providing reliable scientific data, checking numerical calculations and communicating uncertainty are important for developing trustworthy educational AI applications.
