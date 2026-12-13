"""Validate simple CSR fields. Only bits in defined_mask have known resets."""
import argparse
import csv
import json


def check(stream, width):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != "offset,field,lsb,msb,reset".split(","):
        raise ValueError("Expected offset,field,lsb,msb,reset")
    registers, seen = {}, set()
    for row in rows:
        where = f"line {rows.line_num}"
        if len(row) != 5 or not all(v.strip() for v in row):
            raise ValueError(f"{where}: missing or extra field")
        offset, name, lsb, msb, reset = map(str.strip, row)
        address, lo, hi, value = (int(v, 0) for v in (offset, lsb, msb, reset))
        if address < 0 or address % (width // 8):
            raise ValueError(f"{where}: offset alignment")
        if not 0 <= lo <= hi < width:
            raise ValueError(f"{where}: bit range")
        if not 0 <= value < 1 << (hi - lo + 1):
            raise ValueError(f"{where}: reset out of range")
        if (address, name) in seen:
            raise ValueError(f"{where}: duplicate field")
        seen.add((address, name))
        mask = ((1 << (hi - lo + 1)) - 1) << lo
        used, defined = registers.get(address, (0, 0))
        if used & mask:
            raise ValueError(f"{where}: overlap at {address:#x} mask {used & mask:#x}")
        registers[address] = used | mask, defined | (value << lo)
    if not registers:
        raise ValueError("No fields")
    return {hex(k): dict(defined_mask=hex(m), reset_defined=hex(r))
            for k, (m, r) in sorted(registers.items())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("--width", required=True, type=int, choices=[8, 16, 32, 64, 128])
    args = parser.parse_args()
    try:
        with open(args.csv, encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(check(stream, args.width), indent=2))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
