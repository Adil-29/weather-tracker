# Weather Tracker

Gets the last 30 full days of mean temperature and rain for London, New York,
Tokyo, Cairo and Sydney from [Open-Meteo](https://open-meteo.com) (no API key).

## Run with Docker
Build once, from this folder:

    docker build -t weather-tracker .

Then run. `-v` links your local `output` folder to the container's.

macOS / Linux:

    mkdir -p output
    docker run --rm --user "$(id -u):$(id -g)" -v "$(pwd)/output:/app/output" weather-tracker

Windows PowerShell:

    docker run --rm -v "${PWD}/output:/app/output" weather-tracker

## Run without Docker

    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python main.py

## Output
- `output/data/*.json`: one file per city
- `output/temperature.png`: line chart
- `output/rain.png`: bar chart of 30-day totals
- `output/summary.json`: run time, counts and any failures

## How it works
| File | Purpose |
|---|---|
| `decorators.py` | `@retry` (3 attempts, waits 2s then 4s) and `@timer` |
| `fetch.py` | API calls and JSON saving; edit `CITIES` here |
| `reader.py` | Generator yielding one day at a time |
| `run_timer.py` | Context manager that writes `summary.json` |
| `charts.py` | matplotlib charts |
| `main.py` | Runs everything; exits with 1 if any city fails |

Rebuild the image after changing the code.

## Git history
Run `git log --oneline` to see each step.
