
const exploreButton = document.getElementById("exploreBtn");
const planetContainer = document.getElementById("planet-container");

let allPlanets = [];

// Scroll to the planet gallery
exploreButton.addEventListener("click", function () {
    document.getElementById("explore").scrollIntoView({
        behavior: "smooth"
    });
});


// Format numbers
function formatValue(value, decimals = 2) {
    if (value === null || value === undefined) {
        return "Data currently unavailable";
    }

    return Number(value).toFixed(decimals);
}


// Format NASA measurements
function measurement(value, unit, decimals = 2) {
    if (value === null || value === undefined) {
        return "Data currently unavailable";
    }

    return formatValue(value, decimals) + " " + unit;
}


// Create a measurement label and value
function createDetail(label, value) {
    const paragraph = document.createElement("p");

    const strong = document.createElement("strong");
    strong.textContent = label + ": ";

    paragraph.appendChild(strong);
    paragraph.appendChild(document.createTextNode(value));

    return paragraph;
}


// Display all floating planets
function showAllPlanets() {
    planetContainer.innerHTML = "";

    document.body.classList.remove("planet-view");

    allPlanets.forEach(function (planet, index) {
        const item = document.createElement("div");
        item.className = "planet-item";

        const planetButton = document.createElement("button");
        planetButton.className = "planet-visual-button";
        planetButton.type = "button";

        planetButton.setAttribute(
            "aria-label",
            "Explore " + planet.pl_name
        );

        const planetVisual = document.createElement("span");
        planetVisual.className =
            "planet-sphere planet-style-" + (index % 10);

        planetVisual.setAttribute("aria-hidden", "true");
        planetButton.appendChild(planetVisual);

        const name = document.createElement("h3");
        name.textContent = planet.pl_name;

        const information = document.createElement("div");
        information.className = "planet-information";

        information.appendChild(
            createDetail("Host Star", planet.hostname || "Data currently unavailable")
        );

        information.appendChild(
            createDetail(
                "Radius",
                measurement(planet.pl_rade, "Earth radii")
            )
        );

        information.appendChild(
            createDetail(
                "Orbital Period",
                measurement(planet.pl_orbper, "days")
            )
        );

        const exploreLink = document.createElement("button");
        exploreLink.className = "planet-explore-link";
        exploreLink.type = "button";
        exploreLink.textContent = "Explore Planet";

        function openDetails() {
            showPlanetDetails(planet, index);
        }

        planetButton.addEventListener("click", openDetails);
        exploreLink.addEventListener("click", openDetails);

        item.appendChild(planetButton);
        item.appendChild(name);
        item.appendChild(information);
        item.appendChild(exploreLink);

        planetContainer.appendChild(item);
    });
}


