#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p work/matplotlib
export MPLCONFIGDIR="$PWD/work/matplotlib" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -B src/tables.py
python3 -B src/checks.py > work/checks.txt
cp work/checks.txt data/checks.txt
cat data/checks.txt
python3 -B src/plots.py
sh paper/build.sh
