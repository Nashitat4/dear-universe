
import requests

NASA_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"

PLANET_NAMES = [
    "Kepler-186 f",
    "TRAPPIST-1 e",
    "LHS 1140 b",
    "HD 189733 b",
    "55 Cnc e",
    "Kepler-16 b",
    "WASP-12 b",
    "KELT-9 b",
    "WASP-76 b",
    "GJ 1214 b"
]

# Prepare planet names for the query

def get_planets():
    names = ", ".join(
        "'" + name.replace("'", "''") + "'"
        for name in PLANET_NAMES
    )


    # Select the measurements we need from NASA

    query = f"""
    SELECT
        pl_name,
        pl_rade,
        pl_eqt,
        pl_orbper,
        pl_insol,
        sy_dist,
        hostname
    FROM pscomppars
    WHERE pl_name IN ({names})
    """

    # Send the query to NASA

    response = requests.get(
        NASA_URL,
        params={
            "query": query,
            "format": "json"
        },
        timeout=30
    )

    response.raise_for_status()

    planets = response.json()

    # Keep the planets in our chosen order
    planet_lookup = {
        planet["pl_name"]: planet
        for planet in planets
    }

    return [
        planet_lookup[name]
        for name in PLANET_NAMES
        if name in planet_lookup
    ]


if __name__ == "__main__":
    planets = get_planets()

    print(f"Retrieved {len(planets)} planets from NASA.")

    for planet in planets:
        print(planet)
