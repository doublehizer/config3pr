#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cat examples/spec.asm
./run.sh assemble examples/spec.asm "$work/spec.bin" --test
