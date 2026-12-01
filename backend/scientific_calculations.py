def calculate_planet_properties(planet):
    calculations = {}

    radius = planet.get("pl_rade")
    orbit = planet.get("pl_orbper")
    temperature = planet.get("pl_eqt")
    flux = planet.get("pl_insol")
    distance = planet.get("sy_dist")

    # Compare planet radius with Earth.
    if radius is not None:
        difference = (radius - 1) * 100

        calculations["Radius difference (%)"] = round(
            difference, 2
        )

        if radius > 1:
            calculations["Radius comparison"] = "Larger than Earth"
        elif radius < 1:
            calculations["Radius comparison"] = "Smaller than Earth"
        else:
            calculations["Radius comparison"] = "Same as Earth"

    # Compare orbital period with Earth's year.
    if orbit is not None:
        calculations["Orbital period (Earth years)"] = round(
            orbit / 365.25, 4
        )

        if orbit < 365.25:
            calculations["Year comparison"] = "Shorter than Earth's year"
        elif orbit > 365.25:
            calculations["Year comparison"] = "Longer than Earth's year"
        else:
            calculations["Year comparison"] = "Same as Earth's year"

    # Convert equilibrium temperature to Celsius.
    if temperature is not None:
        calculations["Equilibrium temperature (Celsius)"] = round(
            temperature - 273.15, 2
        )

    # Calculate received stellar energy percentage.
    if flux is not None:
        calculations["Stellar energy relative to Earth (%)"] = round(
            flux * 100, 2
        )

    # Convert parsecs to light-years.
    if distance is not None:
        calculations["Distance (light-years)"] = round(
            distance * 3.26156, 2
        )

    return calculations