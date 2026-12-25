"""Build an offline DHIS2 metadata payload preview with fictional values."""

import argparse
import json
from pathlib import Path


def build_payload():
    """Return a small conceptual payload using reserved demo identifiers."""
    return {
        "organisationUnits": [
            {"id": "A0000000001", "name": "Demo Region", "shortName": "Demo Region", "level": 1},
            {"id": "A0000000002", "name": "Demo Area", "shortName": "Demo Area", "level": 2,
             "parent": {"id": "A0000000001"}},
            {"id": "A0000000003", "name": "Demo Site", "shortName": "Demo Site", "level": 3,
             "parent": {"id": "A0000000002"}},
        ],
        "trackedEntityTypes": [
            {"id": "B0000000001", "name": "Demo Entity Type", "shortName": "Demo Entity"}
        ],
        "programs": [
            {"id": "C0000000001", "name": "Demo Tracker Programme", "shortName": "Demo Tracker",
             "programType": "WITH_REGISTRATION", "trackedEntityType": {"id": "B0000000001"}}
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="outputs/demo-metadata.json")
    args = parser.parse_args()
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(build_payload(), indent=2) + "\n", encoding="utf-8")
    print(f"Wrote fictional metadata preview to {destination}")


if __name__ == "__main__":
    main()
