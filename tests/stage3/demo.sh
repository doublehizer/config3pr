#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
./run.sh assemble examples/copy.asm "$work/copy.bin"
./run.sh run "$work/copy.bin" "$work/copy.csv" 10 22
cat "$work/copy.csv"
