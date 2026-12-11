#!/usr/bin/env bash
# usage: ocr.sh <pdf> <outdir> <page>
pdf=$1; out=$2; p=$3
f=$(printf "%s/p%04d" "$out" "$p")
[ -s "$f.txt" ] && exit 0
pdftoppm -f "$p" -l "$p" -r 200 -gray -singlefile "$pdf" "$f" && OMP_THREAD_LIMIT=1 tesseract "$f.pgm" "$f" -l eng --psm 3 >/dev/null 2>&1 && rm -f "$f.pgm"
