
# Dear Universe

AI-Powered Exoplanet Habitability Explorer

## Project Overview

Dear Universe is an interactive web application that helps users explore planets outside our solar system using NASA data and artificial intelligence.

The goal of this project is to make scientific information about exoplanets easier to understand, especially for people without an astronomy background.

## Project Presentation

[Watch the Full Project Presentation on YouTube](https://youtu.be/SERzTDtkkWs)

## Application Demonstration

[Watch the Dear Universe Application Demo on YouTube](https://youtu.be/RGA5AkaYrx4)

## Features

- Explore 10 different exoplanets.
- View scientific measurements from NASA.
- Generate planet explanations using Gemini AI.
- Compare the scientific properties of two planets.
- Learn the meaning of scientific measurements.
- Explore animated planets and a space-themed interface.
- Access saved AI explanations when live generation is unavailable.
- Display error messages and retry options.

## Data Source

The application retrieves scientific data from the NASA Exoplanet Archive using its TAP API.

The following information is collected for each planet:

- Planet name
- Host star
- Planet radius
- Equilibrium temperature
- Orbital period
- Stellar flux
- Distance from our solar system

NASA Exoplanet Archive:
https://exoplanetarchive.ipac.caltech.edu/

## Selected Exoplanets

- Kepler-186 f
- TRAPPIST-1 e
- LHS 1140 b
- HD 189733 b
- 55 Cnc e
- Kepler-16 b
- WASP-12 b
- KELT-9 b
- WASP-76 b
- GJ 1214 b

These planets were selected to represent different sizes, temperatures, orbital periods and environmental conditions.

## Tools and Technologies

- Python
- Flask
- HTML, CSS and JavaScript
- NASA Exoplanet Archive API
- Gemini 2.5 Flash
- GPT-OSS 120B through Groq
- Matplotlib
- NumPy
- JSON and CSV

## How It Works

1. The backend retrieves planetary data from NASA.
2. The frontend displays the planetary measurements.
3. Python performs scientific calculations and unit conversions.
4. Scientific data and calculated values are sent to Gemini using a structured prompt.
5. Gemini generates an explanation in simple English.
6. The explanation is displayed on the planet's individual page.
7. If live generation is unavailable, the application attempts to display a saved explanation.

## AI Evaluation

I evaluated 30 AI-generated explanations across three experiments using the same NASA measurements for 10 planets.

The evaluation rubric includes eight criteria:

1. Introduction accuracy
2. Planet radius comparison
3. Orbital period
4. Equilibrium temperature
5. Stellar flux
6. Habitability and uncertainty
7. Scientific grounding
8. Clarity and simplicity

Each criterion received 1 point if the requirement was met and 0 if it was not. Each explanation could receive a maximum of 8 points, giving each experiment a maximum of 80 points.

The explanations were manually evaluated using the rubric and Python-generated reference values.

### Evaluation Results

| Experiment | Score | Percentage |
|---|---:|---:|
| Original Gemini | 66/80 | 82.50% |
| Improved Gemini | 77/80 | 96.25% |
| GPT-OSS 120B | 63/80 | 78.75% |

Improved Gemini achieved the highest rubric score after introducing scientific calculations and clearer prompt instructions. However, some scientific errors remained.

Gemini is used in the web application. GPT-OSS 120B is used only for evaluation.

Generated explanations, evaluation scores, scripts and charts are available in the evaluation folder. Further details are provided in the final project report.

## Project Structure

- backend/ : Flask server, NASA data retrieval, AI integration and scientific calculations.
- frontend/ : Website interface, styling, JavaScript and planet images.
- evaluation/ : Generated explanations, evaluation scores, scripts and charts.
- requirements.txt : Required Python libraries.
- .env.example : Example API key configuration.
- .gitignore : Files excluded from GitHub.
- README.md : Project information and setup instructions.

## Installation and Setup

The following instructions are for Windows using PowerShell.

### 1. Clone the repository

```powershell
git clone https://github.com/Nashitat4/dear-universe.git
cd dear-universe
git checkout nashitat
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the virtual environment again.

### 3. Install the required libraries

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure API keys

Create a .env file in the main project folder using .env.example as a reference.

```text
GEMINI_API_KEY=your_gemini_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

A Gemini API key is required for live AI explanations.

A Groq API key is only required for generating GPT-OSS explanations for evaluation.

API keys can be obtained from:

- Google AI Studio: https://aistudio.google.com/
- Groq Console: https://console.groq.com/

Do not upload or share your .env file.

### 5. Run the application

```powershell
python backend/app.py
```

Open the following address in your browser:

http://127.0.0.1:5000

## Running the Evaluation

Generate improved Gemini explanations:

```powershell
python evaluation/generate_explanations.py
```

Generate GPT-OSS 120B explanations:

```powershell
python evaluation/generate_groq_explanations.py
```

Generate evaluation charts:

```powershell
python evaluation/generate_charts.py
```

Generate model comparison charts:

```powershell
python evaluation/compare_models.py
```

Previously completed explanations are preserved by the generation scripts. Evaluation scores are assigned manually using the eight-point rubric.

## Limitations

- The application focuses on 10 selected exoplanets.
- Some scientific measurements may be unavailable.
- AI-generated explanations may contain errors.
- Equilibrium temperature is an estimate, not a confirmed surface temperature.
- The available measurements cannot confirm whether a planet supports life.
- Planet images are artistic illustrations, not actual photographs.
- Live AI explanations depend on API availability and usage limits.
- Manual evaluation scores may vary between evaluators.
- The effects of improved prompting and Python calculations were not evaluated separately.

## References and Acknowledgements

- NASA Exoplanet Archive: https://exoplanetarchive.ipac.caltech.edu/
- Google Gemini API: https://ai.google.dev/
- Groq API: https://console.groq.com/docs/
- OpenAI GPT-OSS: https://github.com/openai/gpt-oss
- Flask: https://flask.palletsprojects.com/
- Matplotlib: https://matplotlib.org/
- NumPy: https://numpy.org/

ChatGPT assisted with project planning, outlining and frontend UI design. AI-assisted frontend design was used with the professor's permission.

## Course Information

Nashitat Ahsan

CSI 4130 Final Project

Oakland University

Fall 2026
