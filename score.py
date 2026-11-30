"""Score subsequently reported Q4 results against the dated forecast of record."""
import argparse
import csv
import math
from pathlib import Path
from model import ROOT, read_csv


def score(actuals):
    frozen = read_csv(ROOT/"research/forecast-of-record.csv")
    if set(actuals) != {r["metric"] for r in frozen}:
        raise ValueError("Provide the three metrics in forecast-of-record.csv.")
    results = []
    for row in frozen:
        metric = row["metric"]
        actual = actuals[metric]
        if not math.isfinite(actual) or actual <= 0:
            raise ValueError(f"Expected a positive finite actual for {metric}")
        low, estimate, high = map(float, (row["bear"], row["base"], row["bull"]))
        results.append(dict(metric=metric, unit=row["unit"], forecast=estimate, actual=actual,
                            actual_minus_forecast=actual-estimate, error_pct=100*(actual/estimate-1),
                            within_scenarios=low <= actual <= high))
    return results


if __name__ == "__main__":
    import sys
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("cement-tons","cement-price","materials-ebitda"):
        parser.add_argument("--"+option, required=True, type=float)
    results = score(vars(parser.parse_args()))
    writer = csv.DictWriter(sys.stdout, fieldnames=list(results[0]))
    writer.writeheader()
    writer.writerows(results)
