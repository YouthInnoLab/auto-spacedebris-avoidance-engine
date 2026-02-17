import json
from datetime import datetime, timezone

import requests


def main() -> None:
    payload = {
        "objects": [
            {
                "object_id": "ISS",
                "line1": "1 25544U 98067A   24050.51846065  .00013156  00000+0  23895-3 0  9996",
                "line2": "2 25544  51.6416  35.8325 0004852 291.0112 174.5276 15.50042095438149",
                "source": "seed",
            }
        ]
    }

    base = "http://127.0.0.1:8000"
    r = requests.post(f"{base}/api/v1/tle/ingest", json=payload, timeout=20)
    print("INGEST", r.status_code, r.json())

    prop = {
        "object_id": "ISS",
        "line1": payload["objects"][0]["line1"],
        "line2": payload["objects"][0]["line2"],
        "start_time_utc": datetime.now(timezone.utc).isoformat(),
        "duration_minutes": 15,
        "step_seconds": 60,
    }
    r2 = requests.post(f"{base}/api/v1/propagate", json=prop, timeout=20)
    print("PROP", r2.status_code, "points", len(r2.json().get("points", [])))


if __name__ == "__main__":
    main()
