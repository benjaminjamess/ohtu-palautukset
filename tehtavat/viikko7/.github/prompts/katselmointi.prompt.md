# Code review: Week 7 Rock-Paper-Scissors

## Summary

The project is a small Flask application that reuses the existing game classes and `Tuomari` for its rules. The separation between routes/templates and game scoring is reasonable for this project's size. The main release concerns are the fixed Flask signing key and running the development server with debug mode enabled. The game input is validated server-side.

## Design principles from [Part 4](https://studies.cs.helsinki.fi/ohtu/en/osa4/)

Part 4 emphasizes clear component responsibilities, dependencies that follow interfaces rather than concrete implementation details, and the DRY principle: each piece of knowledge should have one authoritative representation.

- **Good reuse:** Scoring and the three-win/two-win-lead rule live in `Tuomari`; both the CLI game and web application consult the same `voittaja` property. The web route also reuses the game class's move validation instead of defining a second set of legal moves.
- **Layering and dependency direction:** The Flask routes handle HTTP and render templates, while `Tuomari` owns scoring. However, [`src/app.py`](../../src/app.py) calls protected game methods (`_onko_ok_siirto` and `_toisen_siirto`) directly. This couples the web layer to implementation details of the game classes. A public method or small adapter would make that boundary less fragile if the application grows.
- **Repetition and unnecessary state:** The templates have separate move controls for human-vs-human and AI games; the different form interactions make some markup repetition understandable. Keep the rules in the shared game classes rather than duplicating them in templates or routes. The `rounds` field stored in the web game's state is incremented but never read; remove it unless round history or another feature needs it.
- **Dependencies:** Flask is the only runtime dependency and is appropriate for the web interface. Pytest and Robot Framework/Browser are development dependencies used by the tests. The browser stack is comparatively large, but is justified by the end-to-end browser suite. The project does not introduce unnecessary infrastructure such as a database or microservices, which would add complexity without a demonstrated need for this small application.

## Test coverage and quality

Current verification:

- `uv run pytest src/tests`: **8 passed**.
- `uv run robot --variable HEADLESS:true src/tests`: **6 passed**.

The pytest cases cover winner thresholds and lead boundaries for both players, the CLI stopping condition, and basic web-page/round behavior. Robot tests exercise the rendered game modes, both sides of the 3-win/two-win-lead boundary in a browser, and AI selection/reset flows. The browser tests are useful integration coverage, while direct score setup in the referee tests keeps boundary cases focused.

Coverage is not measured by a coverage tool, so these results do not establish line or branch coverage. Notable gaps include invalid mode/move submissions, explicit reset behavior at the route level, and the AI reaching a finished game. The winner browser scenarios exercise player-vs-player mode; an AI win scenario would verify the same end condition through the AI route.

## Security

- **High priority before deployment — hard-coded signing key:** [`src/app.py`](../../src/app.py) configures `SECRET_KEY` as the predictable literal `"kivi-paperi-sakset-dev"`. Flask uses this key to sign session cookies; anyone who knows it can forge session data. Load a unique, random key from deployment configuration, and do not use a development fallback in production.
- **Do not expose the debug server:** [`src/index.py`](../../src/index.py) starts Flask with `debug=True`. It currently binds to `127.0.0.1`, limiting network exposure on the default setup, but debug mode must be disabled for deployment and the development server should be replaced with a production WSGI server.
- **Input validation is present:** `/start` accepts only the known game-mode values. `/move` trims and normalizes move values, then validates them against `k`, `p`, and `s` before scoring. The server performs these checks independently of browser controls.
- **Availability concern if exposed:** The module-level `_games` dictionary has no expiry or size limit. Each accepted `/start` adds an entry, and entries are removed only when that game's reset route is used. Abandoned games can accumulate, so add expiry/cleanup or persistent bounded storage before serving untrusted traffic.
- The templates use Flask/Jinja rendering, which autoescapes ordinary interpolated values by default. Keep that behavior and avoid marking user-provided values as safe HTML.