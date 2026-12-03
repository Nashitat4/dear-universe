import json
from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory

from data_processing import get_planets
from gemini_ai import explain_planet


BASE_FOLDER = Path(__file__).resolve().parent.parent
FRONTEND_FOLDER = BASE_FOLDER / "frontend"

# Set to True to use only saved explanations
CACHE_ONLY = False

CACHE_FILE = BASE_FOLDER / "evaluation" / "generated_explanations.json"

app = Flask(__name__)


# Find a saved explanation for the selected planet
def get_cached_explanation(planet_name):
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as file:
            results = json.load(file)

        for result in results:
            if (
                result["planet_name"] == planet_name
                and result["status"] == "success"
                and result.get("explanation")
            ):
                return result

    except Exception as error:
        print("Cache error:", error)

    return None


@app.route("/")
def home():
    return send_from_directory(FRONTEND_FOLDER, "index.html")


# Get planet data from NASA
@app.route("/api/planets")
def planets():
    try:
        data = get_planets()
        return jsonify(data)

    except Exception as error:
        print("NASA API error:", error)

        return jsonify({
            "error": "Could not load planet data from NASA."
        }), 503


@app.route("/api/explain", methods=["POST"])
def explain():
    data = request.get_json(silent=True)

    # Check if the request contains a valid planet name
    if not isinstance(data, dict):
        return jsonify({
            "error": "Please provide a planet name."
        }), 400

    planet_name = data.get("planet_name")

    if not isinstance(planet_name, str) or not planet_name.strip():
        return jsonify({
            "error": "Please select a valid planet."
        }), 400

    planet_name = planet_name.strip()

    # Get planet data from NASA
    try:
        all_planets = get_planets()

    except Exception as error:
        print("NASA API error:", error)

        return jsonify({
            "error": "Could not retrieve planet data from NASA."
        }), 503

    # Find the selected planet
    selected_planet = None

    for planet in all_planets:
        if planet["pl_name"] == planet_name:
            selected_planet = planet
            break

    if selected_planet is None:
        return jsonify({
            "error": "Planet not found."
        }), 404

    # Generate an explanation if cache-only mode is off
    if not CACHE_ONLY:
        try:
            explanation = explain_planet(selected_planet)

            return jsonify({
                "planet_name": planet_name,
                "explanation": explanation,
                "source": "live"
            })

        except Exception as error:
            print("Gemini explanation error:", error)

    # Use a saved explanation if needed
    cached = get_cached_explanation(planet_name)

    if cached:
        message = "Showing a previously generated AI explanation."

        if not CACHE_ONLY:
            message = "Gemini is temporarily unavailable. " + message

        return jsonify({
            "planet_name": planet_name,
            "explanation": cached["explanation"],
            "source": "cached",
            "generated_at": cached.get("generated_at"),
            "message": message
        })

    return jsonify({
        "error": "AI explanations are temporarily unavailable. Please try again later."
    }), 503


# Serve frontend files
@app.route("/<path:filename>")
def frontend_files(filename):
    return send_from_directory(FRONTEND_FOLDER, filename)


if __name__ == "__main__":
    app.run(debug=True, port=5000)