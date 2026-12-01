import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from data_processing import get_planets
from shared_prompt import build_prompt


BASE_FOLDER = Path(__file__).resolve().parent.parent
load_dotenv(BASE_FOLDER / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

MODEL_NAME = "gemini-2.5-flash"


def explain_planet(planet):
    if not API_KEY:
        raise ValueError("GEMINI_API_KEY is missing from .env")

    client = genai.Client(api_key=API_KEY)

    # Use the shared scientific prompt.
    prompt = build_prompt(planet)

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