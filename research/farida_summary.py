"""Recompute the packet delivery summary from the archived FARIDA thesis table."""

import argparse
from decimal import Decimal
import json
from pathlib import Path


TOPOLOGIES = ("single_hop_mesh", "multi_hop_1", "multi_hop_2")
EXPERIMENTS = set(range(1, 11))
HUNDREDTH = Decimal("0.01")


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("JSON object keys must be unique.")
    return result


def reject_nonfinite_literal(value):
    raise ValueError(f"Nonfinite literal {value} is not valid JSON.")


def summarize(table):
    if not isinstance(table, dict) or type(table.get("schema_version")) is not int:
        raise ValueError("Expected a JSON object with integer schema_version 1.")
    if table["schema_version"] != 1:
        raise ValueError("Only schema_version 1 is supported.")

    source = table.get("source")
    if not isinstance(source, dict) or source.get("table") != "8.2" or source.get("printed_page") != 90:
        raise ValueError("Source must identify Table 8.2 on printed page 90.")
    settings = table.get("settings_as_reported")
    if not isinstance(settings, dict) or not settings:
        raise ValueError("settings_as_reported must be a nonempty object.")

    rows = table.get("observations")
    if not isinstance(rows, list) or len(rows) != len(EXPERIMENTS):
        raise ValueError("Expected ten observations, one per numbered experiment.")

    seen = set()
    measurements = {topology: [] for topology in TOPOLOGIES}
    for position, row in enumerate(rows, start=1):
        if not isinstance(row, dict):
            raise ValueError(f"Observation {position} must be an object.")
        experiment = row.get("experiment")
        if type(experiment) is not int or experiment not in EXPERIMENTS or experiment in seen:
            raise ValueError(f"Observation {position} must have a unique experiment number from 1 to 10.")
        seen.add(experiment)

        for topology in TOPOLOGIES:
            value = row.get(topology)
            label = f"Experiment {experiment}, {topology}"
            if type(value) not in (int, Decimal):
                raise ValueError(f"{label}: expected a numeric packet delivery percentage.")
            value = Decimal(value)
            if not value.is_finite() or not 0 <= value <= 100 or value != value.quantize(HUNDREDTH):
                raise ValueError(f"{label}: expected 0–100 with at most two decimal places.")
            measurements[topology].append(value)

    results = {}
    for topology, values in measurements.items():
        results[topology] = {
            "observations": len(values),
            "mean_percent": format(sum(values) / len(values), ".3f"),
            "min_percent": format(min(values), ".2f"),
            "max_percent": format(max(values), ".2f"),
        }

    return {
        "schema_version": 1,
        "source": source,
        "settings_as_reported": settings,
        "method": "Unweighted arithmetic mean and observed range of the printed PDR percentages.",
        "limits": [
            "Recalculation of historical table values. No new simulator runs were performed.",
            "Packet delivery percentages do not measure intrusion detection or mitigation effectiveness.",
        ],
        "topologies": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON transcription of FARIDA Table 8.2")
    args = parser.parse_args()
    try:
        table = json.loads(
            args.input.read_text(encoding="utf-8-sig"),
            parse_float=Decimal,
            parse_constant=reject_nonfinite_literal,
            object_pairs_hook=unique_object,
        )
        result = summarize(table)
        print(json.dumps(result, indent=2, default=str))
    except (OSError, ValueError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
