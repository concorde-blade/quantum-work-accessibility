#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p ../work/typeset
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=../work/typeset main.tex > ../work/typeset/first.txt || { tail -36 ../work/typeset/first.txt; exit 1; }
BIBINPUTS="$PWD:"; export BIBINPUTS
(cd ../work/typeset && bibtex main)
for pass in 2 3; do
  pdflatex -interaction=nonstopmode -halt-on-error -output-directory=../work/typeset main.tex > ../work/typeset/pass$pass.txt || { tail -36 ../work/typeset/pass$pass.txt; exit 1; }
done
if grep -E 'undefined references|Citation .* undefined|Reference .* undefined|Rerun to get|multiply defined|Overfull|Missing character|^!' ../work/typeset/main.log; then exit 1; fi
if grep -E '^Warning--|^I couldn.t open' ../work/typeset/main.blg; then exit 1; fi
cp ../work/typeset/main.pdf main.pdf
printf '%s\n' 'Built paper/main.pdf with checked cross-references and bibliography.'
