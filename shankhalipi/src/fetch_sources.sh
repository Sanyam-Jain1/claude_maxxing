#!/usr/bin/env bash
# Download the public-domain OCR texts that the name lists are extracted from.
# Two independent OCRs of each book are fetched so that OCR noise can be filtered
# by cross-OCR agreement (see extract_names.py).
#
#   Fleet, J.F. 1888. Corpus Inscriptionum Indicarum III: Inscriptions of the Early
#     Gupta Kings and their Successors.  (Gupta-era, mostly Sanskrit names)
#   Lüders, H. 1912. A List of Brahmi Inscriptions from the Earliest Times to about
#     A.D. 400. Appendix to Epigraphia Indica X.  (pre-Gupta, mostly Prakrit names)
#
# Usage: fetch_sources.sh OUTDIR
set -euo pipefail
out=${1:?usage: fetch_sources.sh OUTDIR}
mkdir -p "$out"
get() { # identifier, filename, local name
  [ -s "$out/$3" ] || curl -sSL --retry 4 --max-time 300 -o "$out/$3" \
    "https://archive.org/download/$1/$(python3 -c 'import sys,urllib.parse;print(urllib.parse.quote(sys.argv[1]))' "$2")"
}
get in.ernet.dli.2015.72001 "2015.72001.Corpus-Inscriptionum-Indicarum-Vol-Iii_djvu.txt" fleet_a.txt
get qtsf-corpus-inscriptionum-indicarum-vol-iii-inscription \
  "Corpus Inscriptionum Indicarum Vol III Inscriptions Of Early Gupta Kings By John Faithfull Fleet Epigraphy Varanasi 1963 - Indological Book House_djvu.txt" fleet_b.txt
get in.ernet.dli.2015.181053 "2015.181053.Appendix-To-Epigraphia-Indica--Vol10_djvu.txt" luders_a.txt
get in.ernet.dli.2015.49008 "2015.49008.Appendix-To-Epigraphia-Indica--Vol10_djvu.txt" luders_b.txt
ls -la "$out"
