from datetime import date

import matplotlib

matplotlib.use("Agg")  # no display inside a container
import matplotlib.pyplot as plt

from decorators import timer


@timer
def save_charts(records, out_dir):
    cities = {}
    for row in records:
        cities.setdefault(row["city"], []).append(row)

    # Temperature: one line per city. Missing values become gaps.
    fig, ax = plt.subplots(figsize=(12, 6))
    for city, rows in cities.items():
        ax.plot([date.fromisoformat(r["date"]) for r in rows],
                [float("nan") if r["temperature_c"] is None else r["temperature_c"] for r in rows],
                label=city)
    ax.set(title="Daily mean temperature, last 30 days", ylabel="°C")
    ax.legend()
    ax.grid(alpha=0.3)
    fig.autofmt_xdate()
    fig.savefig(out_dir / "temperature.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # Rain: 30-day total per city.
    totals = {c: sum(r["rain_mm"] or 0 for r in rows) for c, rows in cities.items()}
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(list(totals), list(totals.values()))
    ax.bar_label(bars, fmt="%.1f")
    ax.set(title="Total rain, last 30 days", ylabel="mm")
    fig.savefig(out_dir / "rain.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