// Display Gemini's explanation in separate sections
function displayExplanation(container, explanation) {
    container.replaceChildren();

    const headings = [
        "A WORLD BEYOND EARTH",
        "WHAT SCIENCE TELLS US",
        "COULD LIFE EXIST HERE?"
    ];

    // Remove Markdown formatting
    const cleaned = explanation
        .replace(/[*#]/g, "")
        .replace(/\r/g, "")
        .trim();

    // Find the three headings
    const headingPattern =
        /(A WORLD BEYOND EARTH|WHAT SCIENCE TELLS US|COULD LIFE EXIST HERE\?)/gi;

    const parts = cleaned.split(headingPattern);

    let currentSection = null;

    parts.forEach(function (part) {
        const text = part.trim();

        if (!text) {
            return;
        }

        const normalized = text
            .replace(/^\d+\.\s*/, "")
            .replace(/:$/, "")
            .trim()
            .toUpperCase();

        if (headings.includes(normalized)) {
            currentSection = document.createElement("section");
            currentSection.className = "planet-ai-story-section";

            const heading = document.createElement("h3");
            heading.textContent = text.replace(/:$/, "");

            currentSection.appendChild(heading);
            container.appendChild(currentSection);
        } else {
            const paragraph = document.createElement("p");
            paragraph.textContent = text;

            if (currentSection) {
                currentSection.appendChild(paragraph);
            } else {
                container.appendChild(paragraph);
            }
        }
    });
}


// Display one planet's details
function showPlanetDetails(planet, index) {
    planetContainer.innerHTML = "";

    document.body.classList.add("planet-view");

    const detailView = document.createElement("div");
    detailView.className = "planet-detail-view";

    // Back button
    const backButton = document.createElement("button");
    backButton.className = "planet-back-button";
    backButton.type = "button";
    backButton.textContent = "Back to All Planets";

    backButton.addEventListener("click", showAllPlanets);

    // Artistic planet illustration
    const visual = document.createElement("div");
    visual.className =
        "planet-sphere planet-detail-sphere planet-style-" +
        (index % 10);

    visual.setAttribute("aria-hidden", "true");

    // Planet information
    const content = document.createElement("div");
    content.className = "planet-detail-content";

    const title = document.createElement("h3");
    title.textContent = planet.pl_name;

    const subtitle = document.createElement("p");
    subtitle.className = "detail-subtitle";
    subtitle.textContent =
        "Explore the scientific measurements of this distant world.";

    // NASA measurements
    const measurements = document.createElement("div");
    measurements.className = "planet-detail-measurements";

    const details = [
        ["Host Star", planet.hostname || "Data currently unavailable"],
        ["Radius", measurement(planet.pl_rade, "Earth radii")],
        ["Equilibrium Temperature", measurement(planet.pl_eqt, "K", 0)],
        ["Orbital Period", measurement(planet.pl_orbper, "days")],
        ["Stellar Flux", measurement(planet.pl_insol, "Earth flux")],
        ["Distance", measurement(planet.sy_dist, "parsecs")]
    ];

    details.forEach(function (detail) {
        measurements.appendChild(
            createDetail(detail[0], detail[1])
        );
    });


    // Scientific measurement definitions
    const definitions = document.createElement("details");
    definitions.className = "planet-definitions";

    definitions.innerHTML = `
        <summary>Understanding the measurements</summary>

        <div class="definition-content">
            <p><strong>Host Star:</strong>
            The star that the planet orbits.</p>

            <p><strong>Radius:</strong>
            The distance from the planet's center to its outer
            edge, compared to Earth's radius.</p>

            <p><strong>Equilibrium Temperature:</strong>
            An estimated temperature based on stellar energy
            and assumptions about reflection and heat distribution.
            It is not the actual surface temperature.</p>

            <p><strong>Orbital Period:</strong>
            The time it takes a planet to complete one orbit
            around its star.</p>

            <p><strong>Stellar Flux:</strong>
            The amount of stellar energy received per unit
            area, compared to Earth.</p>

            <p><strong>Distance:</strong>
            How far the planetary system is from our solar system.
            One parsec is approximately 3.26 light-years.</p>
        </div>
    `;


    // Scientific disclaimer
    const note = document.createElement("p");
    note.className = "planet-science-note";
    note.textContent =
        "Data source: NASA Exoplanet Archive. " +
        "Equilibrium temperature is an estimate, not a confirmed " +
        "surface temperature. Planet appearance is an artistic illustration.";

    // A Letter from the Universe section
    const aiSection = document.createElement("section");
    aiSection.className = "planet-ai-section";

    const aiEyebrow = document.createElement("p");
    aiEyebrow.className = "planet-ai-eyebrow";
    aiEyebrow.textContent = "THE STORY BEHIND THE SCIENCE";

    const aiHeading = document.createElement("h2");
    aiHeading.className = "planet-ai-heading";
    aiHeading.textContent = "A Letter from the Universe";

    const aiDescription = document.createElement("p");
    aiDescription.className = "planet-ai-description";
    aiDescription.textContent =
        "Every planet has a story. Discover what science reveals " +
        "about " + planet.pl_name + ".";

    // Gemini explanation button
    const aiButton = document.createElement("button");
    aiButton.type = "button";
    aiButton.className = "planet-ai-button";
    aiButton.textContent = "Unfold Its Story";

    // AI explanation source notification
    const aiNotice = document.createElement("div");
    aiNotice.className = "planet-ai-notice";
    aiNotice.setAttribute("role", "status");
    aiNotice.hidden = true;



    // Explanation results
    const aiResult = document.createElement("div");
    aiResult.className = "planet-ai-result";
    aiResult.setAttribute("aria-live", "polite");

    // AI accuracy disclaimer
    const aiDisclaimer = document.createElement("div");
    aiDisclaimer.className = "planet-ai-disclaimer";
    aiDisclaimer.hidden = true;

    aiDisclaimer.innerHTML = `
        <strong>Please note</strong>
        <p>AI-generated explanations may contain errors.
        Always refer to NASA's original data for scientific information.</p>
    `;


    // Gemini and NASA attribution
    const aiCredit = document.createElement("p");
    aiCredit.className = "planet-ai-credit";
    aiCredit.textContent =
        "Powered by Gemini AI · Data from NASA Exoplanet Archive";

    // Generate explanation using Flask and Gemini
    aiButton.addEventListener("click", async function () {
        aiButton.disabled = true;
        aiButton.textContent = "Discovering this world...";

        aiNotice.hidden = true;

        aiResult.innerHTML = `
            <div class="planet-status planet-loading" role="status">
                <span class="loading-spinner" aria-hidden="true"></span>
                <div>
                    <strong>Unfolding its story...</strong>
                    <p>Reading the measurements of this distant world.</p>
                </div>
            </div>
        `;

        try {
            const response = await fetch("/api/explain", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    planet_name: planet.pl_name
                })
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(
                    result.error || "Unable to generate explanation."
                );
            }

            if (
                typeof result.explanation !== "string" ||
                !result.explanation.trim()
            ) {
                throw new Error("Gemini returned an empty explanation.");
            }

            displayExplanation(aiResult, result.explanation);
            aiDisclaimer.hidden = false;

            // Identify whether the explanation is live or cached
        aiNotice.hidden = false;

        if (result.source === "cached") {
            aiNotice.className = "planet-ai-notice cached";

        aiNotice.innerHTML = `
            <strong>✦ A story from our archive</strong>
            <p>Showing a previously generated AI explanation.</p>
        `;

        } else {
            aiNotice.className = "planet-ai-notice live";
            aiNotice.textContent = "✦ Generated live by Gemini AI";
        }


            aiButton.textContent = "Story Unfolded";
            aiButton.disabled = true;


    } catch (error) {
    console.error(error);

    const message = error instanceof TypeError
        ? "Unable to connect to the server. Please try again."
        : error instanceof SyntaxError
            ? "The server returned an unexpected response. Please try again."
            : error.message || "AI explanations are temporarily unavailable. Please try again later.";

    aiResult.innerHTML = `
        <div class="planet-status planet-error" role="alert">
            <strong>✦ The universe is taking a moment</strong>
            <p></p>
        </div>
    `;



    aiResult.querySelector("p").textContent = message;

    aiButton.textContent = "Try Again";

            } finally {
                if (aiButton.textContent === "Try Again") {
                    aiButton.disabled = false;
                }
            }
    });

    // Build AI section
    aiSection.appendChild(aiEyebrow);
    aiSection.appendChild(aiHeading);
    aiSection.appendChild(aiDescription);
    aiSection.appendChild(aiButton);
    aiSection.appendChild(aiNotice);
    aiSection.appendChild(aiResult);
    aiSection.appendChild(aiDisclaimer);
    aiSection.appendChild(aiCredit);


    // Build planet information
    content.appendChild(title);
    content.appendChild(subtitle);
    content.appendChild(measurements);
    content.appendChild(definitions);
    content.appendChild(note);

    // Build individual planet page
    detailView.appendChild(backButton);
    detailView.appendChild(visual);
    detailView.appendChild(content);
    detailView.appendChild(aiSection);

    planetContainer.appendChild(detailView);

    // Move to the top of the planet section
    document.getElementById("explore").scrollIntoView({
        behavior: "smooth"
    });
}


