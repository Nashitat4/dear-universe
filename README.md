# Dear Universe

AI-Powered Exoplanet Habitability Explorer

## Project Overview

Dear Universe is an interactive web application that helps users explore planets outside our solar system using scientific data and artificial intelligence.

Scientific information about exoplanets can be difficult to understand without an astronomy background. This project uses NASA data and AI-generated explanations to make this information easier to understand.

The application also helps users understand what planetary measurements can tell us about potential habitability and what information is still unknown.

## Features

- Explore 10 different exoplanets.
- View scientific measurements from NASA.
- Generate planet explanations using Gemini AI.
- Compare the scientific properties of two planets.
- Learn about different scientific measurements.
- Explore animated planets and an interactive space-themed interface.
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

These planets were selected to represent different planetary sizes, temperatures, orbital periods and environmental conditions.

## Tools and Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- NASA Exoplanet Archive API
- Gemini 2.5 Flash
- GPT-OSS 120B through Groq
- Matplotlib
- NumPy
- JSON and CSV

## How It Works

1. The backend retrieves planetary data from NASA.
2. Python performs scientific calculations and unit conversions.
3. The frontend displays the planetary information.
4. Scientific data and calculated values are sent to Gemini using a structured prompt.
5. Gemini generates an explanation in simple English.
6. The explanation is displayed on the planet's individual page.
7. If live generation is unavailable, the application attempts to display a saved explanation.

## AI Evaluation

The AI-generated explanations are evaluated using eight criteria:

1. Introduction accuracy
2. Planet radius comparison
3. Orbital period
4. Equilibrium temperature
5. Stellar flux
6. Habitability and uncertainty
7. Scientific grounding
8. Clarity and simplicity

Each criterion receives a score of 0 or 1. Each planet can receive a maximum score of 8.

The evaluation includes three experiments:

- Original Gemini explanations
- Gemini explanations using an improved prompt and Python calculations
- GPT-OSS 120B explanations using the same improved prompt and calculations

The purpose of this evaluation is to examine whether scientific preprocessing and improved instructions help produce more accurate explanations. It also compares the performance of two AI models using the same scientific information.

Gemini is used in the web application. GPT-OSS 120B is used only for evaluation.

Generated explanations, evaluation scores, scripts and comparison charts are available in the evaluation folder.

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

A Groq API key is only required to generate explanations for the second-model evaluation.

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

Generate the original evaluation charts:

```powershell
python evaluation/generate_charts.py
```

Generate the model comparison charts:

```powershell
python evaluation/compare_models.py
```

Previously completed explanations are preserved by the generation scripts. Evaluation scores are assigned separately using the eight-point rubric.

## Limitations

- The application focuses on 10 selected exoplanets.
- Some scientific measurements may be unavailable.
- AI-generated explanations may contain scientific or numerical errors.
- Equilibrium temperature is an estimate, not a confirmed surface temperature.
- The available scientific measurements cannot confirm whether a planet supports life.
- Planet images are artistic illustrations, not actual photographs.
- Live AI explanations depend on API availability and usage limits.
- Evaluation scores involve judgment and may vary between evaluators.
- The effects of the improved prompt and Python calculations were not evaluated separately.

## References and Acknowledgements

- NASA Exoplanet Archive: https://exoplanetarchive.ipac.caltech.edu/
- Google Gemini API: https://ai.google.dev/
- Groq API: https://console.groq.com/docs/
- OpenAI GPT-OSS: https://github.com/openai/gpt-oss
- Flask: https://flask.palletsprojects.com/
- Matplotlib: https://matplotlib.org/
- NumPy: https://numpy.org/

ChatGPT assisted with project planning, outlining and frontend UI design.

## Course Information

CSI 4130 Final Project

Oakland University

Fall 2026

## Presentation Video

Link will be added after recording.
