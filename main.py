import sys
from pathlib import Path

import requests

from charts import save_charts
from fetch import CITIES, fetch_city
from reader import read_days
from run_timer import RunTimer

OUTPUT = Path("output")


def main():
    data_dir = OUTPUT / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    with RunTimer(OUTPUT / "summary.json") as run:
        paths, failed = [], []
        run.summary["failed_cities"] = failed
        for city in CITIES:
            try:
                paths.append(fetch_city(city, data_dir))
            except requests.RequestException as error:
                print(f"Skipping {city}: {error}")
                failed.append(city)
        if not paths:
            raise RuntimeError("No weather data could be fetched")
        records = list(read_days(paths))
        run.summary["cities_fetched"] = len(paths)
        run.summary["days_read"] = len(records)
        save_charts(records, OUTPUT)

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
