#!/bin/sh
set -eu
cd "$(dirname "$0")/../skills/chip-rtl/assets"
tool=${VERILATOR:-verilator}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
ulimit -c 0
build() {
    "$tool" --binary --timing --top-module tb --Mdir "$tmp/$1" "$2" tb.sv
}
build good elastic.sv
"$tmp/good/Vtb" > "$tmp/good.log"
grep -F 'PASS: 10 cycles' "$tmp/good.log"
# A negative control checks that the test detects accidental overwrite on stall.
sed 's/else if (in_ready)/else if (in_ready || in_valid)/' elastic.sv > "$tmp/elastic.sv"
build broken "$tmp/elastic.sv"
if "$tmp/broken/Vtb" > "$tmp/broken.log" 2>&1; then
    echo "Stall overwrite escaped the test" >&2
    exit 1
fi
grep -F 'slot mismatch' "$tmp/broken.log"
echo "PASS: negative control rejected"
