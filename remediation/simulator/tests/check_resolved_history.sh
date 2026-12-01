#!/usr/bin/env bash
# Two fresh processes per adapter isolate static predictor state.
set -euo pipefail
root=$(git rev-parse --show-toplevel)
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
pin=0449ce48fe5c93c5ebd7d3b100be069fb1fb34bb
git -C "$root" show "$pin:cbp2025/cond_branch_predictor_interface.cc" > "$tmp/cond_branch_predictor_interface.cc"
for arm in checkpoint corrected; do
    adapter="$tmp"
    if [[ "$arm" == corrected ]]; then adapter="$root/cbp2025"; fi
    "${CXX:-g++}" -std=c++17 -O2 -I"$adapter" -I"$root/cbp2025" \
        "$root/remediation/simulator/tests/resolved_history.cc" -o "$tmp/check"
    echo "$arm"
    sha256sum "$tmp/check" | cut -d' ' -f1
    "$tmp/check" adjacent
    status=0
    "$tmp/check" interleaved || status=$?
    echo "interleaved exit=$status"
    if [[ "$arm" == checkpoint ]]; then [[ $status == 1 ]]; else [[ $status == 0 ]]; fi
done
