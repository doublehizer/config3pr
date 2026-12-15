#!/bin/sh
set -eu
project_dir=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
if [ "${1:-}" = test ]; then
    shift
    exec python3 -m unittest discover -s "$project_dir/tests" -v "$@"
fi
export PYTHONPATH="$project_dir/src${PYTHONPATH:+:$PYTHONPATH}"
exec python3 -m config3pr "$@"
