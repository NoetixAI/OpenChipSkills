"""Passive RC pull-up limits for 30% to 70% rise time."""
import argparse
import json
import math


def window(vmax, vol, iol_ma, cap_pf, rise_ns, tol_pct):
    if not all(math.isfinite(x) for x in (vmax, vol, iol_ma, cap_pf, rise_ns, tol_pct)):
        raise ValueError("Expected finite numbers")
    if not (0 <= vol < vmax and min(iol_ma, cap_pf, rise_ns) > 0 and 0 <= tol_pct < 100):
        raise ValueError("Check voltage limits, positive current/load/time and tolerance [0,100)")
    t = tol_pct / 100
    low = 1000 * (vmax - vol) / iol_ma / (1 - t)
    high = 1000 * rise_ns / (math.log(7/3) * cap_pf) / (1 + t)
    return dict(min_nominal_ohm=low, max_nominal_ohm=high, feasible=low <= high)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("vmax", "vol", "iol-ma", "cap-pf", "rise-ns", "tol-pct"):
        parser.add_argument("--" + key, type=float, required=True)
    try:
        print(json.dumps(window(**vars(parser.parse_args())), allow_nan=False))
    except ValueError as error:
        parser.error(str(error))
