#!/bin/sh
# Rebuild all figures and tables from their models, then typeset the paper.
set -eu
cd "$(dirname "$0")"
mkdir -p work/matplotlib
export MPLCONFIGDIR="$PWD/work/matplotlib" OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B src/tables.py
python3 -B src/checks.py > work/checks.txt
cp work/checks.txt data/checks.txt
cat data/checks.txt
python3 -B src/recovery_checks.py --write
python3 -B src/examples.py --write
python3 -B src/overview.py --write
python3 -B src/plots.py
python3 -B src/recovery.py
sh paper/build.sh