// Retrieve NASA data through Flask
async function loadPlanets() {
    planetContainer.innerHTML = `
        <div class="planet-status planet-loading">
            <span class="loading-spinner"></span>
            <div>
                <strong>Discovering distant worlds...</strong>
                <p>Retrieving scientific data from NASA.</p>
            </div>
        </div>
    `;

    try {
        const response = await fetch("/api/planets");

        if (!response.ok) {
            throw new Error("Unable to retrieve NASA data.");
        }

        allPlanets = await response.json();

        if (!Array.isArray(allPlanets) || allPlanets.length === 0) {
            throw new Error("No planets were found.");
        }

        showAllPlanets();

    } catch (error) {
        console.error(error);

        planetContainer.innerHTML = `
            <div class="planet-status planet-error" role="alert">
                <strong>✦ Lost in space</strong>
                <p></p>
                <button type="button" class="planet-retry-button">
                    Try Again
                </button>
            </div>
        `;

        planetContainer.querySelector(".planet-error p").textContent =
            error instanceof TypeError
                ? "Unable to connect to the server. Please try again."
                : "We couldn't retrieve planetary data from NASA. Please try again.";

        planetContainer
            .querySelector(".planet-retry-button")
            .addEventListener("click", loadPlanets);
    }
}

// Start the application
loadPlanets();



// Create independently sparkling stars

