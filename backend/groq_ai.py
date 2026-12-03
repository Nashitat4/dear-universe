import os
from pathlib import Path

# Load the API key from .env

from dotenv import load_dotenv
from groq import Groq

from data_processing import get_planets
from shared_prompt import build_prompt


BASE_FOLDER = Path(__file__).resolve().parent.parent
load_dotenv(BASE_FOLDER / ".env")

API_KEY = os.getenv("GROQ_API_KEY")

MODEL_NAME = "openai/gpt-oss-120b"


def explain_planet(planet):
    if not API_KEY:
        raise ValueError("GROQ_API_KEY is missing from .env")

    client = Groq(api_key=API_KEY)

    # Use the same prompt as Gemini

    prompt = build_prompt(planet)


    # Send the prompt to Groq

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    explanation = response.choices[0].message.content

    if not explanation:
        raise ValueError("Groq returned an empty explanation.")

    # Remove Markdown formatting

    return explanation.replace("###", "").replace("**", "").strip()


if __name__ == "__main__":
    planets = get_planets()

    if not planets:
        print("No planets were found.")
    else:
        planet = planets[0]

        print("Model:", MODEL_NAME)
        print("Generating AI explanation for:", planet["pl_name"])
        print()

        explanation = explain_planet(planet)

        print(explanation)