import json
import time
from datetime import datetime, timezone


class RunTimer:
    """Time the whole run and write summary.json on exit, even after an error."""

    def __init__(self, path):
        self.path = path
        self.summary = {}

    def __enter__(self):
        self.summary["started_at"] = datetime.now(timezone.utc).isoformat()
        self._start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, traceback):
        self.summary["duration_seconds"] = round(time.perf_counter() - self._start, 2)
        self.summary["success"] = exc_type is None and not self.summary.get("failed_cities")
        if exc:
            self.summary["error"] = f"{exc_type.__name__}: {exc}"
        self.path.write_text(json.dumps(self.summary, indent=2))
        return False  # never hide errors
