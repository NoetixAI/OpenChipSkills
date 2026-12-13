"""One memory level, decimal units and consistent MAC accounting."""
import argparse
import json
import math


def bound(tops, gbps, gops, gb):
    if not all(math.isfinite(x) and x > 0 for x in (tops, gbps, gops, gb)):
        raise ValueError("All inputs must be positive and finite")
    compute = gops / tops
    transfer = 1000 * gb / gbps
    limit = "compute" if compute > transfer else "bandwidth"
    return dict(op_per_byte=gops / gb, ridge_op_per_byte=1000 * tops / gbps,
                compute_ms=compute, transfer_ms=transfer, lower_bound_ms=max(compute, transfer),
                ceiling_tops=min(tops, gops / gb * gbps / 1000),
                model_limit="balanced" if math.isclose(compute, transfer) else limit)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("tops", "gbps", "gops", "gb"):
        parser.add_argument("--" + key, type=float, required=True)
    try:
        print(json.dumps(bound(**vars(parser.parse_args())), allow_nan=False))
    except ValueError as error:
        parser.error(str(error))
