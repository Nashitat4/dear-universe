
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from data_processing import get_planets
from scientific_calculations import calculate_planet_properties


BASE_FOLDER = Path(__file__).resolve().parent.parent
load_dotenv(BASE_FOLDER / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-2.5-flash"


def explain_planet(planet):
    if not API_KEY:
        raise ValueError("GEMINI_API_KEY is missing from .env")

    client = genai.Client(api_key=API_KEY)

    # Provide descriptive field names and units to Gemini.
    scientific_data = {
    "Planet name": planet.get("pl_name"),
    "Planet radius (Earth radii)": planet.get("pl_rade"),
    "Equilibrium temperature (Kelvin)": planet.get("pl_eqt"),
    "Orbital period (Earth days)": planet.get("pl_orbper"),
    "Stellar flux (relative to Earth)": planet.get("pl_insol"),
    "Distance from our solar system (parsecs)": planet.get("sy_dist"),
    "Host star name": planet.get("hostname")
}

    calculations = calculate_planet_properties(planet)

    prompt = f"""
You are a friendly science educator and space storyteller
for a website called "Dear Universe."

Your goal is to explain exoplanets in an interesting,
simple, and scientifically accurate way.

NASA Exoplanet Archive data:
{json.dumps(scientific_data, indent=2)}

Scientific calculations derived from NASA data:
{json.dumps(calculations, indent=2)}

Write an explanation using these three sections:

1. A WORLD BEYOND EARTH
Introduce the planet in 2-3 interesting sentences.
Highlight what makes its available measurements interesting.
Do not introduce facts that are not supported by the
supplied data.

2. WHAT SCIENCE TELLS US
Explain the following measurements in simple English:
- Planet radius compared with Earth's radius.
- Orbital period and what it means for the planet's year.
- Equilibrium temperature and what this estimate means.
- Stellar flux compared with the energy Earth receives.

Use simple comparisons to help beginners understand.

3. COULD LIFE EXIST HERE?
Explain what the available measurements suggest about
conditions related to habitability.

Discuss what is known, what remains unknown, and why
these measurements alone cannot confirm habitability.

SCIENTIFIC RULES:
- Use only the supplied NASA data for planet-specific facts.
- General scientific explanations are allowed, but clearly
  distinguish them from confirmed facts about the planet.
- Never invent measurements or replace missing values.
- If a measurement is missing, say it is unavailable
  in the supplied data.
- Do not infer the host star's brightness, size, mass,
  or type from the supplied measurements.
- Compare planetary radius, not mass or volume.
- Avoid unnecessary planet classifications.
- Do not assume composition based on radius alone.
- Do not assume the planet has a solid surface,
  atmosphere, oceans, or liquid water.
- Explain equilibrium temperature as an estimated
  temperature based on received stellar energy and
  assumptions about reflected energy and heat distribution.
- Equilibrium temperature is not a confirmed surface
  temperature.
- Do not describe equilibrium temperature as simply
  assuming the planet has no atmosphere.
- Stellar flux describes received energy, not actual
  planetary temperature or host star brightness.
- Do not confuse received stellar energy with actual
  planetary warmth or surface temperature.
- Do not suggest that size alone indicates habitability.
- Do not describe planetary size as promising for
  rocky composition or habitability.
- Do not imply that an atmosphere guarantees liquid water
  or conditions suitable for life.
- Do not claim that water would freeze, boil, evaporate,
  or remain liquid based only on equilibrium temperature.
- Discuss extreme estimated temperatures as potential
  challenges for Earth-like life, not confirmed conditions.
- Do not infer orbital distance or proximity to the host
  star from orbital period or stellar flux alone.
- When mentioning distance, use the supplied parsec
  or calculated light-year value with its correct unit.
- Do not invent discovery details, historical information,
  or scientific findings.
- Do not claim that life has been discovered.
- Clearly distinguish facts, possibilities, and uncertainties.
- Reasonable rounding is allowed.
- Use phrases such as "times Earth's radius" and
  "times the energy Earth receives" for clear comparisons.

WRITING STYLE:
- Use simple English suitable for beginners.
- Be friendly, engaging, and scientifically responsible.
- Use short paragraphs.
- Avoid unnecessary scientific terminology.
- Avoid repeating information across sections.
- Aim for 180-220 words total.
- Use the three section headings exactly as written.
- Start directly with the first section heading.
- Do not include greetings or Markdown formatting.
- Use the supplied Python calculations for numerical
  comparisons and unit conversions.
- Do not recalculate these values independently.
- Follow the supplied year and radius comparisons.
"""


    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty explanation.")

    return response.text.replace("###", "").replace("**", "").strip()


if __name__ == "__main__":
    planets = get_planets()

    if not planets:
        print("No planets were found.")
    else:
        planet = planets[0]

        print("Generating AI explanation for:", planet["pl_name"])
        print()

        explanation = explain_planet(planet)

        print(explanation)