function createStarfield() {
    const starfield = document.createElement("div");
    starfield.className = "starfield";
    starfield.setAttribute("aria-hidden", "true");

    for (let i = 0; i < 150; i++) {
        const star = document.createElement("span");
        star.className = "space-star";

        const size = 1 + Math.random() * 2.5;

        star.style.width = size + "px";
        star.style.height = size + "px";

        star.style.left = Math.random() * 100 + "%";
        star.style.top = Math.random() * 100 + "%";

        star.style.setProperty(
            "--blink-speed",
            0.8 + Math.random() * 2 + "s"
        );

        star.style.setProperty(
            "--drift-speed",
            4 + Math.random() * 6 + "s"
        );

        star.style.setProperty(
            "--delay",
            -Math.random() * 10 + "s"
        );

        star.style.setProperty(
            "--move-x",
            Math.random() * 30 - 15 + "px"
        );

        star.style.setProperty(
            "--move-y",
            Math.random() * 30 - 15 + "px"
        );

        starfield.appendChild(star);
    }

    document.body.prepend(starfield);
}

createStarfield();



// Planet comparison feature

const compareButton = document.getElementById("compareBtn");

compareButton.addEventListener("click", showComparison);

function showComparison() {
    if (allPlanets.length < 2) {
        return;
    }

    document.body.classList.add("planet-view");

    planetContainer.innerHTML = `
        <div class="comparison-view">

            <button class="comparison-back" type="button">
                Back to All Planets
            </button>

            <h2>Compare Planets</h2>

            <p>Discover how two distant worlds differ.</p>

            <div class="comparison-selectors">
                <select id="firstPlanet" aria-label="First planet"></select>
                <select id="secondPlanet" aria-label="Second planet"></select>
            </div>

            <div id="comparison-results"></div>

            <p class="comparison-note">
                Data source: NASA Exoplanet Archive.
                Planet appearances are artistic illustrations
                and are not shown to scale.
            </p>

        </div>
    `;

    const firstSelect = document.getElementById("firstPlanet");
    const secondSelect = document.getElementById("secondPlanet");

    allPlanets.forEach(function(planet, index) {
        firstSelect.add(new Option(planet.pl_name, index));
        secondSelect.add(new Option(planet.pl_name, index));
    });

    firstSelect.value = "0";
    secondSelect.value = "1";

    firstSelect.addEventListener("change", updateComparison);
    secondSelect.addEventListener("change", updateComparison);

    planetContainer.querySelector(".comparison-back")
        .addEventListener("click", function() {
            showAllPlanets();

            document.getElementById("explore")
                .scrollIntoView({ behavior: "smooth" });
        });

    updateComparison();

    window.scrollTo(0, 0);
}


// Display selected planet measurements

function updateComparison() {
    const firstIndex = Number(
        document.getElementById("firstPlanet").value
    );

    const secondIndex = Number(
        document.getElementById("secondPlanet").value
    );

    const first = allPlanets[firstIndex];
    const second = allPlanets[secondIndex];

    const results = document.getElementById("comparison-results");

    if (firstIndex === secondIndex) {
        results.innerHTML = `
            <p class="comparison-warning">
                Please select two different planets to compare.
            </p>
        `;
        return;
    }

    const measurements = [
        ["Host Star", first.hostname, second.hostname],

        ["Radius",
            measurement(first.pl_rade, "Earth radii"),
            measurement(second.pl_rade, "Earth radii")],

        ["Equilibrium Temperature",
            measurement(first.pl_eqt, "K", 0),
            measurement(second.pl_eqt, "K", 0)],

        ["Orbital Period",
            measurement(first.pl_orbper, "days"),
            measurement(second.pl_orbper, "days")],

        ["Stellar Flux",
            measurement(first.pl_insol, "Earth flux"),
            measurement(second.pl_insol, "Earth flux")],

        ["Distance",
            measurement(first.sy_dist, "parsecs"),
            measurement(second.sy_dist, "parsecs")]
    ];

    results.innerHTML = `
        <div class="comparison-planets">

            <div>
                <div class="planet-sphere planet-style-${firstIndex % 10}"></div>
                <h3></h3>
            </div>

            <div>
                <div class="planet-sphere planet-style-${secondIndex % 10}"></div>
                <h3></h3>
            </div>

        </div>

        <div class="comparison-table-wrapper">
            <table class="comparison-table">
                <thead>
                    <tr>
                        <th>Measurement</th>
                        <th></th>
                        <th></th>
                    </tr>
                </thead>
                <tbody></tbody>
            </table>
        </div>
    `;

    const names = results.querySelectorAll(".comparison-planets h3");

    names[0].textContent = first.pl_name;
    names[1].textContent = second.pl_name;

    const headings = results.querySelectorAll("th");

    headings[1].textContent = first.pl_name;
    headings[2].textContent = second.pl_name;

    const tableBody = results.querySelector("tbody");

    measurements.forEach(function(values) {
        const row = document.createElement("tr");

        values.forEach(function(value) {
            const cell = document.createElement("td");
            cell.textContent = value ?? "Data currently unavailable";
            row.appendChild(cell);
        });

        tableBody.appendChild(row);
    });
}