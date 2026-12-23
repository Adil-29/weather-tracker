import json


def read_days(paths):
    """Yield one day at a time, opening one city file at a time."""
    for path in paths:
        data = json.loads(path.read_text())
        for day in data["days"]:
            yield {"city": data["city"], **day}
