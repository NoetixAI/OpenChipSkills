"""Group unique devices within a single product and program revision."""
import argparse
import csv
import json
from collections import defaultdict


def summarize(key, tests):
    first = sum(t[1] == "PASS" for t in tests)
    last = sum(t[len(t)] == "PASS" for t in tests)
    return dict(stage=key[0], lot=key[1], wafer=key[2], tested=len(tests),
                attempts=sum(map(len, tests)), first_pass=first, last_pass=last,
                first_rate=first/len(tests), last_rate=last/len(tests),
                retested=sum(len(t) > 1 for t in tests),
                recovered=sum(t[1] == "FAIL" and t[len(t)] == "PASS" for t in tests),
                regressed=sum(t[1] == "PASS" and t[len(t)] == "FAIL" for t in tests))


def report(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != "stage,lot,wafer,unit,attempt,result".split(","):
        raise ValueError("Expected stage,lot,wafer,unit,attempt,result")
    units = defaultdict(dict)
    for row in rows:
        if len(row) != 6 or not all(v.strip() for v in row):
            raise ValueError(f"line {rows.line_num}: missing or extra field")
        *key, attempt, result = map(str.strip, row)
        if not attempt.isascii() or not attempt.isdecimal() or int(attempt) < 1 or result not in ("PASS", "FAIL"):
            raise ValueError(f"line {rows.line_num}: invalid attempt or result")
        tests = units[tuple(key)]
        if int(attempt) in tests:
            raise ValueError(f"line {rows.line_num}: duplicate attempt")
        tests[int(attempt)] = result
    if not units:
        raise ValueError("No records")
    groups = defaultdict(list)
    for key, tests in units.items():
        if len(tests) != max(tests):
            raise ValueError(f"{key}: missing attempt")
        groups[key[:3]].append(tests)
    return [summarize(k, groups[k]) for k in sorted(groups)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    args = parser.parse_args()
    try:
        with open(args.csv, encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(report(stream), indent=2))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
